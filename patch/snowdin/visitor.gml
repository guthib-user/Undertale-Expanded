if (scr_ue_active() && global.ue_arrived_from == room_tundra_town && room == room_tundra_town2 &&
    ds_map_exists(global.ue_run, "kid.invited") && !ds_map_exists(global.ue_run, "slime.turn") &&
    global.plot <= 100 && global.flag[67] == 0 && scr_deaddog() == 0 && scr_murderlv() < 7 &&
    !instance_exists(obj_townnpc_monsterkid1))
{
    if (collision_rectangle(96, 156, 109, 171, obj_solidparent, false, true) == noone)
    {
        ue_visitor = scr_marker(102, 164, spr_mkid_l);
        ue_visitor.depth = depth - 1;
    }
}
