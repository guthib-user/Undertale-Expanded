if (variable_global_exists("ue_run"))
{
    if (ds_exists(global.ue_run, ds_type_map)) ds_map_destroy(global.ue_run);
}
global.ue_run = ds_map_create();
global.ue_last_room = -1;
global.ue_arrived_from = -1;
global.ue_offer_topic = 0;
