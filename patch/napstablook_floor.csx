// Linux Steam v1.08. Extend one home scene using its existing writer and score.
EnsureDataLoaded();
var code = Data.Code.ByName("gml_Object_obj_napstablookdate_Step_0");
if (code == null)
    throw new InvalidOperationException("Missing Napstablook home Step event.");

var group = new UndertaleModLib.Compiler.CodeImportGroup(Data);
group.QueueFindReplace(code, "global.flag[458] = 1;",
    "ue_shared_floor_music = (wavein > 0);\nglobal.flag[458] = 1;", true);
string farewell = "global.msg[0] = scr_gettext(\"obj_napstablookdate_356\");";
group.QueueFindReplace(code, farewell, farewell + @"
if (variable_instance_exists(id, ""ue_shared_floor_music"") && ue_shared_floor_music && global.language == ""en"")
{
    global.msg[0] = ""* i usually hear that part alone.&* glad you stayed for it.../%%"";
}", true);
group.Import();
