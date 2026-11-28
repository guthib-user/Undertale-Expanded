// Run after the native dialoguer notices its own writer is gone, before destroying the box.
if (variable_instance_exists(id,"ue_chat_target") && room == ue_chat_room)
{
    if (global.interact == 1) global.interact = 0;
    global.choice = ue_prior_choice;
    global.msc = ue_prior_msc;
    global.facechoice = ue_prior_face;
    global.typer = ue_prior_typer;
    global.faceemotion = ue_prior_emotion;
    // Resumed actors often fill only their first few slots and rely on the initialized tail.
    for (var clear_slot = 0; clear_slot < 16; clear_slot++) global.msg[clear_slot] = "%%%";
    var slot = 0;
    while (ue_prior_pages[slot] != "%%%") { global.msg[slot] = ue_prior_pages[slot]; slot++; }
    global.msg[slot] = "%%%";
    if (variable_instance_exists(id,"ue_chat_resume") && instance_exists(ue_chat_target))
        ue_chat_target.myinteract = 1;
}
