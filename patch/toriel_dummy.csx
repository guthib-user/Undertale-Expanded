// Linux Steam 1.08. Build through tests/verify_toriel_patch.py.
EnsureDataLoaded();
var imports = new UndertaleModLib.Compiler.CodeImportGroup(Data);
void Replace(string entry, string anchor, string replacement)
{
    var code = Data.Code.ByName(entry);
    if (code == null) throw new InvalidOperationException("Missing " + entry);
    imports.QueueFindReplace(code, anchor, replacement, true);
}

string init = "global.awfultest = 0;";
Replace("gml_Script_SCR_GAMESTART", init, init + "\nglobal.ue_tor_dummy = 0;");

// Mark only the writer created by the resolved TALK arm. Other dummy outcomes
// reuse the same writer class. Creating one does not acknowledge its last page.
string talk = @"global.flag[14] = 2;
                OBJ_WRITER.halt = 3;
                iii = instance_create(global.idealborder[0], global.idealborder[2], OBJ_WRITER);";
Replace("gml_Object_obj_dummymonster_Step_0", talk, talk + @"
                iii.ue_tor_dummy_page = 2;");

string close = "else if (halt == 2)\n{";
Replace("gml_Object_obj_base_writer_Other_10", close, close + @"
    if (variable_instance_exists(id, ""ue_tor_dummy_page""))
    {
        if (stringno == ue_tor_dummy_page)
            global.ue_tor_dummy = 1;
    }");

string greeting = "global.msg[6] = scr_gettext(\"obj_torieltrigger5_194\");";
Replace("gml_Object_obj_torieltrigger5_Step_0", greeting, greeting + @"
        if (global.language == ""en"" && global.ue_tor_dummy == 1)
        {
            if (global.hp < 4)
            {
                // Insert after the visible urgent greeting. Keep its continuation.
                for (var ue_i = 6; ue_i >= 2; ue_i--)
                    global.msg[ue_i + 1] = global.msg[ue_i];
                global.msg[2] = ""* Here. Squeeze my hand.&* I can do the talking&  this time./"";
                global.msg[8] = ""%%%"";
            }
            else
            {
                // Transfer the close to the new final page of the same writer.
                global.msg[6] = string_delete(global.msg[6], string_length(global.msg[6]) - 1, 2);
                global.msg[7] = ""* You introduced yourself&  so nicely to the dummy./"";
                global.msg[8] = ""* Would you care to meet&  someone who can offer&  you a chair?/%%"";
                global.msg[9] = ""%%%"";
            }
        }");

string finish = "ossafe_file_text_close(myfileid);";
Replace("gml_Script_scr_saveprocess", finish, @"
ossafe_file_text_writeln(myfileid);
ossafe_file_text_write_string(myfileid, ""UE1"");
ossafe_file_text_writeln(myfileid);
if (global.ue_tor_dummy == 1)
{
    ossafe_file_text_write_string(myfileid, ""1"");
    ossafe_file_text_writeln(myfileid);
    ossafe_file_text_write_string(myfileid, ""tor.dummy=1"");
}
else
    ossafe_file_text_write_string(myfileid, ""0"");
ossafe_file_text_writeln(myfileid);
ossafe_file_text_write_string(myfileid, ""END-UE1"");
ossafe_file_text_writeln(myfileid);
" + finish);

Replace("gml_Script_scr_load", finish, @"
if (!ossafe_file_text_eof(myfileid))
{
    var ue_header = ossafe_file_text_read_string(myfileid);
    ossafe_file_text_readln(myfileid);
    if (ue_header == ""UE1"" && !ossafe_file_text_eof(myfileid))
    {
        var ue_count = ossafe_file_text_read_string(myfileid);
        ossafe_file_text_readln(myfileid);
        if (ue_count == ""1"" && !ossafe_file_text_eof(myfileid))
        {
            var ue_fact = ossafe_file_text_read_string(myfileid);
            ossafe_file_text_readln(myfileid);
            if (ue_fact == ""tor.dummy=1"" && !ossafe_file_text_eof(myfileid))
            {
                if (ossafe_file_text_read_string(myfileid) == ""END-UE1"")
                    global.ue_tor_dummy = 1;
            }
        }
    }
}
" + finish);
imports.Import();
