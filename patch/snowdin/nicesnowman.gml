if (scr_ue_active() && room == 51 && global.flag[56] == 1 && scr_murderlv() < 2 &&
    ds_map_exists(global.ue_run, "snowman.received"))
{
    scr_itemcheck(16);
    if (haveit == 1)
    {
        myinteract = 3;
        global.msc = 9016;
        global.typer = 5;
        global.facechoice = 0;
        global.faceemotion = 0;
        scr_ue_prompt("The piece is in your bag.", "Talk", "Show it");
        mydialoguer = instance_create(0, 0, obj_dialoguer);
        exit;
    }
}
