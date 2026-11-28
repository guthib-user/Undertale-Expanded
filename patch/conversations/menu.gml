var person = argument0;
var mode = argument1;
global.faceemotion = 0;
if (mode == 1)
{
    global.msc = 9302;
    scr_ue_prompt("What do you ask?",scr_ue_chat_line(person,3),scr_ue_chat_line(person,6));
    return;
}
global.msc = 9300;
scr_ue_prompt("What do you do?",scr_ue_chat_line(person,0),"Ask");
if (mode == 2) return;
var question = global.msg[0];
var slot = 1;
if (ds_map_exists(global.ue_run,"chat.met." + person)) slot = 2;
var next_page = scr_ue_chat_pages(scr_ue_chat_line(person,slot),0);
global.msg[next_page] = "\F0\T0" + question;
global.msg[next_page+1] = "%%%";
