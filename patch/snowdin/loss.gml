// Called before native defeat clears the victim's slot. Only a resolved damage arm qualifies.
if (room != room_battle || !scr_ue_active() || global.ue_last_room < 4 || global.ue_last_room > 81) exit;
if (!(global.battlegroup >= 4 && global.battlegroup <= 18) && global.battlegroup != 25 &&
    !(global.battlegroup >= 30 && global.battlegroup <= 36) &&
    !(global.battlegroup >= 120 && global.battlegroup <= 134)) exit;
if (killed != 1 || global.monsterinstance[myself] != id || global.hurtanim[myself] != 2 ||
    global.monsterhp[myself] > 0 || takedamage <= 0 || variable_instance_exists(id, "ue_loss_handled")) exit;
ue_loss_handled = 1;
for (var slot = 0; slot < 3; slot++)
{
    if (slot == myself || global.monster[slot] != 1 || global.monsterhp[slot] <= 0) continue;
    var witness = global.monsterinstance[slot];
    if (!instance_exists(witness)) continue;
    if (global.battlegroup == 25)
    {
        if (object_index == obj_mandog && witness.object_index == obj_womandog)
            ds_map_set(global.ue_run, "dog.saw_husband_die", 1);
        if (object_index == obj_womandog && witness.object_index == obj_mandog)
            ds_map_set(global.ue_run, "dog.saw_wife_die", 1);
    }
    else
    {
        witness.ue_loss_victim = id;
        witness.ue_loss_pending = 111;
        if (object_index == obj_jerry)
        {
            witness.ue_loss_pending = 112;
            witness.fight_saw_jerry = 1;
        }
        else witness.fight_saw_ordinary = 1;
    }
}
