if (variable_instance_exists(id, "ue_timed_slot") && ue_timed_slot >= 0 &&
    stringno == ue_timed_slot && stringpos >= string_length(originalstring))
{
    scr_ue_ack();
    ue_timed_slot = -1;
}
if (variable_instance_exists(id, "ue_solo_pending") && ue_solo_pending > 0 &&
    stringno == ue_solo_slot && stringpos >= string_length(originalstring))
{
    var witness = ue_solo_who;
    if ((ue_solo_pending == 28 || ue_solo_pending == 30) && instance_exists(witness))
        witness.ue_reply_pending = ue_solo_pending;
    else if (instance_exists(witness) && !variable_instance_exists(witness, "ue_spouse_line_seen"))
    {
        witness.ue_spouse_line_seen = 1;
        witness.ue_loss_victim = id;
        witness.ue_loss_pending = ue_solo_pending;
    }
    ue_solo_pending = 0;
}
