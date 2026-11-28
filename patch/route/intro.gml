if (!scr_ue_field()) exit;
if (global.battlegroup == 25 && global.flag[52] == 1)
    global.msg[0] = "* Two noses turn up the road.&* Dogamy calls for Doggo.&  He waits for an answer.";
else if (global.battlegroup == 26 && global.flag[53] == 1)
    global.msg[0] = "* Greater Dog bounds up, then&  looks behind you. Its tail&  slows to a stop.";
else if (ds_map_exists(global.ue_run,"dust." + string(global.ue_last_room) + ".3"))
    global.msg[0] = "* Your shoe comes down in an&  older footprint. Dust puffs&  up around both of you.";
else if (ds_map_exists(global.ue_run,"dust." + string(global.ue_last_room) + ".1"))
    global.msg[0] = "* Your opponent looks down.&* A patch of dust stirs&  between you.";
