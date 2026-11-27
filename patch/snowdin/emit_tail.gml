var offset = argument1;
for (var p = 0; p < total; p++)
{
    var content = parts[p];
    if (p == 0 && argument0 == 74) content = "\E6" + content;
    if (p == 0 && (argument0 == 75 || argument0 == 100)) content = "\E3" + content;
    if (p == 0 && (argument0 == 76 || argument0 == 77)) content = "\E0" + content;
    if (p == 0 && ((argument0 >= 74 && argument0 <= 77) || argument0 == 100))
        content = "\F4\TP" + content;
    if (p == 0 && (argument0 == 68 || argument0 == 69))
        content = "\F3\Ts" + content;
    if (p == 0 && argument0 == 97) content = "\Ts" + content;
    if (p + 1 == total) content += argument2;
    else content += "/";
    if (argument4)
    {
        if (p + 1 == total) content = scr_ue_tag(content, 20000 + argument0, room);
        global.msg[offset] = content;
    }
    else
    {
        mystring[offset] = content;
        ue_actor[offset] = argument3;
        ue_delivery[offset] = "";
        if (p + 1 == total) ue_delivery[offset] = scr_ue_source(20000 + argument0);
    }
    offset++;
}
if (argument4) global.msg[offset] = "%%%";
return offset;
