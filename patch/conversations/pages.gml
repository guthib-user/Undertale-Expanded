var words = argument0;
var page = argument1;
while (words != "")
{
    var split = string_pos("|",words);
    if (split == 0) { global.msg[page] = words + "/"; return page+1; }
    global.msg[page] = string_copy(words,1,split-1) + "/";
    words = string_delete(words,1,split);
    page++;
}
return page;
