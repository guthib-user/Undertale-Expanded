if (scr_ue_active() && room == 20 && ds_map_exists(global.ue_run, "spider.buyer") &&
    !ds_map_exists(global.ue_run, "spider.dispatch"))
{
    myinteract = 3;
    global.msc = 9018;
    global.typer = 5;
    global.facechoice = 0;
    global.faceemotion = 0;
    scr_ue_prompt("Something stirs in the web.", "Browse", "Wait");
    instance_create(0, 0, obj_golddisplay);
    mydialoguer = instance_create(0, 0, obj_dialoguer);
    exit;
}
