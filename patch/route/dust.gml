// One mark per actual kill, capped at three per encounter room. No location guessed on import.
if (!scr_ue_field()) exit;
if (global.monsterinstance[myself] != id || global.monsterhp[myself] > 0 || global.hurtanim[myself] != 2) exit;
var stem = "dust." + string(global.ue_last_room) + ".";
for (var tier = 1; tier <= 3; tier++)
{
    var key = stem + string(tier);
    if (!scr_ue_known(key)) exit;
    if (!ds_map_exists(global.ue_run,key)) { ds_map_set(global.ue_run,key,1); exit; }
}
