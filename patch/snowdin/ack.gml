if (!variable_instance_exists(id, "ue_delivery")) exit;
if (stringno < 0 || stringno >= ue_delivery_count) exit;
var keys = ue_delivery[stringno];
ue_delivery[stringno] = "";
while (keys != "")
{
    var split = string_pos("|", keys);
    var key = keys;
    if (split > 0) key = string_copy(keys, 1, split - 1);
    if (string_pos("fight.", key) == 1 || key == "flowey.firstmiss")
    {
        var subject = ue_actor[stringno];
        if (instance_exists(subject))
            variable_instance_set(subject, string_replace_all(key, ".", "_"), 1);
    }
    else
    {
        if (key == "echo.wait") ds_map_delete(global.ue_run, "echo.ahead");
        if (key == "echo.ahead") ds_map_delete(global.ue_run, "echo.wait");
        ds_map_set(global.ue_run, key, 1);
    }
    if (split == 0) break;
    keys = string_delete(keys, 1, split);
}
