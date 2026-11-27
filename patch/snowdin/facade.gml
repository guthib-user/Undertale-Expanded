if (scr_ue_active() && global.flag[88] == 1 && ds_map_exists(global.ue_run, "pap.pressed"))
{
    myinteract = 3;
    global.msc = 0;
    global.typer = 5;
    global.facechoice = 0;
    global.faceemotion = 0;
    global.msg[0] = "* (The front door is closed.)/%%";
    global.msg[1] = "%%%";
    if (ds_map_exists(global.ue_run, "sans.knows_refusal") && !ds_map_exists(global.ue_run, "sans.place"))
    {
        global.msc = 9008;
        scr_ue_prompt("Ask about the spare plate?", "Leave", "Ask");
        global.msg[1] = global.msg[0];
        global.msg[0] = "* (A plate clinks inside.)/";
        global.msg[2] = "%%%";
    }
    mydialoguer = instance_create(0, 0, obj_dialoguer);
    exit;
}
