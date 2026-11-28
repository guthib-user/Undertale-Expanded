"""Compile actor-specific conversations into the ordinary overworld interaction."""
import csv
import json
import re
import textwrap
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "patch/conversations"


def read_table(name):
    with (HERE / name).open() as source:
        return list(csv.DictReader(source, delimiter="\t"))


FIELDS = ("native","hello","again","ask","answer","followup","reminder","information")
STYLES = {
    "papyrus": (r"\F4\TP",16), "sans": (r"\F3\Ts",21), "toriel": (r"\F1\TT",22),
    "undyne": (r"\F5\TU",22), "alphys": (r"\F6\TA",22), "mettaton": (r"\F8\TM",22),
}


def display(person, field, words):
    if not words or any(ch in words for ch in '%/&|\\'):
        raise ValueError((person,field,words))
    if field in ("native","ask","reminder"):
        if len(words) > 11: raise ValueError((person,field,words))
        return json.dumps(words)
    prefix,width = STYLES.get(person,(r"\F0\T0",27))
    wrapped = textwrap.wrap(words, width=width, break_long_words=False, break_on_hyphens=False)
    pages = ["* " + "&  ".join(wrapped[j:j+3]) for j in range(0,len(wrapped),3)]
    if person == "papyrus":
        pages = [page.removeprefix("* ").replace("&  ","&") for page in pages]
    return '"' + prefix + json.dumps("|".join(pages))[1:]


def catalog():
    profiles = read_table("voices.tsv")
    bindings = read_table("bindings.tsv")
    grouped = defaultdict(list)
    for row in bindings:
        grouped[row["actor"]].append(row)
    keys = {p["key"] for p in profiles}
    if len(keys) != len(profiles) or keys != {b["key"] for b in bindings}:
        raise ValueError("Duplicate or unbound conversation profile")
    select = ["switch (object_index) {"]
    for actor, rows in grouped.items():
        select.append(f"case {actor}:")
        for row in rows:
            condition = row["when"]
            if condition == "*" and row != rows[-1]:
                raise ValueError("Unreachable binding for " + actor)
            guard = "" if condition == "*" else f"if ({condition}) "
            select.append(f'{guard}return "{row["key"]}";')
        select.append("break;")
    select += ["}", 'return "";']
    lines, known, receipts = ["switch (argument0) {"], set(), []
    variants = defaultdict(list)
    for row in read_table("context.tsv"):
        if row["key"] not in keys or row["field"] not in FIELDS:
            raise ValueError(row)
        variants[row["key"],row["field"]].append((row["when"],row["text"]))
    for i, p in enumerate(profiles, 41000):
        person = p["key"]
        if not re.fullmatch(r"[a-z_0-9]+",person):
            raise ValueError(person)
        known.update(("chat.met." + person, "chat.asked." + person))
        receipts.append(f'case {i}: return "chat.asked.{person}";')
        lines.append(f'case "{person}": switch (argument1) {{')
        for n, field in enumerate(FIELDS):
            lines.append(f"case {n}:")
            for condition, words in variants[person,field]:
                lines.append(f"if ({condition}) return {display(person,field,words)};")
            lines.append("return " + display(person,field,p[field]) + ";")
        lines += [f'case 8: return "{i}";',"} break;"]
    lines += ["}", 'return "";']
    scripts = {"chat_"+key:(HERE / (key+".gml")).read_text().strip()
               for key in ("open","menu","pages","choice","close")}
    scripts.update(chat_profile="\n".join(select),chat_line="\n".join(lines))
    known.update("chat.shop."+row["shop"] for row in read_table("shops.tsv"))
    return scripts,known,receipts


def bind(change):
    # This call also exists on puzzle furniture. Wrap only the four facing branches on player input.
    for direction in range(4):
        native = (f"facing = {direction};\n                    }}\n                    with (interactedobject)\n"
                  "                    {\n                        script_execute(scr_interact);")
        change("Object_obj_mainchara_Other_10", native, native.replace("script_execute(scr_interact);",
               "if (!scr_ue_chat_open()) script_execute(scr_interact);"))
    close = "if (instance_exists(writer) == 0)\n{\n    instance_destroy();"
    change("Object_obj_dialoguer_Step_0", close, close.replace("instance_destroy();", "scr_ue_chat_close();\n    instance_destroy();"))

    # Onion swims alongside the walkway and has no collision target for the normal talk button.
    # The first free native state after the introduction is 8. A submerged actor cannot answer.
    change("Object_obj_mainchara_Other_10", None, '''
if (room == room_water_onionsan && global.interact == 0 && uncan == 0 && global.facing == 2 &&
    instance_exists(obj_onionsan_event))
{
    with (obj_onionsan_event)
    {
        if ((con == 8 || con == 10) && global.flag[496] > 0 && instance_exists(onion) &&
            onion.follow == 1 && onion.on == 2 && abs(onion.x - obj_mainchara.x) < 100)
            scr_ue_chat_open();
    }
}''')
    for row in read_table("shops.tsv"):
        shop = row["shop"]
        entry = f"Object_obj_shop{shop}_Draw_0"
        remember = f'chat.shop.{shop}'
        pick = "if (menuc[3] < menumax)\n        {"
        change(entry, pick, pick + f'\n            if (global.language == "en" && murder == 0) ds_map_set(global.ue_run,"{remember}",1);')
        prompt = f'global.msg[0] = scr_gettext("{row["prompt"]}");'
        prompt_lines = textwrap.wrap(row["again"], width=10)
        if len(prompt_lines) > 4:
            raise ValueError("Shop prompt exceeds four lines: " + shop)
        words = "&".join(prompt_lines)
        change(entry,prompt,prompt + f'\n        if (global.language == "en" && murder == 0 && ds_map_exists(global.ue_run,"{remember}")) global.msg[0] = "{words}/*";')
