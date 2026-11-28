"""Bindings for the first-person patrol report, local encounter evidence and conversation topics."""
import csv
from pathlib import Path
import textwrap

HERE = Path(__file__).resolve().parents[1] / "patch/route"
DUST_ROOMS = (17, 21, 22, 23, 24, 25, 26, 46, 48, 50, 57, 64, 67)


def body(name):
    return (HERE / (name + ".gml")).read_text().strip()


def compile_dialogue():
    with (HERE / "dialogue.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    keys = {f"dust.{room}.{tier}" for room in DUST_ROOMS for tier in (1, 2, 3)}
    keys.update(f"posts.told.{n}" for n in (2, 3, 4, 5))
    keys.update("pair.dead.husband pair.dead.wife pair.spared.husband pair.spared.wife".split())
    receipts = [f'case {31500+n}: return "posts.told.{n}";' for n in (2, 3, 4, 5)]
    out = ["var offset = argument1;", "var receipt = 31000 + argument0;", "switch(argument0) {"]
    prefixes = {"Papyrus": r"\F4\TP", "Undyne": r"\F0\TU", "Toriel": r"\F1\TT", "Sans": r"\F3\Ts", "Monster Kid": r"\F0\T0"}
    for row in rows:
        n = int(row["id"])
        key = row["key"]
        if n == 15:
            out.append("case 15: receipt = 31500 + ue_topic;")
        else:
            out.append(f"case {n}:")
            if key != "-":
                keys.update(key.split("|"))
                receipts.append(f'case {31000+n}: return "{key}";')
        speaker = row["speaker"]
        pap = speaker == "Papyrus"
        pages = []
        for beat in row["pages"].split("|"):
            lines = textwrap.wrap(beat, width=16 if pap else 25, break_long_words=False)
            for i in range(0, len(lines), 3):
                pages.append(("" if pap else "* ") + ("&" if pap else "&  ").join(lines[i:i+3]))
        pages[0] = prefixes.get(speaker, r"\F0\T0") + pages[0]
        for i, page in enumerate(pages):
            if '"' in page or "/" in page or "%" in page:
                raise ValueError(page)
            suffix = ' + argument2' if i == len(pages)-1 else ' + "/"'
            out += [f'global.msg[offset] = "{page}"{suffix};', 'offset++;']
        out.append("break;")
    out += ["}", "global.msg[offset] = \"%%%\";",
            "global.msg[offset-1] += chr(30) + string(receipt) + chr(31) + string(id);", "return offset;"]
    scripts = {k: body(k) for k in ("handoff", "flowey_pages", "field", "passage", "pair", "seat", "contact", "offer", "ring", "topic_choice", "dust", "intro", "bubble", "retreat")}
    scripts["speak"] = "\n".join(out)
    return scripts, keys, receipts


def bind(change):
    dialog = "mydialoguer = instance_create(0, 0, obj_dialoguer);"
    def offer(actor, group, when):
        change("Object_obj_" + actor + "_Alarm_0", dialog,
               f'if (global.language == "en" && global.flag[7] == 0 && global.msc == 0 && ({when})) global.ue_offer_topic = {group};\n' + dialog)
    offer("papyrus_room", 1, "room == room_tundra_town || room == room_tundra_xoxopuzz")
    for actor, group in [("doggo",2),("mandog",3),("womandog",4),("hotandbothered",5)]:
        offer("grillbynpc_" + actor, group, "room == room_tundra_grillby && global.flag[89] != 1")
    tor = "global.msc = 220;"
    change("Object_obj_torieltrigger4_Step_0", tor, tor + '\n        if (scr_ue_active()) global.ue_offer_topic = 10;')
    welcome = 'global.msg[0] = scr_gettext("obj_torieltrigger7_243");'
    change("Object_obj_torieltrigger7_Step_0", welcome, welcome + '''
        if (scr_ue_active() && (ds_map_exists(global.ue_run,"tor.asked_stay") || ds_map_exists(global.ue_run,"tor.ready")))
        {
            global.msg[0] = string_copy(global.msg[0],1,string_pos("/",global.msg[0]));
            if (ds_map_exists(global.ue_run,"tor.asked_stay")) scr_ue_speak(44,1,"/%%");
            else scr_ue_speak(45,1,"/%%");
        }''')
    offer("sans_room", 8, "room >= 44 && room <= 67")
    flower = "room == room_water_savepoint1"
    change("Object_obj_echoflower_Alarm_0", dialog, '''
if (room == room_water_savepoint1 && global.flag[7] == 0 && global.language == "en")
{
    if (ds_map_exists(global.ue_run,"echo.wait")) scr_ue_speak(40,0,"/%%");
    if (ds_map_exists(global.ue_run,"echo.ahead")) scr_ue_speak(41,0,"/%%");
}
''' + dialog)
    offer("echoflower", 9, flower)
    change("Script_scr_monsterdefeat", None, "scr_ue_pair();")
    for obj, person, other, line in [("mandog","husband","wife",26),("womandog","wife","husband",27)]:
        mercy = "if (global.mercyuse == 0)\n    {\n        script_execute(scr_mercystandard);"
        change("Object_obj_" + obj + "_Step_0", mercy, mercy.replace("script_execute", "scr_ue_passage();\n        script_execute"))
        actor = "Object_obj_grillbynpc_" + obj
        change(actor + "_Create_0", "if (global.flag[53] == 1)", f'if (!scr_ue_seat("{person}"))')
        # Override the routine married greeting only for the person we saw get home alive.
        change(actor + "_Alarm_0", dialog, f'''
if (global.language == "en" && global.flag[7] == 0 && room == room_tundra_grillby &&
    ds_map_exists(global.ue_run,"pair.spared.{person}") && ds_map_exists(global.ue_run,"pair.dead.{other}") &&
    ds_map_exists(global.ue_run,"dog.saw_{other}_die")) scr_ue_speak({line},0,"/%%");
''' + dialog)
    change("Script_scr_mercystandard", "__APPEND__", '''
if (variable_instance_exists(id,"ue_spare_turn") && global.turn > ue_spare_turn &&
    global.monsterhp[myself] == ue_spare_hp) mercy = -1;''')
    offer("librarynpc_lizard1", 7, "room == 74")
    # This alarm has a second writer in a forced later scene. Only bind the ordinary exit.
    block = "if (global.plot != 112)\n{\n    " + dialog
    change("Object_obj_townnpc_monsterkid1_Alarm_0", block, block.replace(dialog,
           'if (global.language == "en" && global.flag[7] == 0 && (room == 68 || room == 83) && scr_murderlv() < 7) global.ue_offer_topic = 6;\n    ' + dialog))
    call = "global.flag[462] += 1;"
    change("Script_scr_papcall", call, call + '''
if (global.language == "en" && global.flag[7] == 0 && noresponse == 0 && tired == 0 && dontplay == 0 && u == 0 &&
    global.msg[0] == scr_gettext("scr_papcall_7") && global.msg[1] != scr_gettext("scr_papcall_8") && global.flag[88] >= 4 && global.plot >= 100 && room >= 44 && room <= 111 &&
    !(room == 86 && global.plot < 106))
    global.ue_offer_topic = 1;''')
    change("Object_obj_mainchara_Step_0", "__APPEND__", "scr_ue_ring();")
    fog = 'global.msg[8] = scr_gettext("obj_papyrus8_450");'
    change("Object_obj_papyrus8_Step_0", fog, fog + '''
    if (scr_ue_contact())
    {
        global.msg[8] = string_delete(global.msg[8],string_length(global.msg[8])-1,2);
        scr_ue_speak(24,9,"/%%");
    }''')
    for encounter in ("undyneencounter1","undyneencounter3"):
        anchor = "if (cn == 4)\n    {"
        change("Object_obj_" + encounter + "_Step_0", anchor, anchor + "\n" + body("chase"))
        generator, alarm = ("obj_uspeargen", 0) if encounter.endswith("1") else ("obj_speartilegen", 3)
        spawn = f"sp = instance_create(undyne.x, undyne.y, {generator});"
        change("Object_obj_" + encounter + "_Step_0", spawn, spawn +
               f'\n        if (variable_instance_exists(id,"ue_radio_box") && ds_map_exists(global.ue_run,"undyne.heard_report")) sp.alarm[{alarm}] += 30;')
    last = 'global.msg[3] = scr_gettext("obj_monsterkidtrigger4_69");'
    change("Object_obj_monsterkidtrigger4_Step_0", last, last + '''
    if (global.language == "en" && ds_map_exists(global.ue_run,"kid.heard_worry")) scr_ue_speak(32,0,"/%%");
    else if (global.language == "en" && global.flag[7] == 0) global.ue_offer_topic = 11;''')
    change("Object_obj_battlecontroller_Create_0", "global.msg[4] = global.msg[0];",
           "scr_ue_intro();\nglobal.msg[4] = global.msg[0];")
    bubble = "blconwd = instance_create(blcon.x + 15, blcon.y + 10, OBJ_NOMSCWRITER);"
    for mob in ("chilldrake","snowdrake","icecap","jerry","froggit","whimsun","lesserdoge","mandog","womandog"):
        change("Object_obj_" + mob + "_Alarm_6", bubble, "scr_ue_bubble();\n" + bubble)
    # These two retreating species have native actor-part cleanup in Destroy.
    change("Script_scr_monsterdefeat", None, '''
if (variable_instance_exists(id,"ue_retreating"))
{
    global.monster[myself] = 0;
    exit;
}''')
    won = 'global.msg[0] += "/%";'
    change("Object_obj_battlecontroller_Step_0", won, won + '''
                if (variable_instance_exists(id,"ue_last_fled"))
                {
                    global.msg[1] = global.msg[0];
                    global.msg[0] = ue_last_fled + "/";
                    global.msg[2] = "%%%";
                }''')
    change("Object_obj_friendlypellet_Collision_749", None, '''
if (instance_exists(obj_floweybattle1))
{
    var fc = instance_find(obj_floweybattle1,0);
    if (variable_instance_exists(fc,"blconwriter") && instance_exists(fc.blconwriter) &&
        variable_instance_exists(fc.blconwriter,"ue_flowey_controller")) exit;
}''')
