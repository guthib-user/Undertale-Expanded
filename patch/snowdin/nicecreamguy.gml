if (scr_ue_active() && room == room_tundra8 && global.flag[60] > 0 &&
    ds_map_exists(global.ue_run, "vendor.paid") && !ds_map_exists(global.ue_run, "vendor.claimed"))
{
    var topic = 0;
    if (!ds_map_exists(global.ue_run, "vendor.help")) topic = 9010;
    else if (ds_map_exists(global.ue_run, "vendor.offered")) topic = 9014;
    else if (global.hp > 0 && global.hp * 3 <= global.maxhp && instance_exists(obj_mainchara))
    {
        if (point_distance(x,y,obj_mainchara.x,obj_mainchara.y) <= 40 &&
            collision_line((bbox_left+bbox_right)/2,bbox_top+4,(obj_mainchara.bbox_left+obj_mainchara.bbox_right)/2,
                           obj_mainchara.bbox_top+4,obj_solidparent,false,true) == noone) topic = 9012;
    }
    if (topic != 0)
    {
        myinteract = 3;
        global.msc = topic;
        global.typer = 5;
        global.facechoice = 0;
        global.faceemotion = 0;
        if (topic == 9010) scr_ue_prompt("A wrapper by your shoe.", "Shop", "Return it");
        if (topic == 9012) scr_ue_prompt("The counter is close.", "Shop", "Lean");
        if (topic == 9014) scr_ue_prompt("He saved one for you.", "Shop", "Take it");
        instance_create(0, 0, obj_golddisplay);
        mydialoguer = instance_create(0, 0, obj_dialoguer);
        exit;
    }
}
