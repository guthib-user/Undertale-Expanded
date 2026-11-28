// Native speech and attack timers still own the turn. A later stronger cue can interrupt a routine.
if (!scr_ue_field()) exit;
var dense = ds_map_exists(global.ue_run,"dust." + string(global.ue_last_room) + ".3");
var hurt = global.monsterhp[myself] * 2 <= global.monstermaxhp[myself];
var seen = variable_instance_exists(id,"fight_saw_ordinary") || variable_instance_exists(id,"fight_saw_jerry");
var level = 0;
var words = "";
if (dense) level = 1;
if (hurt || seen) level = 2;
if (object_index == obj_mandog || object_index == obj_womandog)
{
    if (object_index == obj_mandog && ds_map_exists(global.ue_run,"dog.saw_wife_die") && !instance_exists(obj_womandog))
    { level = 3; words = "Don't&touch&her."; }
    else if (object_index == obj_womandog && ds_map_exists(global.ue_run,"dog.saw_husband_die") && !instance_exists(obj_mandog))
    { level = 3; words = "(Stay&away from&him.)"; }
    if (level == 3 && variable_instance_exists(id,"ue_spare_turn") && ue_spare_hp == global.monsterhp[myself])
    {
        level = 4;
        if (object_index == obj_mandog) words = "Back up.&Let me&through.";
        else words = "(Give me&a way&out.)";
    }
    else if (level != 3 && global.flag[52] == 1)
    {
        level = 1;
        if (object_index == obj_mandog) words = "Doggo?&Two barks&if it's&you.";
        else words = "(Listen.&Anything?)";
    }
}
else if (level > 0)
{
    if (object_index == obj_chilldrake) words = "Please&don't&hurt me.";
    if (object_index == obj_snowdrake) words = "I had a&joke.&Forget it.";
    if (object_index == obj_icecap) words = "Don't&grab my&hat.";
    if (object_index == obj_whimsun) words = "Can I&go now?";
    if (object_index == obj_froggit) words = "Ribbit..";
    if (object_index == obj_jerry) words = "Can we&go back?";
    if (object_index == obj_lesserdoge) words = "(Whine.)";
}
if (level == 0 || words == "") exit;
if (variable_instance_exists(id,"ue_fear_level") && ue_fear_level >= level) exit;
ue_fear_level = level;
global.msg[0] = words;
global.msg[1] = "%%%";
if (level == 2 && (object_index == obj_chilldrake || object_index == obj_whimsun))
{
    mercymod = max(mercymod,1000);
    if (hurt && (dense || seen)) ue_will_leave = 1;
}
