// Switch the existing writer to confirmed pages. Only its last confirmation releases the native alarm.
if (scr_ue_active() && !variable_instance_exists(id,"ue_reply_read") && instance_exists(blconwriter))
{
    if (variable_instance_exists(blconwriter,"ue_extra_outburst"))
    {
        if (blconwriter.stringpos < string_length(blconwriter.originalstring))
        {
            alarm[6] = 1;
            exit;
        }
        with (blconwriter)
        {
            ue_flowey_controller = other.id;
            scr_ue_flowey_pages();
        }
        alarm[5] = -1;
        alarm[6] = -1;
        exit;
    }
}
