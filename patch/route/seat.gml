if (global.language == "en" && global.flag[7] == 0 && room == room_tundra_grillby)
{
    if (ds_map_exists(global.ue_run,"pair.dead." + argument0)) return false;
    if (ds_map_exists(global.ue_run,"pair.spared." + argument0)) return true;
}
return global.flag[53] != 1;
