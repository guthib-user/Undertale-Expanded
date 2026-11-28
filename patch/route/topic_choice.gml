// A choice runs in its owning writer. Returning to Talk restores the exact native pages.
var code = global.msc;
if (code == 9221 && variable_instance_exists(id,"ue_topic") && ue_topic == 10 && room == 11)
{
    if (global.choice == 0) scr_ue_speak(42,0,"/%%");
    else scr_ue_speak(43,0,"/%%");
    return true;
}
if (code == 9223 && variable_instance_exists(id,"ue_topic") && ue_topic == 11 && room == 106)
{
    if (global.choice == 0) scr_ue_speak(46,0,"/%%");
    else scr_ue_speak(47,0,"/%%");
    return true;
}
if (code < 9201 || code > 9215 || (code % 2) == 0) return false;
global.msg[1] = "%%%";
if (code == 9211 || code == 9213 || code == 9215)
{
    if (!scr_ue_contact()) { global.msg[0] = "* (The call ends.)/%%"; return true; }
    if (code == 9215)
    {
        if (global.choice == 0) scr_ue_speak(29,0,"/%%");
        else scr_ue_speak(2,0,"/%%");
        return true;
    }
    if (code == 9211 && global.choice == 1) { scr_ue_speak(5,0,"/%%"); return true; }
    if (code == 9211)
    {
        global.msc = 9212;
        scr_ue_prompt("Bring up the sentry posts?", "Tell him", "Stay quiet");
        var question = global.msg[0];
        var page = scr_ue_speak(1,0,"/");
        global.msg[page] = "\F0\T0" + question;
        global.msg[page+1] = "%%%";
    }
    else if (global.choice == 0)
    {
        global.msc = 9214;
        scr_ue_prompt("Ask him to alert the guard?", "Send word", "Keep private");
        var report_prompt = global.msg[0];
        global.msg[0] = "\F0\T0* (You describe the posts&  you passed in Snowdin.)/";
        var at = scr_ue_speak(3,1,"/");
        global.msg[at] = "\F0\T0" + report_prompt;
        global.msg[at+1] = "%%%";
    }
    else scr_ue_speak(4,0,"/%%");
    return true;
}
if (!variable_instance_exists(id,"ue_topic") || room != ue_topic_room)
{
    global.msg[0] = "* (The conversation ends.)/%%";
    return true;
}
if (code == 9201 && global.choice == 0)
{
    var i = 0;
    while (ue_original[i] != "%%%") { global.msg[i] = ue_original[i]; i++; }
    global.msg[i] = "%%%";
    global.msc = ue_native_msc;
    global.facechoice = ue_native_face;
    global.faceemotion = ue_native_emotion;
    global.facechange = 1;
    global.typer = ue_native_typer;
    SCR_TEXTTYPE(global.typer);
    return true;
}
if (code == 9201)
{
    global.msc = 9202;
    switch (ue_topic)
    {
        case 1:
            if (scr_ue_contact()) scr_ue_prompt("Ask Papyrus about...", "The fight", "Patrol");
            else scr_ue_prompt("Ask Papyrus about...", "Puzzles", "Calling");
            break;
        case 8: scr_ue_prompt("Ask Sans about...", "Papyrus", "Tough going"); break;
        case 9: scr_ue_prompt("Say into the flower...", "Wait here", "Go ahead"); break;
        case 6: scr_ue_prompt("Ask Kid about...", "Undyne", "Your fear"); break;
        case 7: scr_ue_prompt("At the front desk...", "Ask", "Leave note"); break;
        default:
            if (global.flag[52] == 1 || global.flag[53] == 1 || global.flag[54] == 1)
                scr_ue_prompt("Bring up the sentries?", "The seats", "The posts");
            else scr_ue_prompt("Ask about the patrol?", "The seats", "The road");
    }
    return true;
}
if (code != 9203) return false;
var line = 0;
if (ue_topic == 1)
{
    if (global.choice == 0)
    {
        line = 9;
        if (scr_ue_contact()) line = 6;
    }
    else if (ds_map_exists(global.ue_run,"pap.told_posts")) line = 7;
    else if (scr_ue_contact())
    {
        global.msc = 9212;
        scr_ue_prompt("Mention the sentry posts?", "Tell him", "Stay quiet");
        return true;
    }
    else line = 28;
}
else if (ue_topic == 8)
{
    if (global.choice == 0) line = 33;
    else if (global.hp * 3 <= global.maxhp) line = 34;
    else if (ds_map_exists(global.ue_run,"sans.asked_help")) line = 35;
    else line = 36;
}
else if (ue_topic == 9)
{
    if (global.choice == 0) line = 38;
    else line = 39;
}
else if (ue_topic == 6)
{
    if (global.choice == 1) line = 18;
    else if (ds_map_exists(global.ue_run,"kid.heard_worry")) line = 19;
    else line = 20;
}
else if (ue_topic == 7)
{
    if (ds_map_exists(global.ue_run,"library.note")) line = 23;
    else if (global.choice == 0) line = 21;
    else line = 22;
}
else
{
    line = 14;
    if (global.choice == 1)
    {
        if (ds_map_exists(global.ue_run,"posts.told." + string(ue_topic))) line = 16;
        else if (global.flag[52] == 1 || global.flag[53] == 1 || global.flag[54] == 1) line = 15;
        else line = 25;
    }
    else if (ue_topic == 2 && global.flag[53] == 1 && global.flag[54] == 1) line = 11;
    else if (ue_topic == 3)
    {
        line = 12;
        if (ds_map_exists(global.ue_run,"dog.saw_wife_die")) line = 26;
    }
    else if (ue_topic == 4)
    {
        line = 13;
        if (ds_map_exists(global.ue_run,"dog.saw_husband_die")) line = 27;
    }
    else if (ue_topic == 5) line = 10;
}
scr_ue_speak(line,0,"/%%");
return true;
