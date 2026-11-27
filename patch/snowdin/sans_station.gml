if (scr_ue_active() && room == room_tundra6 && talkedto > 0)
{
    var joke = ds_map_exists(global.ue_run, "frisk.joke") && !ds_map_exists(global.ue_run, "sans.answer");
    var gaze = global.flag[202] > 0 || global.flag[203] > 0;
    if (joke && gaze)
    {
        global.msc = 9026;
        scr_ue_prompt("Bring something up?", "Jokes", "Other");
    }
    else if (joke) scr_ue_joke_prompt();
    else if (gaze)
    {
        global.msc = 9024;
        scr_ue_prompt("Hold his gaze?", "Leave", "Look");
    }
}
