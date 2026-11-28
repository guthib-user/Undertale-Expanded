if (halt == 2 && variable_instance_exists(id,"ue_flowey_controller") && stringno == ue_flowey_last)
{
    var controller = ue_flowey_controller;
    if (instance_exists(controller))
    {
        controller.ue_reply_read = 1;
        controller.alarm[6] = 1;
    }
}
