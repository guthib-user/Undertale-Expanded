if (!variable_global_exists("ue_offer_topic") || global.ue_offer_topic == 0) exit;
ue_topic = global.ue_offer_topic;
global.ue_offer_topic = 0;
ue_topic_room = room;
if (ue_topic == 10)
{
    scr_ue_handoff(9,9220,"Before she leaves...", "Stay a bit", "I'm ready");
    exit;
}
if (ue_topic == 11)
{
    scr_ue_handoff(3,9222,"Walk together?", "Slow down", "Keep up");
    exit;
}
ue_native_msc = global.msc;
ue_native_face = global.facechoice;
ue_native_emotion = global.faceemotion;
ue_native_typer = global.typer;
var i = 0;
while (global.msg[i] != "%%%")
{
    ue_original[i] = global.msg[i];
    i++;
}
ue_original[i] = "%%%";
global.msc = 9200;
if (ue_topic == 9) scr_ue_prompt("At the Echo Flower...", "Listen", "Speak");
else scr_ue_prompt("What do you say?", "Talk", "Ask");
global.facechange = 1;
SCR_TEXTTYPE(5);
