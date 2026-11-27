var value = argument0;
var scope = argument2;
if (!scr_ue_active()) return value;
if (scope == -1)
{
    if (room != room_battle || !((global.ue_last_room >= 4 && global.ue_last_room <= 81) || global.ue_last_room == 265)) return value;
}
else if (room != scope) return value;
var owner = id;
if (scope == 307)
{
    owner = instance_find(obj_floweybattle1, 0);
    if (!instance_exists(owner)) return value;
}
return value + chr(30) + string(argument1) + chr(31) + string(owner);
