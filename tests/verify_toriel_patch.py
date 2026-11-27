"""Compile the first campaign patch and replay its reviewed insertions off-engine."""
import argparse
import csv
import difflib
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from verify_floor_patch import ROOT, SHA256, digest, invoke

PATCH = ROOT / "patch/toriel_dummy.csx"
HANDLERS = {
    "writer": ("gml_Object_obj_base_writer_Other_10", "d2a03550721c38ec26c5dde3f7d6b452df291567ea6e2b15cf0345e78bada6dc"),
    "lesson": ("gml_Object_obj_dummymonster_Step_0", "cd19d6fbab88207c078abffde429e40c52803f1bb415a72bc4b26929eecbedf8"),
    "home": ("gml_Object_obj_torieltrigger5_Step_0", "d0eaedc9ca1ed35ecb3ca873816c284e8de8b87883b6e64b65d8d87a80bde5f3"),
    "init": ("gml_Script_SCR_GAMESTART", "3c1d8b1a318a47952f200e6380c1b8b686091f0729b86130dec74bdaea53fe39"),
    "load": ("gml_Script_scr_load", "a1220b4b2b5df8aa3167f31ef51ad793f0d55a476d00a3b5966ff3547105bbd7"),
    "save": ("gml_Script_scr_saveprocess", "a9901efbecba2149e5fc8c2e29a602d8e82abe20c0d22a0607db2f903f4edee1"),
}
CONTROLS = ["gml_Script_scr_save", "gml_Script_scr_tempsave", "gml_Script_scr_tempload",
            "gml_Object_obj_base_writer_Step_1", "gml_Object_OBJ_WRITER_Create_0"]


def dump(cli, archive, root):
    names = [name for name, _ in HANDLERS.values()] + CONTROLS
    args = [arg for name in names for arg in ("-c", name)]
    invoke(cli, "dump", archive, "-o", root, *args)
    return {name: (root / "CodeEntries" / (name + ".gml")).read_text() for name in names}


def verify(cli, source, keep):
    js = shutil.which("gjs") or shutil.which("node")
    if not js:
        raise RuntimeError("Install gjs or Node.js to run the off-engine checks.")
    if digest(source) != SHA256:
        raise ValueError("Unexpected input archive. This patch targets Linux Steam 1.08.")
    if keep and keep.exists():
        raise FileExistsError(keep)
    with tempfile.TemporaryDirectory(prefix="ut-toriel-") as tmp:
        root = Path(tmp)
        output = root / "patched.unx"
        original = dump(cli, source, root / "before")
        invoke(cli, "load", source, "-s", PATCH, "-o", output)
        result = dump(cli, output, root / "after")
        if any(result[n] != original[n] for n in CONTROLS) or digest(source) != SHA256:
            raise ValueError("Control handler or source archive changed.")
        edits = {}
        for role, (name, expected) in HANDLERS.items():
            code = result[name]
            if hashlib.sha256(code.encode()).hexdigest() != expected:
                raise ValueError("Review round-trip output for " + name)
            before, after = original[name].splitlines(), code.splitlines()
            changes = [op for op in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes()
                       if op[0] != "equal"]
            if len(changes) != 1 or changes[0][0] != "insert":
                raise ValueError("Expected one additive edit in " + name)
            start, end = changes[0][3:]
            edits[role] = "\n".join(after[start:end])
        catalogue = ROOT / "TIGs/Campaign/Opening-through-Snowdin/Dialogue/English.tsv"
        with catalogue.open() as stream:
            words = {r["id"]: r["english"] for r in csv.DictReader(stream, delimiter="\t")
                     if r["id"] in {"D091", "D120"}}
        harness = root / "replay.js"
        harness.write_text("const edits = " + json.dumps(edits) + ";\nconst words = " +
                           json.dumps(words) + ";\n" + Path(__file__).with_name("toriel_replay.js").read_text())
        subprocess.run([js, str(harness)], check=True)
        if keep:
            keep.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=keep.parent) as dest:
                candidate = Path(dest) / "verified.unx"
                shutil.copyfile(output, candidate)
                os.link(candidate, keep)
    print("PASS: six reviewed insertions, five native controls, English/injury/receipt and slot replays.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cli", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    verify(args.cli.resolve(), args.source.resolve(), args.output.resolve() if args.output else None)
