// Native state 4 is after the reveal and before spears and movement are released.
if (scr_ue_contact() && ds_map_exists(global.ue_run,"pap.sent_report") &&
    !ds_map_exists(global.ue_run,"undyne.heard_report"))
{
    if (!variable_instance_exists(id,"ue_radio_box"))
    {
        global.msc = 0;
        global.facechoice = 0;
        global.faceemotion = 0;
        global.typer = 5;
        var next = scr_ue_speak(30,0,"/");
        scr_ue_speak(31,next,"/%%");
        snd_play(snd_phone);
        ue_radio_box = instance_create(0,0,obj_dialoguer);
        exit;
    }
}
if (variable_instance_exists(id,"ue_radio_box") && instance_exists(ue_radio_box)) exit;
