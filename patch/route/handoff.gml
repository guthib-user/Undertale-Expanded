// Extend the last native page in the current writer, retaining the original lead-in and portrait.
var slot = argument0;
var native_end = global.msg[slot];
var stop = string_pos("/",native_end);
if (stop == 0) exit;
global.msc = argument1;
var first = global.msg[0];
var second = global.msg[1];
var typer = global.typer;
var face = global.facechoice;
scr_ue_prompt(argument2,argument3,argument4);
global.msg[slot+1] = "\F0\T0" + global.msg[0];
global.msg[0] = first;
global.msg[1] = second;
global.typer = typer;
global.facechoice = face;
global.msg[slot] = string_copy(native_end,1,stop);
global.msg[slot+2] = "%%%";
