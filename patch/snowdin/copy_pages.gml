scr_ue_offer();
// Called in the writer that owns mystring, after the native scene chose its pages.
var out = 0;
ue_timed_slot = -1;
ue_solo_pending = 0;
for (var slot = 0; global.msg[slot] != "%%%"; slot++)
{
    var raw = global.msg[slot];
    var mark = string_pos(chr(30), raw);
    ue_delivery[out] = "";
    ue_actor[out] = noone;
    if (mark == 0)
    {
        mystring[out] = raw;
        out++;
        continue;
    }
    var clean = string_copy(raw, 1, mark - 1);
    var tag = string_delete(raw, 1, mark);
    var split = string_pos(chr(31), tag);
    var source_event = real(string_copy(tag, 1, split - 1));
    var subject = real(string_delete(tag, 1, split));
    global.msg[slot] = clean;
    mystring[out] = clean;
    ue_actor[out] = subject;
    ue_delivery[out] = scr_ue_source(source_event);
    if (ue_delivery[out] == "fight.migosp" || ue_delivery[out] == "fight.loox")
        ue_timed_slot = out;
    var selected = scr_ue_select(source_event, subject);
    out++;
    if (selected == 0) continue;
    var term = string_pos("/", clean);
    if (term == 0)
    {
        if (selected == 28 || selected == 30 || selected == 109 || selected == 110)
        {
            ue_solo_pending = selected;
            ue_solo_slot = out - 1;
            ue_solo_who = subject;
        }
        if (selected == 90 && room == room_floweybattle) ue_extra_outburst = 1;
        continue;
    }
    var suffix = string_copy(clean, term, string_length(clean));
    if (suffix != "/" && suffix != "/%%" && suffix != "/%" && suffix != "/^") continue;
    mystring[out - 1] = string_copy(clean, 1, term);
    out = scr_ue_lines(selected, out, suffix, subject);
}
ue_delivery[out] = "";
mystring[out] = "%%%";
ue_delivery_count = out;
