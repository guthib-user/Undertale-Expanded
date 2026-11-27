if (scr_ue_active() && !ds_map_exists(global.ue_run, "slime.turn") &&
    global.plot <= 100 && global.flag[67] == 0 && scr_deaddog() == 0 && scr_murderlv() < 7)
{
    if (room == room_tundra_town && ds_map_exists(global.ue_run, "town.townnpc_monsterkid1") &&
        !ds_map_exists(global.ue_run, "kid.invited"))
    {
        myinteract = 3;
        global.msc = 9020;
        global.typer = 5;
        global.facechoice = 0;
        scr_ue_prompt("Invite Kid across town?", "Talk", "Invite");
        mydialoguer = instance_create(0, 0, obj_dialoguer);
        exit;
    }
    if (room == room_tundra_town2 && ds_map_exists(global.ue_run, "town.townnpc_slimedaughter"))
    {
        myinteract = 3;
        global.msc = 9022;
        global.typer = 5;
        global.facechoice = 0;
        scr_ue_prompt("Who gets to pick the game?", "Talk", "Her turn");
        mydialoguer = instance_create(0, 0, obj_dialoguer);
        exit;
    }
}
