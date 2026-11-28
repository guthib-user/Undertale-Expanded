var code = global.msc;
if (code != 9301 && code != 9303 && code != 9305) return false;
if (!variable_instance_exists(id,"ue_chat_box") || !instance_exists(ue_chat_box) ||
    !instance_exists(ue_chat_box.ue_chat_target) || room != ue_chat_box.ue_chat_room)
{
    global.msg[0] = "%%"; global.msg[1] = "%%%"; return true;
}
var person = ue_chat_person;
if (code == 9301)
{
    ds_map_set(global.ue_run,"chat.met." + person,1);
    if (global.choice == 1) scr_ue_chat_menu(person,1);
    else
    {
        if (person != "onion") ue_chat_box.ue_chat_resume = 1;
        global.msg[0] = "%%";
        global.msg[1] = "%%%";
    }
    return true;
}
if (code == 9305)
{
    if (global.choice == 0) scr_ue_chat_menu(person,2);
    else { global.msg[0] = "%%"; global.msg[1] = "%%%"; }
    return true;
}
global.msc = 9304;
scr_ue_prompt("Anything else?", "More", "Goodbye");
var question = global.msg[0];
var page = 0;
if (global.choice == 0)
{
    page = scr_ue_chat_pages(scr_ue_chat_line(person,4),0);
    if (ds_map_exists(global.ue_run,"chat.asked." + person))
        page = scr_ue_chat_pages(scr_ue_chat_line(person,5),page);
    global.msg[page-1] += chr(30) + scr_ue_chat_line(person,8) + chr(31) + string(id);
}
else page = scr_ue_chat_pages(scr_ue_chat_line(person,7),0);
global.msg[page] = "\F0\T0" + question;
global.msg[page+1] = "%%%";
return true;
