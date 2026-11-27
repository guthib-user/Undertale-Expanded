// The native choice heart uses fixed screen columns. Use the ordinary menu font.
global.typer = 5;
global.facechoice = 0;
var gap = string_repeat(" ", max(1, 12 - string_length(argument1)));
global.msg[0] = "* " + argument0 + "& &         " + argument1 + gap + argument2 + " \C";
global.msg[1] = "%%%";
