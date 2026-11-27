var file_id = argument0;
ossafe_file_text_write_string(file_id, "UE-SNOW1");
ossafe_file_text_writeln(file_id);
var key = ds_map_find_first(global.ue_run);
repeat (ds_map_size(global.ue_run))
{
    ossafe_file_text_write_string(file_id, key);
    ossafe_file_text_writeln(file_id);
    key = ds_map_find_next(global.ue_run, key);
}
ossafe_file_text_write_string(file_id, "END-SNOW1");
ossafe_file_text_writeln(file_id);
