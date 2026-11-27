if (ue_gaze == -1) exit;
if (room != room_tundra6 || !scr_ue_active() || !instance_exists(obj_mainchara))
{
    ue_gaze = -1;
    exit;
}
if (ue_gaze == -2)
{
    if (instance_exists(mydialoguer) || myinteract == 3) exit;
    ue_gaze = 0;
}
var human = instance_find(obj_mainchara, 0);
var look = point_direction(human.x, human.y, x, y);
var toward = (round(look / 90) + 1) % 4;
if (global.interact != 0 || human.cutscene != 0 || human.x != ue_gaze_x || human.y != ue_gaze_y ||
    human.facing != toward || point_distance(x,y,human.x,human.y) > 36 ||
    collision_line((bbox_left+bbox_right)/2,bbox_top+4,(human.bbox_left+human.bbox_right)/2,
                   human.bbox_top+4,obj_solidparent,false,true) != noone)
{
    ue_gaze = -1;
    exit;
}
direction = point_direction(x, y, human.x, human.y);
ue_gaze++;
if (ue_gaze == 24)
{
    ue_gaze = -1;
    global.interact = 1;
    myinteract = 3;
    global.msc = 0;
    global.typer = 17;
    global.facechoice = 3;
    global.faceemotion = 0;
    if (ds_map_exists(global.ue_run, "sans.stare")) scr_ue_dialog(107, 0);
    else scr_ue_dialog(106, 0);
    mydialoguer = instance_create(0, 0, obj_dialoguer);
}
