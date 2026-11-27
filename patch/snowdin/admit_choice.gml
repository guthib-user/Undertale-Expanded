if (!scr_ue_active()) return false;
switch (global.msc)
{
    case 9001:
    case 9003:
        if (room != room_tundra_town || global.flag[67] != 0 || global.flag[88] != 1 ||
            !instance_exists(obj_papyrus_houseoutside)) return false;
        if (global.msc == 9001) return ds_map_exists(global.ue_run, "pap.warned") && !ds_map_exists(global.ue_run, "pap.pressed");
        return ds_map_exists(global.ue_run, "pap.refused");
    case 9005:
    case 9007:
    case 9025:
    case 9027:
        if (room != room_tundra6 || !instance_exists(obj_sans_room)) return false;
        if (global.msc == 9025) return global.flag[202] > 0 || global.flag[203] > 0;
        if (global.msc == 9007) return ds_map_exists(global.ue_run, "sans.joke");
        return ds_map_exists(global.ue_run, "frisk.joke");
    case 9009:
        return room == room_tundra_town && instance_exists(obj_paphouse_entrance) &&
            ds_map_exists(global.ue_run, "sans.knows_refusal") && ds_map_exists(global.ue_run, "pap.refused");
    case 9011:
    case 9013:
    case 9015:
        if (room != room_tundra8 || !instance_exists(obj_nicecreamguy)) return false;
        if (global.msc == 9011) return ds_map_exists(global.ue_run, "vendor.paid");
        if (global.msc == 9013) return ds_map_exists(global.ue_run, "vendor.help") && global.hp > 0 && global.hp * 3 <= global.maxhp;
        return ds_map_exists(global.ue_run, "vendor.offered");
    case 9017:
        if (room != 51 || !instance_exists(obj_nicesnowman) || !ds_map_exists(global.ue_run, "snowman.received")) return false;
        scr_itemcheck(16);
        return haveit == 1;
    case 9019:
        return room == 20 && instance_exists(obj_smallweb) && ds_map_exists(global.ue_run, "spider.buyer");
    case 9021:
        return room == room_tundra_town && instance_exists(obj_townnpc_monsterkid1) && !ds_map_exists(global.ue_run, "kid.invited");
    case 9023:
        return room == room_tundra_town2 && instance_exists(obj_townnpc_slimedaughter) && !ds_map_exists(global.ue_run, "slime.turn");
}
return false;
