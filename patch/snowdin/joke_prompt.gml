global.msc = 9004;
if (ds_map_exists(global.ue_run, "sans.joke"))
{
    global.msc = 9006;
    scr_ue_prompt("Ask for a joke to take back?", "Leave", "Ask");
}
else scr_ue_prompt("Tell him the pie joke?", "Leave", "Tell it");
