#!/usr/bin/env python3
"""Offline behavior sketch for the Undertale reactive-world project.

Run with --demo, --play, --check, --social, --explain CASE or --replay BOOKMARK.json.
During --play, 'mark' captures the preceding decision and your design note.
This developer tool uses abstract actions and original diagnostic descriptions.
It does not read or modify Undertale or any of its saves.
"""
import argparse
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
import sys
import tempfile

VERSION = 1
ACTIONS = {
    "jab": "An early insult Papyrus actually hears",
    "missed": "Select INSULT while Papyrus is too busy to hear",
    "warn": "Play the authored clarification after a heard jab",
    "back_off": "Drop the subject after the warning",
    "press": "Deliberately press the point after the warning",
    "spare": "Resolve the battle with mercy",
    "door": "Visit Papyrus at his doorstep",
    "apologize": "Acknowledge what happened after the refusal",
    "contact": "Give Papyrus an offscreen opportunity to talk to Undyne",
    "report": "Papyrus tells Undyne only that he declined the visit",
    "meet": "Encounter Undyne in Waterfall",
}

@dataclass
class Memory:
    fact: str
    source: str

@dataclass
class Scene:
    heard_jab: bool = False
    warned: bool = False
    pressed: bool = False
    spared: bool = False
    invitation: str = "undecided"
    apologized: bool = False
    opportunity: bool = False
    undyne: list[Memory] = field(default_factory=list)

def respond_as_undyne(knowledge):
    """The speaker only receives facts available to her in the current run."""
    for observation in knowledge:
        if observation.fact == "papyrus_declined_visit":
            return "Undyne can ask about the missed visit. Source: " + observation.source
    return "Undyne attends to her own business. She has heard nothing about the visit."

def apply(scene, action):
    """Apply a resolved design event and explain its consequence."""
    if action not in ACTIONS:
        raise ValueError("Unknown action: " + repr(action))
    if action in {"jab", "missed", "warn", "back_off", "press", "spare"} and scene.spared:
        raise ValueError("The battle is over.")
    if action in {"door", "apologize", "contact", "report", "meet"} and not scene.spared:
        raise ValueError("Finish the battle before this event.")
    if action == "missed":
        return "The ACT was selected, but Papyrus did not hear it. No social event occurred."
    if action == "jab":
        scene.heard_jab = True
        return "Papyrus hears a jab and initially interprets it generously."
    if action == "warn":
        if not scene.heard_jab or scene.warned or scene.pressed:
            raise ValueError("The clarification needs a heard jab and an unresolved opening.")
        scene.warned = True
        return "Papyrus makes the boundary clear. Frisk has a meaningful choice."
    if action in {"back_off", "press"}:
        if not scene.warned:
            raise ValueError("Frisk must first hear the clarification.")
        scene.warned = False
        scene.pressed = action == "press"
        if scene.pressed:
            return "Papyrus directly observes the deliberate escalation."
        return "Frisk backs off. Papyrus has a reason to let the matter go."
    if action == "spare":
        scene.spared = True
        return "Papyrus survives. His invitation is a separate decision."
    if action == "door":
        if scene.invitation == "undecided":
            scene.invitation = "declined" if scene.pressed else "offered"
        return "Papyrus's invitation is " + scene.invitation + "."
    if action == "apologize":
        if scene.invitation != "declined":
            raise ValueError("This apology addresses a refused visit.")
        scene.apologized = True
        return "He acknowledges the apology and keeps his decision about today's visit."
    if action == "contact":
        scene.opportunity = True
        return "An opportunity for a conversation exists. No information has been passed."
    if action == "report":
        if scene.invitation != "declined" or not scene.opportunity:
            raise ValueError("The report needs a real refusal and an opportunity for contact.")
        observation = Memory("papyrus_declined_visit", "Papyrus told her himself")
        if observation not in scene.undyne:
            scene.undyne.append(observation)
        return "Undyne learns only that Papyrus declined the visit."
    return respond_as_undyne(scene.undyne)

def replay(actions):
    scene = Scene()
    trace = []
    for action in actions:
        if not isinstance(action, str):
            raise ValueError("Actions must be strings.")
        trace.append(apply(scene, action))
    return scene, trace

def bookmark(path, actions, note):
    data = {"version": VERSION, "actions": actions, "note": note}
    # Exclusive creation keeps an earlier playtest case intact.
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")

def read_bookmark(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != VERSION:
        raise ValueError("Unsupported bookmark format.")
    if not isinstance(data.get("actions"), list) or not isinstance(data.get("note"), str):
        raise ValueError("Bookmark needs an action list and a design note.")
    scene, trace = replay(data["actions"])
    return data, scene, trace

def sample_runs():
    refusal = ["jab", "warn", "press", "spare", "door"]
    return {
        "Friendly control": ["spare", "door", "meet"],
        "Ignored ACT": ["missed", "spare", "door", "meet"],
        "Back off": ["jab", "warn", "back_off", "spare", "door", "meet"],
        "Private refusal": refusal + ["contact", "meet"],
        "Reported refusal": refusal + ["contact", "report", "meet"],
        "Apology after refusal": refusal + ["apologize", "door", "meet"],
    }

def check():
    runs = sample_runs()
    for name, actions in runs.items():
        scene, trace = replay(actions)
        expected = "offered" if name in {"Friendly control", "Ignored ACT", "Back off"} else "declined"
        assert scene.spared and scene.invitation == expected, name
        assert bool(scene.undyne) == (name == "Reported refusal"), name
        assert replay(actions) == (scene, trace), name
    assert not replay(runs["Ignored ACT"])[0].heard_jab
    assert replay(runs["Apology after refusal"])[0].apologized
    refusal = runs["Private refusal"][:-2]
    for invalid in (["missed", "warn"], ["press"], refusal + ["report"], ["door"]):
        try:
            replay(invalid)
        except ValueError:
            continue
        raise AssertionError("Impossible sequence was accepted: " + repr(invalid))
    old_scene, _ = replay(refusal)
    assert old_scene.undyne == []
    informed, _ = replay(refusal + ["contact", "report", "report"])
    assert informed.undyne == [Memory("papyrus_declined_visit", "Papyrus told her himself")]
    assert "heard nothing" in respond_as_undyne(old_scene.undyne)
    with tempfile.TemporaryDirectory() as tempdir:
        path = Path(tempdir) / "case.json"
        bookmark(path, runs["Reported refusal"], "Compare the private branch.")
        _, restored, restored_trace = read_bookmark(path)
        assert (restored, restored_trace) == replay(runs["Reported refusal"])
    print("Passed six scenario paths plus event eligibility, replay, report scope, and bookmark checks.")

def play():
    print("Developer playtest. Enter 'help', 'state', 'undo', 'mark', or 'quit'.")
    print("Start with 'jab', 'missed', or 'spare'.")
    actions = []
    scene = Scene()
    while True:
        action = input("> ").strip()
        if action in {"quit", "exit"}:
            return
        if action == "help":
            for key, description in ACTIONS.items():
                print(f"  {key:<10} {description}")
        elif action == "state":
            print(json.dumps(asdict(scene), indent=2))
        elif action == "undo":
            if actions:
                actions.pop()
            scene, _ = replay(actions)
            print("Returned to the preceding state.")
        elif action == "mark":
            name = input("New bookmark filename: ").strip()
            if name:
                try:
                    bookmark(Path(name), actions, input("What should happen here? "))
                    print(f"Bookmarked. Replay with --replay {name}")
                except OSError as exc:
                    print(exc)
        elif action:
            try:
                response = apply(scene, action)
                actions.append(action)
                print(response)
            except ValueError as exc:
                print(exc)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true")
    group.add_argument("--play", action="store_true")
    group.add_argument("--replay", type=Path, metavar="FILE")
    group.add_argument("--demo", action="store_true", help="Show all six paths (default)")
    group.add_argument("--social", action="store_true", help="Replay the authored character decision cases")
    group.add_argument("--explain", metavar="CASE", help="Show the rule, evidence and missing facts for a social case")
    args = parser.parse_args()
    if args.check:
        check()
        from social_model import run_cases
        print(f"Passed {run_cases(verbose=False)} authored character cases.")
    elif args.social:
        from social_model import run_cases
        run_cases()
    elif args.explain:
        from social_model import explain_case
        print(json.dumps(explain_case(args.explain), indent=2))
    elif args.play:
        play()
    elif args.replay:
        data, _, trace = read_bookmark(args.replay)
        for action, outcome in zip(data["actions"], trace):
            print(f"{action}: {outcome}")
        print("Design note:", data["note"])
    else:
        for name, actions in sample_runs().items():
            scene, trace = replay(actions)
            print(f"{name} | {scene.invitation} | {trace[-1]}")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    except (EOFError, KeyboardInterrupt):
        print()
