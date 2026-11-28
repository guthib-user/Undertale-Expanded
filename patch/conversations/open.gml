// Called in the target of the player's ordinary confirm interaction.
if (!variable_global_exists("ue_run") || global.language != "en" || global.interact != 0 ||
    global.inbattle != 0 || instance_exists(obj_dialoguer) || instance_exists(OBJ_WRITER)) return false;

var person = scr_ue_chat_profile();
if (person == "") return false;
var prior_choice = global.choice;
var prior_msc = global.msc;
var prior_face = global.facechoice;
var prior_typer = global.typer;
var prior_emotion = global.faceemotion;
var slot = 0;
while (global.msg[slot] != "%%%") { ue_chat_saved[slot] = global.msg[slot]; slot++; }
ue_chat_saved[slot] = "%%%";
global.interact = 1;
scr_ue_chat_menu(person,0);
var box = instance_create(0,0,obj_dialoguer);
box.ue_chat_target = id;
box.ue_chat_room = room;
box.ue_prior_choice = prior_choice;
box.ue_prior_msc = prior_msc;
box.ue_prior_face = prior_face;
box.ue_prior_typer = prior_typer;
box.ue_prior_emotion = prior_emotion;
box.ue_prior_pages = ue_chat_saved;
box.writer.ue_chat_box = box;
box.writer.ue_chat_person = person;
return true;
