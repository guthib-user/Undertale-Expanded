// Return true only for an admitted mod choice. Preserve native scr_msgup elsewhere.
if (global.msc < 9001 || global.msc > 9027 || (global.msc % 2) == 0) return false;
global.msg[1] = "%%%";
if (!scr_ue_admit_choice())
{
    global.msg[0] = "* (The moment has passed.)/%%";
    return true;
}
switch (global.msc)
{
    case 9001:
        if (global.choice == 0)
        {
            if (global.flag[66] == 1) global.msg[0] = scr_gettext("obj_papyrus_houseoutside_109");
            else global.msg[0] = scr_gettext("obj_papyrus_houseoutside_110");
            global.msg[0] = "\F4\TP\E0" + global.msg[0];
            global.msg[1] = scr_gettext("obj_papyrus_houseoutside_111");
            global.msg[2] = scr_gettext("obj_papyrus_houseoutside_112");
            global.msg[3] = scr_gettext("obj_papyrus_houseoutside_113");
            global.msg[4] = "%%%";
            with (obj_papyrus_houseoutside) { talkedto++; con = 1; }
        }
        else
        {
            global.msg[0] = "I meant it. Your puzzles&were a waste of time./";
            var next_page = scr_ue_dialog(100, 1, "/");
            scr_ue_dialog(74, next_page);
        }
        return true;
    case 9003:
        if (global.choice == 1)
        {
            global.msg[0] = "You asked me to stop.&I kept going. I'm sorry./";
            scr_ue_dialog(77, 1);
        }
        else scr_ue_dialog(75, 0);
        return true;
    case 9005:
        if (global.choice == 1)
        {
            global.msg[0] = "* What does a pie do in&  the snow? It makes a crust./";
            scr_ue_dialog(68, 1);
        }
        else global.msg[0] = "* (You let it go.)/%%";
        return true;
    case 9007:
        if (global.choice == 1) scr_ue_dialog(69, 0);
        else global.msg[0] = "* (Maybe another time.)/%%";
        return true;
    case 9009:
        if (global.choice == 1) scr_ue_dialog(97, 0);
        else global.msg[0] = "* (You leave the door be.)/%%";
        return true;
    case 9011:
    case 9013:
    case 9015:
        if (global.choice == 0)
        {
            global.msc = 230;
            script_execute(SCR_TEXT, global.msc);
        }
        else if (global.msc == 9011)
        {
            global.msg[0] = "* (You pick up the wrapper&  and hand it back.)/";
            scr_ue_dialog(83, 1);
        }
        else if (global.msc == 9013)
        {
            global.msg[0] = "* (You put both hands on&  the counter.^6 He sets his&  scoop down.)/";
            scr_ue_dialog(84, 1);
        }
        else if (ds_map_exists(global.ue_run, "vendor.claimed"))
        {
            global.msg[0] = "* (You already took it.)/%%";
        }
        else
        {
            var empty_slot = -1;
            for (var slot = 0; slot < 8; slot++)
            {
                if (global.item[slot] == 0) { empty_slot = slot; break; }
            }
            if (empty_slot < 0) scr_ue_dialog(85, 0);
            else
            {
                scr_itemget(17);
                if (noroom == 0 && global.item[empty_slot] == 17)
                {
                    ds_map_set(global.ue_run, "vendor.claimed", 1);
                    scr_ue_dialog(86, 0);
                }
                else scr_ue_dialog(85, 0);
            }
        }
        return true;
    case 9017:
        if (global.choice == 0) { global.msc = 226; script_execute(SCR_TEXT, global.msc); }
        else scr_ue_dialog(87, 0);
        return true;
    case 9019:
        if (global.choice == 0) { global.msc = 514; script_execute(SCR_TEXT, global.msc); }
        else scr_ue_dialog(88, 0);
        return true;
    case 9021:
        if (global.choice == 1) scr_ue_dialog(96, 0);
        else global.msg[0] = scr_gettext("obj_townnpc_monsterkid1_82");
        return true;
    case 9023:
        if (global.choice == 1) return scr_ue_kid_offer();
        global.msg[0] = scr_gettext("obj_townnpc_slimedaughter_80");
        return true;
    case 9025:
        global.msg[0] = "* (You look up.)/%%";
        if (global.choice == 1 && instance_exists(obj_sans_room) && instance_exists(obj_mainchara))
        {
            with (obj_sans_room)
            {
                ue_gaze = -2;
                ue_gaze_x = obj_mainchara.x;
                ue_gaze_y = obj_mainchara.y;
            }
        }
        else global.msg[0] = "* (You look away.)/%%";
        return true;
    case 9027:
        if (global.choice == 0) scr_ue_joke_prompt();
        else
        {
            global.msc = 9024;
            scr_ue_prompt("Hold his gaze?", "Leave", "Look");
        }
        return true;
}
return false;
