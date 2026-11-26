"""Compile a private patch, reopen it, and compare the changed handler to its control."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SHA256 = "cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334"
HANDLER = "gml_Object_obj_napstablookdate_Step_0"
CONTROL = "gml_Object_obj_napstablookdate_Other_11"
PATCH = ROOT / "patch/napstablook_floor.csx"
DEPARTURE = "        global.flag[458] = 1;"
FAREWELL = '    global.msg[0] = scr_gettext("obj_napstablookdate_356");'
OVERRIDE = '''    if (variable_instance_exists(id, "ue_shared_floor_music") && ue_shared_floor_music && global.language == "en")
    {
        global.msg[0] = "* i usually hear that part alone.&* glad you stayed for it.../%%";
    }'''


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def invoke(cli, *args):
    result = subprocess.run([cli, *args], capture_output=True, text=True)
    if result.returncode or "error CS" in result.stderr:
        raise RuntimeError((result.stderr + result.stdout)[-3000:])


def dump(cli, archive, folder):
    invoke(cli, "dump", archive, "-o", folder, "-c", HANDLER, "-c", CONTROL)
    return [(folder / "CodeEntries" / (key + ".gml")).read_text() for key in (HANDLER, CONTROL)]


def verify(cli, source, keep=None):
    if digest(source) != SHA256:
        raise ValueError("This verifier targets the known Linux Steam v1.08 archive.")
    if keep is not None and (keep.exists() or keep == source):
        raise FileExistsError(f"Choose a new output path: {keep}")
    with tempfile.TemporaryDirectory(prefix="ut-floor-") as scratch:
        root = Path(scratch)
        before, music_before = dump(cli, source, root / "before")
        for anchor in (DEPARTURE, FAREWELL):
            if before.count(anchor) != 1:
                raise ValueError("Unsupported decompiler output or ambiguous patch anchor: " + anchor)
        output = root / "patched.unx"
        invoke(cli, "load", source, "-s", PATCH, "-o", output)
        after, music_after = dump(cli, output, root / "after")
        predicted = before.replace(DEPARTURE, "        ue_shared_floor_music = wavein > 0;\n" + DEPARTURE)
        predicted = predicted.replace(FAREWELL, FAREWELL + "\n" + OVERRIDE)
        if after != predicted:
            raise ValueError("Round-trip handler differs from the two intended insertions.")
        if music_before != music_after or digest(source) != SHA256:
            raise ValueError("Control handler or input archive changed.")
        if keep is not None:
            keep.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=keep.parent) as staging:
                candidate = Path(staging) / "verified.unx"
                shutil.copyfile(output, candidate)
                os.link(candidate, keep)
    print("PASS: two unique anchors, compiled branch, vanilla farewell fallback, music control, clean source.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cli", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, help="Keep the verified private archive at a new path")
    args = parser.parse_args()
    verify(args.cli.resolve(), args.source.resolve(), args.output.resolve() if args.output else None)
