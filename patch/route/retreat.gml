// Called only when the border has settled after the attack. No attack or choice is in progress.
if (!scr_ue_field()) return "";
for (var slot = 0; slot < 3; slot++)
{
    if (global.monster[slot] != 1) continue;
    var who = global.monsterinstance[slot];
    if (!instance_exists(who) || !variable_instance_exists(who,"ue_will_leave")) continue;
    var words = "* Chilldrake backs away.&* This time nobody follows.";
    if (who.object_index == obj_whimsun) words = "* Whimsun slips past you&  and keeps going.";
    with (who)
    {
        ue_retreating = 1;
        instance_destroy();
    }
    return words;
}
return "";
