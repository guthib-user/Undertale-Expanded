if (!scr_ue_field() || global.battlegroup != 25 || scr_monstersum() != 1) exit;
if (object_index == obj_mandog && !ds_map_exists(global.ue_run,"dog.saw_wife_die")) exit;
if (object_index == obj_womandog && !ds_map_exists(global.ue_run,"dog.saw_husband_die")) exit;
if (variable_instance_exists(id,"ue_spare_turn") && ue_spare_hp == global.monsterhp[myself]) exit;
ue_spare_turn = global.turn;
ue_spare_hp = global.monsterhp[myself];
