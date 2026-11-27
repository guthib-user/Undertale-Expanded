// The original outburst has no closing glyph. Its controller owns the transition.
if (scr_ue_active() && instance_exists(blconwriter))
{
    if (variable_instance_exists(blconwriter, "ue_extra_outburst"))
    {
        if (blconwriter.stringpos < string_length(blconwriter.originalstring))
        {
            alarm[6] = 1;
            exit;
        }
        with (blconwriter) instance_destroy();
        global.msc = 0;
        global.typer = 6;
        scr_ue_dialog(90, 0);
        blconwriter = instance_create(blcon.x + 40, blcon.y + 10, OBJ_WRITER);
        ue_wait_for_reply = 1;
        alarm[6] = 1;
        exit;
    }
    if (variable_instance_exists(id, "ue_wait_for_reply") && ue_wait_for_reply == 1)
    {
        alarm[6] = 1;
        exit;
    }
}
