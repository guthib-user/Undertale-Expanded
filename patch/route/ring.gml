if (variable_instance_exists(id, "ue_call_box"))
{
    if (ue_call_box == noone) exit;
    if (instance_exists(ue_call_box)) exit;
    if (global.interact == 1 && !instance_exists(obj_dialoguer) && cutscene == 0) global.interact = 0;
    ue_call_box = noone;
    exit;
}
if (!scr_ue_contact() || global.flag[88] < 4 || global.flag[465] != 0 || global.plot >= 115 || ds_map_exists(global.ue_run,"pap.call_finished")) exit;
// Quiet points before the chase. Leave all forced scenes and active menus in control.
if (room != 86 && room != 91 && room != 94 && room != 95 && room != 96 && room != 98) exit;
if (global.interact != 0 || global.inbattle != 0 || cutscene != 0 || uncan != 0 || instance_exists(obj_dialoguer) || instance_exists(OBJ_WRITER)) exit;
if (!variable_instance_exists(id,"ue_call_frames")) ue_call_frames = 0;
ue_call_frames++;
if (ue_call_frames < 24) exit;
global.interact = 1;
global.msc = 9210;
global.typer = 5;
global.facechoice = 0;
global.faceemotion = 0;
snd_play(snd_phone);
scr_ue_prompt("Your phone rings.", "Answer", "Let it ring");
ue_call_box = instance_create(0,0,obj_dialoguer);
