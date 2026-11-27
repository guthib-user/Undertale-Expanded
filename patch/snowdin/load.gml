// The prior UE1 reader may leave the cursor on or immediately after its end marker.
var file_id = argument0;
var header = "";
repeat (5)
{
    if (ossafe_file_text_eof(file_id)) exit;
    header = ossafe_file_text_read_string(file_id);
    ossafe_file_text_readln(file_id);
    if (header == "UE-SNOW1") break;
}
if (header != "UE-SNOW1") exit;
var staged = ds_map_create();
var valid = false;
repeat (256)
{
    if (ossafe_file_text_eof(file_id)) break;
    var key = ossafe_file_text_read_string(file_id);
    ossafe_file_text_readln(file_id);
    if (key == "END-SNOW1")
    {
        valid = true;
        break;
    }
    if (!scr_ue_known(key) || ds_map_exists(staged, key)) break;
    ds_map_set(staged, key, 1);
}
if (valid)
{
    ds_map_destroy(global.ue_run);
    global.ue_run = staged;
}
else ds_map_destroy(staged);
