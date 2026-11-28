#!/usr/bin/env python3
"""Build a synthetic Snowdin checkpoint or play a fresh copy in an isolated profile."""
import argparse
import os
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "Undertale-Expanded-Snowdin"
OUT = ROOT / "build" / "Snowdin-Showcase"
NAME = "TOUR"
ROOM = 68
PLOT = 101
TIME = 108000
FLAGS = {10: 1, 12: 1, 23: 6, 27: 1, 45: 5, 52: 2, 54: 2, 55: 2, 88: 1, 203: 1}
MEMORIES = {
    "pap.warned": "Papyrus already asked you to stop insulting his puzzles.",
    "pair.dead.wife": "Dogaressa died.",
    "pair.spared.husband": "Dogamy survived the encounter.",
    "dog.saw_wife_die": "Dogamy personally witnessed Dogaressa's death.",
    "chat.met.comic": "The library cartoonist has met you.",
    "chat.asked.comic": "You already heard the cartoonist's first Drawing answer.",
}


def checkpoint():
    stats = [NAME, 3, 28, 20, 14, 0, 10, 0, 4, 30, 40, 1]
    inventory = [0, 206] + [0] * 14
    native = [*stats, *inventory, 3, 4, *(FLAGS.get(i, 0) for i in range(512)),
              PLOT, 1, 1, 1, -1, ROOM, TIME]
    trailer = ["UE1", "0", "END-UE1", "UE-SNOW1", *MEMORIES, "END-SNOW1"]
    lines = [str(x) + (" " if isinstance(x, int) else "") for x in native] + trailer
    save = ("\r\n".join(lines) + "\r\n").encode("ascii")
    ini = (f'[General]\nName="{NAME}"\nLove="3.000000"\nTime="{TIME}.000000"\n'
           f'Kills="1.000000"\nRoom="{ROOM}.000000"\nfun="50.000000"\n'
           '[Toriel]\nTS="1.000000"\n[Papyrus]\nPS="1.000000"\n')
    return {"file0": save, "file9": save, "undertale.ini": ini.replace("\n", "\r\n").encode("ascii")}


def sheet():
    rows = "\n".join(f"| `{key}` | 1 | {note} |" for key, note in MEMORIES.items())
    native = ", ".join(f"`flag[{i}]={v}`" for i, v in FLAGS.items())
    return f"""# Snowdin showcase

Select **Continue** on the TOUR file in English. Each shortcut launch starts a fresh copy.
You begin at the town SAVE point. All four stops are on the main street.

| Stop | Input | What to look for |
| --- | --- | --- |
| Papyrus, outside his house to the right past the library | Talk → Insult. Finish his reply. Speak again and choose Talk → Apologize. | He calls off the visit. An apology gets a different answer and the house stays closed. Choosing Drop it instead lets the ordinary invitation proceed. |
| Grillby's, back to the left | Enter directly from the main street. Speak to Dogamy and choose Ask → Her chair. Finish the answer, then More → Ask → Her chair. | Dogaressa is absent. Dogamy remembers seeing you there, and his second answer gets personal. |
| Doggo, on the left at the same table | Ask → Guard duty. Finish, then More → Ask → Guard duty. Try More → Ask → Blue hits. | His second answer builds on the first. His practical advice about blue attacks is still available. |
| Library cartoonist | Find the lizard at the upper side of the table on the right, who greets you as returning readership. Ask → Drawing, then More → Ask → The paper. | You immediately get the follow-up about the speech bubble. You can still ask for practical information. |
| Skeleton house, front door | After triggering the refusal and visiting Grillby's, interact with the door itself and select Ask. | A plate clinks inside. Asking commits `sans.place`. |

## Exact starting state

| Expanded memory | Value | History |
| --- | --- | --- |
{rows}

Every other Expanded memory is absent. Finishing the insult sets `pap.pressed` and
`pap.doorheard`, followed by `pap.refused`. Finishing the apology sets `pap.apology`. Entering Grillby's
directly from town after the refusal sets `sans.knows_refusal`. A character's
`chat.met.*` records using their menu. `chat.asked.*` records finishing their
personal answer. The two seeded cartoonist keys use the internal name `comic`.

Native room {ROOM}, plot {PLOT}, LV 3, HP 28 on Continue, EXP 30, 40G, one kill.
All nonzero native flag entries are {native}. The remaining native flag entries
are zero, including 7 (postgame), 53 (shared dog pair outcome), 67 (Papyrus dead)
and 89 (Sans busy). The individual spouse memories determine the bar seats.
The native counters record a kill and six spares. The history gives Toriel her
spare outcome, keeps the other town dogs
available, sets the Papyrus visit stage to 1, and counts one Snowdin kill.

Other serialized fields: EN 20, AT 14, weapon bonus 0, DF 10, armor bonus 0, SP 4,
empty inventory, first phone slot 206, other phone slots 0, weapon ID 3, armor ID 4,
three menu slots 1, song handle -1, timer {TIME}. The INI uses fun 50,
Toriel TS 1 and Papyrus PS 1. Both save slots initially contain the same checkpoint.
"""


def prepare():
    OUT.mkdir(parents=True, exist_ok=True)
    files = checkpoint()
    guide = sheet()
    (OUT / "Showcase-Flags.md").write_text(guide)
    with ZipFile(OUT / "Snowdin-Showcase-Save.zip", "w", ZIP_DEFLATED) as pack:
        for name, data in files.items():
            pack.writestr(name, data)
        pack.writestr("Showcase-Flags.md", guide)
    shortcut = OUT / "Play-Snowdin-Showcase.desktop"
    # Desktop Entry Exec arguments use double quotes and literal percent escaping.
    script = str(Path(__file__).resolve()).replace("%", "%%")
    for char in ('\\', '"', '$', '`'):
        script = script.replace(char, '\\' + char)
    shortcut.write_text("[Desktop Entry]\nType=Application\nName=Play Snowdin Showcase\n"
                        f'Exec=/usr/bin/python3 "{script}"\nTerminal=false\nIcon=applications-games\n')
    shortcut.chmod(0o755)


def play():
    launcher = BUILD / "Play.sh"
    if not (launcher.is_file() and (BUILD / "game/assets/game.unx").is_file()):
        raise SystemExit(f"Build the Snowdin playtest first. Expected {launcher}")
    OUT.mkdir(parents=True, exist_ok=True)
    profile = Path(tempfile.mkdtemp(prefix="tour-", dir=OUT))
    savedir = profile / ".config" / "UNDERTALE"
    savedir.mkdir(parents=True)
    for name, data in checkpoint().items():
        (savedir / name).write_bytes(data)
    os.execve(launcher, [str(launcher)], {**os.environ, "UE_PLAYTEST_PROFILE": str(profile)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="export the save, flags and KDE shortcut")
    if parser.parse_args().prepare:
        prepare()
    else:
        play()
