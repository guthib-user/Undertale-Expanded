if (variable_global_exists("ue_run"))
{
    var from_room = global.ue_last_room;
    if (room == room_water1 && from_room == room_fogroom)
        ds_map_set(global.ue_run, "world.crossed", 1);
    global.ue_arrived_from = from_room;
    global.ue_last_room = room;
    if (global.language == "en" && !ds_map_exists(global.ue_run, "world.crossed") &&
        from_room == room_tundra_town && global.flag[7] == 0 && global.flag[67] == 0 &&
        global.flag[88] == 1 && ds_map_exists(global.ue_run, "pap.refused") && scr_murderlv() < 7)
    {
        if (room == room_tundra_grillby && global.flag[89] != 1)
            scr_ue_private(78);
        if (room == room_tundra_town2)
        {
            scr_ue_private(79);
            scr_ue_private(98);
            scr_ue_private(99);
        }
    }
}
