// Battle menu status accepts one non-blocking page. Canceling the menu restores its ordinary text.
if (room != room_battle || !scr_ue_active() || global.ue_last_room < 4 || global.ue_last_room > 81) return "";
var result = 0;
var victim = noone;
for (var slot = 0; slot < 3; slot++)
{
    if (global.monster[slot] != 1 || global.monsterhp[slot] <= 0) continue;
    var witness = global.monsterinstance[slot];
    if (!instance_exists(witness) || !variable_instance_exists(witness, "ue_loss_pending")) continue;
    if (witness.ue_loss_pending == 0) continue;
    if (result == 0)
    {
        victim = witness.ue_loss_victim;
        result = witness.ue_loss_pending;
    }
    if (witness.ue_loss_victim == victim) witness.ue_loss_pending = 0;
}
if (result == 0)
{
    for (var i = 0; i < 3; i++)
    {
        if (global.monster[i] != 1 || global.monsterhp[i] <= 0) continue;
        var speaker = global.monsterinstance[i];
        if (instance_exists(speaker) && variable_instance_exists(speaker, "ue_reply_pending"))
        {
            if (speaker.ue_reply_pending > 0)
            {
                result = speaker.ue_reply_pending;
                speaker.ue_reply_pending = 0;
                break;
            }
        }
    }
}
return scr_ue_status_text(result);
