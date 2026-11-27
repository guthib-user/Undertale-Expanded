"""Find native interaction entry points for a placed instance in the early campaign."""
import argparse
import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
EVENT_SUFFIX = re.compile(r"(Alarm|Collision|Create|Destroy|Draw|Keyboard|KeyPress|KeyRelease|Other|Step|Mouse|Trigger)_[0-9]+$")
SIGNALS = {
    "choice": re.compile(r"global\.(?:msc|choice|choices)\b"),
    "state": re.compile(r"global\.(?:flag\[[^\]]+\]|plot|hp|gold|kills)\s*(?:=(?!=)|\+=|-=|\+\+|--)"),
    "items": re.compile(r"\b(?:scr_item\w+|scr_phoneget|scr_cost|scr_storage\w+)\b"),
    "flow": re.compile(r"\b(?:room_goto\w*|instance_create|instance_destroy|event_inherited)\s*\("),
    "pages": re.compile(r'scr_gettext\("([^"]+)"'),
}


def placements(room):
    for path in sorted((BASE / "Bindings").glob("Placements-*.tsv")):
        with path.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                if int(row["id"]) == room:
                    yield row


def owners(row, dump):
    """Enumerate overrides and ancestor candidates separately to expose inherited calls."""
    if row["creation_code"] != "-":
        yield "instance creation", dump / (row["creation_code"] + ".gml")
    chain = [row["object"]]
    if row["parents_nearest_first"] != "-":
        chain.extend(row["parents_nearest_first"].split(";"))
    for owner in chain:
        prefix = "gml_Object_" + owner + "_"
        for path in sorted(dump.glob(prefix + "*.gml")):
            suffix = path.stem[len(prefix):]
            if EVENT_SUFFIX.fullmatch(suffix):
                yield "owner" if owner == row["object"] else "ancestor", path


def inspect(row, dump):
    for role, path in owners(row, dump):
        if not path.exists():
            raise SystemExit(f"Missing private code entry {path}")
        print(f"  {role} {path.stem}")
        result = {key: [] for key in SIGNALS}
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for key, pattern in SIGNALS.items():
                match = pattern.search(line)
                if match:
                    result[key].append(f"{number}:{match[1]}" if key == "pages" else str(number))
        for key, hits in result.items():
            if hits:
                print(f"    {key} {', '.join(hits)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("room", type=int, help="Native room ID")
    parser.add_argument("--instance", type=int, help="Show one placed instance")
    parser.add_argument("--dump", type=Path, help="UMT CodeEntries input for exact line numbers")
    args = parser.parse_args()
    if args.dump is not None and not (args.dump / "gml_Script_SCR_TEXT.gml").is_file():
        parser.error("--dump must be a private UMT CodeEntries directory")
    found = False
    for placement in placements(args.room):
        if args.instance is not None and int(placement["instance"]) != args.instance:
            continue
        found = True
        print(f'{placement["room"]}  {placement["instance"]}  {placement["object"]}  ({placement["x"]}, {placement["y"]})')
        if args.dump is not None:
            inspect(placement, args.dump)
    if not found:
        parser.exit(1, "No indexed placement matches. See the Atlas for grouped collision and support objects.\n")
