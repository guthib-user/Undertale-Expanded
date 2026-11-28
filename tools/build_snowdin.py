"""Build and verify the private Steam Linux 1.08 chapter playtest."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from collections import defaultdict

if __package__:
    from . import conversations, route_reactions
else:
    import conversations, route_reactions

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "TIGs/Campaign/Opening-through-Snowdin"
GML = ROOT / "patch/snowdin"
SHA = "cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334"
VISIBLE = set(range(1, 78)) - {70}
VISIBLE.update([80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 92, 93, 94, 95, 96, 97, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, *range(113, 120)])
EXTRA = {"page.53.SCR_TEXT_682": ["vendor.paid"], "page.51.SCR_TEXT_594": ["snowman.received", "frisk.piece"],
         "page.20.SCR_TEXT_1723": ["spider.buyer"], "page.20.SCR_TEXT_1754": ["spider.buyer"]}
q = json.dumps


def table(name):
    with (SPEC / name).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def gml(name):
    return (GML / (name + ".gml")).read_text().strip()


def fields(expr):
    return {} if expr == "-" else dict(test.split("=") for test in expr.split("&"))


def wrap(row):
    num = int(row["id"][1:])
    bubble = num in (72, 73, 90)
    words = row["english"].replace("’", "'").replace("…", "...")
    width = 13 if bubble else 15 if row["speaker"] == "Papyrus" else 22
    if 109 <= num <= 112:
        width = 29
    chunks = textwrap.wrap(words, width=width, break_long_words=False)
    return [("" if bubble else "* ") + ("&" if bubble else "&  ").join(chunks[i:i+3])
            for i in range(0, len(chunks), 3)]


def switched(var, branches, fallback):
    return "switch (" + var + ") {\n" + "\n".join(branches) + "\n}\n" + fallback


def catalogue():
    rows = {int(row["id"][1:]): row for row in table("Dialogue/English.tsv") if int(row["id"][1:]) in VISIBLE}
    needs = set().union(*(fields(row["requires_all"]) for row in rows.values()))
    baseline = {r["key"] for r in table("Flags/Mod-Flag-Sheet.tsv") if r["initial"] == "1"}
    receipts = defaultdict(list)
    for row in table("Bindings/Receipts.tsv"):
        if row["event"].startswith("page.") and row["key"] in needs:
            receipts[row["event"]].append(row["key"])
    receipts.update(EXTRA)
    groups = defaultdict(list)
    for n, row in rows.items():
        if row["event"].startswith("page."):
            groups[row["event"]].append(n)
    events = {key: i for i, key in enumerate(sorted(groups.keys() | receipts.keys()), 1)}
    hooks = {r["event"]: r for r in table("Bindings/Hooks.tsv")}
    # A page's actor must be the native owner that resolved it, including in multi-target encounters.
    keycases = []
    for event, number in events.items():
        _, scope, key = event.split(".")
        if event not in EXTRA and hooks[event]["selector"] != 'scr_gettext("' + key + '"':
            raise ValueError("Unexpected page selector: " + event)
        keycases.append(f"case {q(key)}: return scr_ue_tag(text, {number}, {-1 if scope == 'fight' else scope});")
    if len(keycases) != len({e.split(".")[-1] for e in events}):
        raise ValueError("One translation key has multiple native scopes.")
    known = set().union(*receipts.values(), *(fields(r["after_delivery"]) for r in rows.values()))
    known.update("world.crossed pap.tip flowey.tip sans.knows_refusal flowey.knows_refusal flowey.advice pap.ownanswer vendor.claimed dog.saw_husband_die dog.saw_wife_die".split())
    known = {key for key in known if not key.startswith("fight.") and key != "flowey.firstmiss"}
    route_scripts, route_keys, route_receipts = route_reactions.compile_dialogue()
    chat_scripts, chat_keys, chat_receipts = conversations.catalog()
    known.update(route_keys | chat_keys)
    source = [f"case {events[event]}: return {q('|'.join(keys))};" for event, keys in receipts.items()]
    source.extend(route_receipts + chat_receipts)
    pages, options = [], []
    for n, row in rows.items():
        lines = wrap(row)
        effects = "|".join(fields(row["after_delivery"]))
        if effects:
            source.append(f"case {20000+n}: return {q(effects)};")
        writes = " ".join(f"parts[{i}] = {q(part)};" for i, part in enumerate(lines))
        pages.append(f"case {n}: {writes} total = {len(lines)}; break;")
    for event, choices in groups.items():
        arms = []
        for n in sorted(choices, key=lambda i: -int(rows[i]["priority"])):
            terms = []
            for key, val in fields(rows[n]["requires_all"]).items():
                if key in baseline:
                    assert val == "1"
                    continue
                if key == "flowey.prior":
                    pred = '(instance_exists(argument1) && variable_instance_exists(argument1, "ue_flowey_prior"))'
                elif key.startswith("fight.") or key == "flowey.firstmiss":
                    pred = f'(instance_exists(argument1) && variable_instance_exists(argument1, {q(key.replace(".", "_"))}))'
                else:
                    if key not in known:
                        raise ValueError("Missing reader input " + key)
                    pred = f"ds_map_exists(global.ue_run, {q(key)})"
                terms.append(pred if val == "1" else "!" + pred)
            arms.append(f"if ({' && '.join(terms) or 'true'}) return {n};")
        options.append(f"case {events[event]}: " + " ".join(arms) + " break;")
    scripts = {k: gml(k) for k in ["ack", "admit_choice", "choice", "copy_pages", "prompt", "tag", "kid_offer", "joke_prompt", "gaze", "turnline", "loss", "load", "save"]}
    scripts.update(route_scripts)
    scripts.update(chat_scripts)
    scripts["load"] = scripts["load"].replace("repeat (256)", f"repeat ({len(known)+1})")
    # These lines are privately exchanged. Their exact utterance and participants live in the catalogue.
    private = []
    for row in table("Dialogue/English.tsv"):
        n = int(row["id"][1:])
        if n not in (70, 78, 79, 98, 99):
            continue
        guards = []
        for key, value in fields(row["requires_all"]).items():
            if key in baseline:
                continue
            pred = f"ds_map_exists(global.ue_run, {q(key)})"
            guards.append(pred if value == "1" else "!" + pred)
        writes = " ".join(f"ds_map_set(global.ue_run, {q(key)}, 1);" for key in fields(row["after_delivery"]))
        private.append(f"case {n}: if ({' && '.join(guards)}) {{ {writes} }} break;")
    scripts["private"] = switched("argument0", private, "")
    status = []
    for n in (28, 30, 109, 110, 111, 112):
        if n in (28, 30):
            attributed = rows[n]["speaker"] + " says, '" + rows[n]["english"] + "'"
            lines = textwrap.wrap(attributed, width=29)
            assert len(lines) <= 3
            one = "* " + "&  ".join(lines)
        else:
            one, = wrap(rows[n])
        status.append(f"case {n}: return {q(one)};")
    scripts["status_text"] = switched("argument0", status, 'return "";')
    scripts.update(active='return variable_global_exists("ue_run") && global.language == "en" && global.flag[7] == 0 && !ds_map_exists(global.ue_run, "world.crossed");',
                   source=switched("argument0", source, 'return "";'),
                   known=switched("argument0", [f"case {q(k)}:" for k in sorted(known)] + ["return true;"], "return false;"),
                   select=switched("argument0", options, "return 0;"),
                   emit="var parts, total; total = 0;\n" + switched("argument0", pages, gml("emit_tail")),
                   lines="return scr_ue_emit(argument0, argument1, argument2, argument3, false);",
                   dialog='var ending = "/%%"; if (argument_count > 2) ending = argument[2]; return scr_ue_emit(argument0, argument1, ending, id, true);')
    return scripts, switched("text_id", keycases, "return text;"), events


def run(cli, *args):
    proc = subprocess.run([str(cli), *map(str, args)], capture_output=True, text=True)
    if proc.returncode or re.search(r"(?:Exception:|error CS\d+|Script execution failed|compilation errors)", proc.stderr + proc.stdout, re.I):
        raise RuntimeError((proc.stderr + proc.stdout)[-7000:])


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def build(cli, game, out, libs=None):
    source = game / "assets/game.unx"
    if digest(source) != SHA:
        raise ValueError("Requires the clean Steam Linux 1.08 archive.")
    if out.exists() or out.is_relative_to(game) or game.is_relative_to(out):
        raise ValueError("Choose a new, separate output folder.")
    out.parent.mkdir(parents=True, exist_ok=True)
    scripts, translation, events = catalogue()
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        work = Path(tmp)
        intermediate = work / "toriel.unx"
        run(cli, "load", source, "-s", ROOT / "patch/toriel_dummy.csx", "-o", intermediate)
        edits = defaultdict(list)

        def change(entry, anchor, new):
            edits["gml_" + entry].append((anchor, new))

        def prepend(entry, name):
            change(entry, None, gml(name))

        change("Script_scr_gettext", "return text;", translation)
        change("Script_SCR_GAMESTART", "global.ue_tor_dummy = 0;", "global.ue_tor_dummy = 0;\n" + gml("start"))
        for key, fn in [("scr_load", "load"), ("scr_saveprocess", "save")]:
            close = "ossafe_file_text_close(myfileid);"
            addon = f"scr_ue_{fn}(myfileid);\n"
            if fn == "load":
                addon += 'if (global.currentroom >= room_water1 && global.currentroom <= room_sanscorridor) ds_map_set(global.ue_run, "world.crossed", 1);\n'
            change("Script_" + key, close, addon + close)
        for name, iterator in [("Object_obj_base_writer_Create_0", "var n = 0; global.msg[n] != \"%%%\"; n++"),
                               ("Object_OBJ_NOMSCWRITER_Create_0", "var n = 0; global.msg[n] != \"%%%\"; n++"),
                               ("Script_scr_msgup", "n = 0; global.msg[n] != \"%%%\"; n += 1")]:
            change(name, "for (" + iterator + ")\n{\n    mystring[n] = global.msg[n];\n}", "scr_ue_copy_pages();")
        execute = "script_execute(SCR_TEXT, global.msc);"
        change("Script_scr_msgup", execute, "if (!scr_ue_chat_choice() && !scr_ue_topic_choice() && !scr_ue_choice()) " + execute)
        change("Object_obj_base_writer_Other_10", None, route_reactions.body("flowey_ack") + "\nif (halt == 1 || halt == 2 || halt == 4) scr_ue_ack();")
        percent = 'else if (ch == "%")\n    {'
        change("Object_obj_base_writer_Draw_0", percent, percent + "\n        scr_ue_ack();")
        damage = "global.xpreward[3] += global.xpreward[myself];"
        change("Script_scr_monsterdefeat", damage, "scr_ue_dust();\n    scr_ue_loss();\n    " + damage)
        native_turn = "instance_create(global.idealborder[0], global.idealborder[2], OBJ_WRITER);\n        global.bmenuno = 0;"
        change("Object_obj_battlecontroller_Step_0", native_turn,
               '''var ue_status = scr_ue_retreat();
        if (ue_status != "" && scr_monstersum() == 0) {
            ue_last_fled = ue_status;
            global.bmenuno = 0;
            global.myfight = 0;
            global.mnfight = 0;
            exit;
        }
        var ue_normal = global.msg[0];
        if (ue_status == "") ue_status = scr_ue_turnline();
        '''
               'if (ue_status != "") global.msg[0] = ue_status;\n        ' +
               native_turn.replace("global.bmenuno = 0;", "global.msg[0] = ue_normal;\n        global.bmenuno = 0;"))
        change("Object_obj_base_writer_Draw_0", "__APPEND__", gml("solo_delivery"))
        prepend("Object_obj_mainchara_Create_0", "arrival")
        prepend("Object_obj_floweybattle1_Alarm_6", "flowey_followup")
        prepend("Object_obj_papyrus_houseoutside_Alarm_0", "pap_door")
        prepend("Object_obj_paphouse_entrance_Alarm_0", "facade")
        change("Object_obj_paphouse_entrance_Other_12", None,
               'if (scr_ue_active() && global.flag[88] == 1 && ds_map_exists(global.ue_run, "pap.pressed")) exit;')
        dialog = "mydialoguer = instance_create(0, 0, obj_dialoguer);"
        change("Object_obj_sans_room_Create_0", None, "ue_gaze = -1;")
        change("Object_obj_sans_room_Step_1", "__APPEND__", "scr_ue_gaze();")
        change("Object_obj_sans_room_Alarm_0", dialog, gml("sans_station") + "\n" + dialog)
        spawn = "papyrus = instance_create(300, 60, obj_papyrus_room);"
        change("Object_obj_papyrus5_Create_0", spawn, spawn + '''
        if (scr_ue_active() && global.flag[67] == 0 && scr_murderlv() < 7) {
            scr_ue_private(70);
        }''')
        private_history = 'global.msg[2] = scr_gettext("obj_floweytrigger2_197");'
        change("Object_obj_floweytrigger2_Step_0", private_history, 'ue_flowey_prior = 1;\n' + private_history)
        for person in ("monsterkid1", "slimedaughter"):
            prepend("Object_obj_townnpc_" + person + "_Alarm_0", "kids")
        daughter = "Object_obj_townnpc_slimedaughter_Create_0"
        last = "if (scr_murderlv() >= 7)\n{\n    instance_destroy();\n}"
        change(daughter, last, last + "\n" + gml("visitor"))
        for actor in ("nicecreamguy", "smallweb", "nicesnowman"):
            prepend("Object_obj_" + actor + "_Alarm_0", actor)
        route_reactions.bind(change)
        conversations.bind(change)

        def dump(archive, names, label):
            folder = work / label
            run(cli, "dump", archive, "-o", folder, *(arg for name in names for arg in ("-c", name)))
            return {name: (folder / "CodeEntries" / (name + ".gml")).read_text() for name in names}
        native = dump(intermediate, edits, "before")
        modified = {"gml_Script_scr_ue_" + k: v for k, v in scripts.items()}
        for entry, operations in edits.items():
            body = native[entry]
            for old, new in operations:
                if old is None:
                    body = new + "\n" + body
                elif old == "__APPEND__":
                    body += "\n" + new
                elif body.count(old) == 1:
                    body = body.replace(old, new)
                else:
                    raise ValueError(f"{entry}: expected one match for {old!r}")
            modified[entry] = body
        cs = ["EnsureDataLoaded();", "var imports = new UndertaleModLib.Compiler.CodeImportGroup(Data);"]
        for entry, body in modified.items():
            path = work / (entry + ".gml")
            path.write_text(body)
            cs.append(f"imports.QueueReplace({q(entry)}, System.IO.File.ReadAllText({q(str(path))}));")
        driver = work / "apply.csx"
        driver.write_text("\n".join(cs + ["imports.Import();"]))
        candidate = work / "chapter.unx"
        run(cli, "load", intermediate, "-s", driver, "-o", candidate)
        controls = ["gml_Script_scr_itemget", "gml_Script_SCR_TEXT", "gml_Object_obj_dummymonster_Step_0"]
        before = dump(intermediate, controls, "control")
        after = dump(candidate, list(modified) + controls, "after")
        for entry, code in after.items():
            if entry in controls:
                assert code == before[entry], entry
            else:
                calls = set(re.findall(r'\bscr_ue_\w+(?=\()', modified[entry]))
                if not code.strip() or "DECOMPILER FAILED" in code or any(call + "(" not in code for call in calls):
                    raise ValueError("Round-trip check failed: " + entry)
        if len(re.findall(r'case "', after["gml_Script_scr_gettext"])) != len(events):
            raise ValueError("Native lookup case count changed.")
        subprocess.run([sys.executable, ROOT / "tests/verify_snowdin.py",
                        "--compiled-dir", work / "after/CodeEntries"], check=True)
        layout = work / "playtest"
        shutil.copytree(game, layout / "game", symlinks=False)
        archive = layout / "game/assets/game.unx"
        shutil.copyfile(candidate, archive)
        if digest(archive) != digest(candidate) or digest(source) != SHA:
            raise ValueError("Archive copy failed verification.")
        if libs is None:
            libs = game.parent / "SteamLinuxRuntime/steam-runtime/lib/i386-linux-gnu"
        compat = layout / "game/compat"
        compat.mkdir(exist_ok=True)
        for name in ("libssl.so.1.0.0", "libcrypto.so.1.0.0"):
            shutil.copy2(libs / name, compat / name)
        shutil.copy2(ROOT / "tools/play-snowdin.sh", layout / "Play.sh")
        instruction = layout / "PLAYTEST.txt"
        instruction.write_text("Run ./Play.sh from your graphical desktop. Saves stay in profile/.\n"
                               "See TIGs/GameMaker/Linux-v1.08/Snowdin-Playtest.md in the project.\n")
        layout.rename(out)
        print(f"{len(VISIBLE)+2} chapter dialogue rows plus route conversations, {len(events)} page bindings, {len(modified)} compiled entries.\n"
              f"Game archive {digest(out / 'game/assets/game.unx')}\n{out / 'Play.sh'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cli", type=Path)
    parser.add_argument("game_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--runtime-libs", type=Path)
    opt = parser.parse_args()
    build(opt.cli.resolve(), opt.game_dir.resolve(), opt.output_dir.resolve(), opt.runtime_libs)
