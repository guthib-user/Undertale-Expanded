if (scr_ue_active() && con == 0 && global.flag[67] == 0 && global.flag[88] == 1 &&
    (ds_map_exists(global.ue_run, "pap.pressed") || ds_map_exists(global.ue_run, "pap.warned")))
{
    myinteract = 3;
    global.msc = 0;
    global.typer = 19;
    global.facechoice = 4;
    global.faceemotion = 0;
    if (!ds_map_exists(global.ue_run, "pap.pressed"))
    {
        global.msc = 9000;
        scr_ue_prompt("He waits for your answer.", "Drop it", "Insult");
    }
    else if (!ds_map_exists(global.ue_run, "pap.refused")) scr_ue_dialog(74, 0);
    else if (!ds_map_exists(global.ue_run, "pap.apology"))
    {
        global.msc = 9002;
        scr_ue_prompt("Say something to Papyrus?", "Hello", "Apologize");
    }
    else scr_ue_dialog(76, 0);
    mydialoguer = instance_create(0, 0, obj_dialoguer);
    exit;
}
