if (global.language != "en" || global.flag[7] != 0 || room != room_battle ||
    global.ue_last_room < 4 || global.ue_last_room > 81) return false;
var group = global.battlegroup;
return (group >= 4 && group <= 18) || (group >= 23 && group <= 26) ||
    (group >= 30 && group <= 36) || (group >= 120 && group <= 134);
