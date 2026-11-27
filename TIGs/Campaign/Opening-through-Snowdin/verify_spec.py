"""Verify the early campaign contract. An optional private UMT dump checks native selectors."""
import argparse
import csv
import hashlib
import itertools
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def index(rows, column):
    result = {row[column]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate {column}")
    return result


def assignments(field):
    if field == "-":
        return {}
    pairs = [part.split("=") for part in field.split("&")]
    values = {key: int(value) for key, value in pairs}
    if len(values) != len(pairs):
        raise ValueError(f"Repeated term in {field}")
    return values


def choose(lines, state):
    eligible = [row for row in lines if all(state.get(key, 0) == value
                for key, value in assignments(row["requires_all"]).items())]
    eligible.sort(key=lambda row: (-int(row["priority"]), row["id"]))
    return eligible[0] if eligible else None


def check(dump=None, refresh=False):
    flags = index(read_rows("Flags/Mod-Flag-Sheet.tsv"), "key")
    hooks = index(read_rows("Bindings/Hooks.tsv"), "event")
    lines = index(read_rows("Dialogue/English.tsv"), "id")
    receipts = read_rows("Bindings/Receipts.tsv")
    writers, readers, groups = defaultdict(set), defaultdict(set), defaultdict(list)
    seen_receipts = set()

    def require(condition, explanation):
        if not condition:
            raise ValueError(explanation)

    def valid_value(key, value):
        require(key in flags, f"Unknown flag {key}")
        require(0 <= value <= int(flags[key]["cap"]), f"Invalid value {key}={value}")

    for key, flag in flags.items():
        valid_value(key, int(flag["initial"]))
        require(flag["lifetime"] in {"baseline", "run", "target", "exception", "interaction"}, key)
        require(bool(flag["owner"].strip()) and bool(flag["meaning"].strip()), key)
    relationships = read_rows("Bindings/Relationships.tsv")
    directed = set()
    for edge in relationships:
        pair = (edge["observer"], edge["subject"])
        require(pair not in directed and all(edge.values()), f"Invalid relationship {pair}")
        directed.add(pair)
        basis = edge["basis"]
        if basis.startswith("baseline:"):
            flag = flags[basis.removeprefix("baseline:")]
            require(flag["lifetime"] == "baseline" and flag["initial"] == "1" and flag["owner"] == pair[0], basis)
        contact = edge["early_contact_or_read"]
        require(contact in hooks or contact in {"later", "native", "future proposal"}, f"Unknown contact {contact}")
    for pair in (("Sans", "Papyrus"), ("Toriel", "Sans"), ("Papyrus", "Flowey"), ("Dogaressa", "Dogamy"), ("Undyne", "Papyrus")):
        require(pair in directed and pair[::-1] in directed, f"Missing direction for {pair}")
    for receipt in receipts:
        event, key = receipt["event"], receipt["key"]
        require(event in hooks and (event, key) not in seen_receipts, str(receipt))
        valid_value(key, int(receipt["set_value"]))
        seen_receipts.add((event, key))
        writers[key].add(event)
    for line_id, row in lines.items():
        event = row["event"]
        require(event in hooks and bool(row["english"].strip()), line_id)
        require(row["cue"] in {"inherit", "still", "warm", "turn", "door", "proud", "firm", "private"}, line_id)
        require(row["fallback"] == "native", line_id)
        for key, value in assignments(row["requires_all"]).items():
            valid_value(key, value)
            readers[key].add(line_id)
        for key, value in assignments(row["after_delivery"]).items():
            valid_value(key, value)
            writers[key].add(line_id)
        groups[event].append(row)
    for key, flag in flags.items():
        for column, expected in (("writes_after_delivery", writers[key]), ("dialogue_readers", readers[key])):
            value = ";".join(sorted(expected)) or "-"
            if refresh:
                flag[column] = value
            require(flag[column] == value, f"{key} {column} should be {value}")
        require(flag["lifetime"] == "baseline" or bool(writers[key]), f"No producer for {key}")
        require(flag["lifetime"] != "baseline" or not writers[key], f"Mutable baseline {key}")
    for event, group in groups.items():
        keys = sorted({k for row in group for k in assignments(row["requires_all"])})
        reached = set()
        for values in itertools.product(*(range(int(flags[k]["cap"])+1) for k in keys)):
            state = dict(zip(keys, values))
            eligible = [row for row in group if all(state[k] == v for k, v in assignments(row["requires_all"]).items())]
            require(len({r["priority"] for r in eligible}) == len(eligible), f"Ambiguous ordering {event} {state}")
            winner = choose(group, state)
            if winner:
                reached.add(winner["id"])
        require(reached == {row["id"] for row in group}, f"Shadowed line at {event}")
    docs = (ROOT / "Execution/Scripted-Cascades.md").read_text(encoding="utf-8")
    for event, hook in hooks.items():
        require(event in groups or any(pair[0] == event for pair in seen_receipts), f"Unused hook {event}")
        if event.startswith("node."):
            require(event[5:] in docs, f"Scene missing from guide {event}")
        if dump is not None:
            source = (dump / (hook["code_entry"] + ".gml")).read_text(encoding="utf-8")
            digest = hashlib.sha256(source.encode()).hexdigest()
            matches = [str(i) for i, line in enumerate(source.splitlines(), 1) if hook["selector"] in line]
            require(hook["decompiled_sha256"] == digest and ",".join(matches) == hook["lines"], f"Source drift at {event}")
    if refresh:
        path = ROOT / "Flags/Mod-Flag-Sheet.tsv"
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(next(iter(flags.values()))), delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(flags.values())
    return flags, groups, receipts, len(hooks)


def replay(flags, groups, receipts):
    """Run delivered and interrupted versions of cross-character sequences with the real shipped rows."""
    initial = {k: int(v["initial"]) for k, v in flags.items()}
    state = initial.copy()

    def play(event, complete=True):
        winner = choose(groups[event], state)
        if complete:
            for row in receipts:
                if row["event"] == event:
                    state[row["key"]] = int(row["set_value"])
            if winner:
                state.update(assignments(winner["after_delivery"]))
        return winner

    def expect(test, why):
        if not test:
            raise ValueError(why)

    play("page.fight.obj_papyrusboss_1661")
    play("page.fight.obj_papyrusboss_1663", False)
    expect(play("node.pap.press") is None, "Interrupted warning enabled insult escalation")
    play("page.fight.obj_papyrusboss_1663")
    saved = state.copy()
    play("node.pap.press")
    play("node.pap.door")
    play("node.brothers.report")
    expect(state["sans.knows_refusal"] == 1 and state["flowey.knows_refusal"] == 0, "Private disclosure leaked")
    play("node.pap.apology")
    expect(state["pap.apology"] == 1 and state["pap.refused"] == 1, "Apology erased a boundary")
    state = saved.copy()
    expect(play("node.sans.plate") is None and play("node.flower.report") is None, "Knowledge survived rollback")
    play("node.pap.press")
    play("node.pap.door")
    play("node.flower.report")
    play("node.flower.advice")
    play("node.pap.ownanswer")
    expect(state["pap.ownanswer"] == 1 and state["sans.knows_refusal"] == 0, "Flower chain crossed into brother's memory")
    state = initial.copy()
    play("page.4.obj_torinteractable7_83")
    expect(state["frisk.joke"] == 0, "Source enabled its own repeat")
    play("page.4.obj_torinteractable7_83")
    play("node.sans.joke")
    play("node.sans.joke")
    expect(state["sans.answer"] == 1, "Door correspondence chain broken")
    play("node.vendor.paid")
    play("node.vendor.return")
    play("node.vendor.offer")
    play("node.vendor.full")
    expect(state["vendor.claimed"] == 0, "Full bag claimed the gift")
    play("node.vendor.stock")
    expect(play("node.vendor.take") is None, "Claimed gift can be selected again")
    play("node.kids.turn")
    expect(state["kid.witness"] == state["dad.seen_turn"] == 0, "Granting a turn invented a witness")
    play("node.dad.witness")
    expect(state["kid.witness"] == 0, "Father's observation leaked to Kid")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dump", type=Path, help="Private UMT CodeEntries directory")
    parser.add_argument("--refresh-usage", action="store_true", help="Recompute flag-sheet producer and reader columns")
    args = parser.parse_args()
    flags, groups, receipts, hook_count = check(args.dump, args.refresh_usage)
    replay(flags, groups, receipts)
    print(f"Verified {hook_count} hooks, {len(flags)} flags and {sum(map(len, groups.values()))} selectable English lines.")
    print("Private-contact, rollback, inventory, witness and dialogue-order replays passed.")
