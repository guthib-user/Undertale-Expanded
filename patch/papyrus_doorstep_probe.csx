// Apply to a copy of the supported archive with UndertaleModCli load -s.
// Runs once when an instance of the exterior Papyrus object is created.
var doorstep = Data.Code.ByName("gml_Object_obj_papyrus_houseoutside_Create_0");
if (doorstep == null)
    throw new InvalidOperationException("Expected Papyrus doorstep Create event is missing.");

var imports = new UndertaleModLib.Compiler.CodeImportGroup(Data);
imports.QueueAppend(doorstep, @"show_debug_message(""UT_REACTIVE: Papyrus doorstep created"");");
imports.Import();
