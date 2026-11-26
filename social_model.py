"""Replay authored social cases. Observations are assigned at the scene boundary."""
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from perception import resolve_cues

CONTENT = Path(__file__).resolve().parent / "content" / "social_cases.json"


@dataclass(frozen=True)
class Evidence:
    fact: str
    subject: str
    source: str
    event: str
    path: tuple[str, ...]
    current_only: bool = False


def decide(rules, actor, occasion, subject, memory):
    """Match this actor's evidence against each requirement's bound subject."""
    known = {(entry.fact, entry.subject) for entry in memory}
    candidates = [r for r in rules if r["actor"] == actor and r["occasion"] == occasion]
    requirements = {
        r["id"]: {(fact, r.get("subjects", {}).get(fact, subject)) for fact in r["needs"]}
        for r in candidates
    }
    eligible = [r for r in candidates if requirements[r["id"]] <= known]
    if not eligible:
        raise ValueError(f"No response for {actor} at {occasion}")
    priority = max(r["priority"] for r in eligible)
    winners = [r for r in eligible if r["priority"] == priority]
    if len(winners) != 1:
        raise ValueError(f"Ambiguous response for {actor} at {occasion}")
    selected = winners[0]
    return {
        "action": selected["action"],
        "cue": selected["cue"],
        "rule": selected["id"],
        "eligible": [r["id"] for r in sorted(eligible, key=lambda r: (-r["priority"], r["id"]))],
        "evidence": [e for e in memory if (e.fact, e.subject) in requirements[selected["id"]]],
        "missing": {r["id"]: sorted(requirements[r["id"]] - known) for r in candidates
                    if requirements[r["id"]] - known},
    }


def replay_case(rules, events):
    """Contact lasts for a scene. A delivered report transmits one supported claim."""
    memories = {}
    contacts = set()
    trace = []
    processed = {}
    for event in events:
        key = event["id"]
        if key in processed:
            if processed[key] != event:
                raise ValueError(f"Conflicting events named {key}")
            continue
        processed[key] = event
        kind = event["kind"]
        if kind == "scene":
            contacts.clear()
            for actor, records in memories.items():
                memories[actor] = [record for record in records if not record.current_only]
        elif kind == "perceive":
            for actor, fact, subject in resolve_cues(event):
                memories.setdefault(actor, []).append(Evidence(fact, subject, actor, key, (key,), True))
        elif kind == "observe":
            for actor in event["witnesses"]:
                evidence = Evidence(event["fact"], event["subject"], actor, key, (key,))
                memories.setdefault(actor, []).append(evidence)
        elif kind == "contact":
            contacts.add((event["speaker"], event["listener"]))
        elif kind == "tell":
            speaker, listener = event["speaker"], event["listener"]
            if (speaker, listener) not in contacts:
                raise ValueError(f"{key}: no current opportunity to tell {listener}")
            claim = (event["fact"], event["subject"])
            support = [e for e in memories.get(speaker, []) if (e.fact, e.subject) == claim]
            if "basis" in event:
                support = [e for e in support if e.event == event["basis"]]
            if not support:
                raise ValueError(f"{key}: {speaker} lacks evidence for this claim")
            original = min(support, key=lambda e: (len(e.path), e.path))
            received = memories.setdefault(listener, [])
            if not any((e.fact, e.subject) == claim and e.path[0] == original.path[0] for e in received):
                received.append(Evidence(*claim, speaker, key, (*original.path, key), original.current_only))
        elif kind == "decide":
            actor = event["actor"]
            result = decide(rules, actor, event["occasion"], event["subject"], memories.get(actor, []))
            trace.append({"event": key, "actor": actor, "occasion": event["occasion"], **result})
        else:
            raise ValueError(f"Unknown event kind: {kind}")
    return trace


def load_cases():
    with CONTENT.open(encoding="utf-8") as stream:
        data = json.load(stream)
    validate_catalogue(data)
    return data


def validate_catalogue(data):
    for collection in ("rules", "cases"):
        ids = [row["id"] for row in data[collection]]
        if len(set(ids)) != len(ids):
            raise ValueError(f"Duplicate IDs in {collection}")
    defaults = {}
    for rule in data["rules"]:
        if set(rule.get("subjects", {})) - set(rule["needs"]):
            raise ValueError(f"{rule['id']}: subject binding has no matching requirement")
        occasion = rule["actor"], rule["occasion"]
        defaults.setdefault(occasion, [])
        if not rule["needs"]:
            defaults[occasion].append(rule)
    for occasion, rows in defaults.items():
        if len(rows) != 1:
            raise ValueError(f"{occasion}: exactly one default is required")
        higher = [r for r in data["rules"] if (r["actor"], r["occasion"]) == occasion and r["needs"]]
        if any(r["priority"] <= rows[0]["priority"] for r in higher):
            raise ValueError(f"{occasion}: default would mask another response")


def run_cases(verbose=True):
    data = load_cases()
    for case in data["cases"]:
        trace = replay_case(data["rules"], case["events"])
        outcomes = [row["action"] for row in trace]
        if outcomes != case["expect"]:
            raise ValueError(f"{case['id']}: expected {case['expect']}, got {outcomes}")
        if verbose:
            print(case["id"] + " | " + ", ".join(outcomes))
    return len(data["cases"])


def explain_case(case_id):
    data = load_cases()
    for case in data["cases"]:
        if case["id"] == case_id:
            return [{**row, "evidence": [asdict(e) for e in row["evidence"]]}
                    for row in replay_case(data["rules"], case["events"])]
    raise ValueError(f"Unknown social case {case_id!r}. Run --social to list case IDs.")
