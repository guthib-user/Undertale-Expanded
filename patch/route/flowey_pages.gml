ue_delivery_count = scr_ue_lines(90,0,"/%%",ue_flowey_controller);
ue_flowey_last = ue_delivery_count - 1;
mystring[ue_delivery_count] = "%%%";
stringno = 0;
stringpos = 0;
halt = 0;
originalstring = scr_replace_buttons_pc(mystring[0]);
alarm[0] = textspeed;
