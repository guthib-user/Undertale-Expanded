var daughter = instance_find(obj_townnpc_slimedaughter, 0);
global.msg[0] = "* (You ask her to pick&  today's game.)/";
var next_slot;
var kid_seen = false;
if (variable_instance_exists(daughter, "ue_visitor"))
{
    var kid = daughter.ue_visitor;
    if (instance_exists(kid))
        kid_seen = point_distance(kid.x,kid.y,daughter.x,daughter.y) <= 48 &&
            collision_line(kid.x,kid.y,daughter.x,daughter.y,obj_solidparent,false,true) == noone;
}
var parent = instance_find(obj_townnpc_slimedad, 0);
var dad_seen = false;
if (instance_exists(parent))
    dad_seen = point_distance(parent.x,parent.y,daughter.x,daughter.y) <= 64 &&
        collision_line(parent.x,parent.y,daughter.x,daughter.y,obj_solidparent,false,true) == noone;
if (kid_seen || dad_seen)
{
    next_slot = scr_ue_dialog(80, 1, "/");
    if (kid_seen)
    {
        if (dad_seen) next_slot = scr_ue_dialog(81, next_slot, "/");
        else next_slot = scr_ue_dialog(81, next_slot);
    }
    if (dad_seen) scr_ue_dialog(103, next_slot);
}
else scr_ue_dialog(80, 1);
return true;
