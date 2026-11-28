// Record the actor that resolved native death or MERCY. An earlier witnessed death alone cannot establish survival.
if (!scr_ue_field() || global.battlegroup != 25 || global.monsterinstance[myself] != id) exit;
var person = "";
if (object_index == obj_mandog) person = "husband";
if (object_index == obj_womandog) person = "wife";
if (person == "") exit;
if (killed == 1 && global.monsterhp[myself] <= 0 && global.hurtanim[myself] == 2)
    ds_map_set(global.ue_run,"pair.dead." + person,1);
else if (killed == 0 && global.mercyuse == 0 && global.monsterhp[myself] > 0)
    ds_map_set(global.ue_run,"pair.spared." + person,1);
