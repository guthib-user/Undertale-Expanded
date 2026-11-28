"""Replay exactly the GML bodies supplied to the archive compiler in a small writer harness."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from snowdin_showcase import checkpoint
from conversations import read_table
from route_reactions import body as route_body
from build_snowdin import VISIBLE, catalogue, fields, gml, run, table, wrap


def verify(directory=None):
    scripts, _, events = catalogue()
    if directory:
        for name in scripts:
            scripts[name] = (directory / ("gml_Script_scr_ue_" + name + ".gml")).read_text()
    for name in ("arrival", "pap_door", "facade", "nicecreamguy", "kids", "nicesnowman",
                 "visitor", "solo_delivery", "start", "smallweb", "sans_station"):
        scripts[name] = gml(name)
    scripts["chase_event"] = route_body("chase")
    scripts["flowey_ack"] = route_body("flowey_ack")
    spec = [{"n": int(r["id"][1:]), "event": r["event"], "wants": fields(r["requires_all"]), "pages": wrap(r)}
            for r in table("Dialogue/English.tsv") if int(r["id"][1:]) in VISIBLE]
    js = shutil.which("gjs") or shutil.which("node")
    if not js:
        raise RuntimeError("Install GJS or Node.js.")
    harness = Path(__file__).with_name("snowdin_replay.js").read_text()
    harness += "\n" + Path(__file__).with_name("route_replay.js").read_text()
    harness += "\nconst voices = " + json.dumps(read_table("voices.tsv")) + ";\n"
    harness += Path(__file__).with_name("conversation_replay.js").read_text()
    showcase = checkpoint()["file0"].decode("ascii").splitlines()
    harness += "\nconst tour = " + json.dumps(showcase) + ";\n"
    harness += Path(__file__).with_name("showcase_replay.js").read_text()
    with tempfile.TemporaryDirectory() as tmp:
        test = Path(tmp) / "run.js"
        test.write_text("const scripts = " + json.dumps(scripts) + ";\nconst events = " +
                        json.dumps(events) + ";\nconst spec=" + json.dumps(spec) + ";\n" + harness)
        subprocess.run([js, str(test)], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled-dir", type=Path)
    parser.add_argument("--cli", type=Path)
    parser.add_argument("--archive", type=Path)
    opt = parser.parse_args()
    if bool(opt.cli) != bool(opt.archive):
        parser.error("--cli and --archive are a pair")
    if opt.cli:
        with tempfile.TemporaryDirectory() as loc:
            names = ["gml_Script_scr_ue_" + k for k in catalogue()[0]]
            run(opt.cli, "dump", opt.archive, "-o", loc, *(v for name in names for v in ("-c", name)))
            verify(Path(loc) / "CodeEntries")
    else:
        verify(opt.compiled_dir)
