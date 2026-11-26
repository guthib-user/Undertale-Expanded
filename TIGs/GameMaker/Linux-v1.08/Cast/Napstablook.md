# Compile and inspect Napstablook’s floor farewell

**Working vertical slice.** [Patch](../../../../patch/napstablook_floor.csx) · [Round-trip verifier](../../../../tests/verify_floor_patch.py) · [Dossier](../../../../DCD/Cast/Recurring/Napstablook/Interaction-Design.md)

| Native entry or state | What happens | Why it matters |
|---|---|---|
| `gml_Object_obj_napstablookdate_Create_0` | Home controller creates the actor when flag 7 is zero and `scr_murderlv() < 10`; initializes `wavein` | Respect actual actor availability |
| `gml_Object_obj_napstablookdate_Step_0`, `con == 36` through 39 | Sets up the shared floor scene, marker, writer completion and alarms | Answering the invitation alone cannot prove shared listening |
| Same Step, `con == 40` | When Frisk moves, common branch sets flag 458. `wavein == 0` and `wavein > 0` take different audiovisual cleanup paths | Capture whether the ambient sequence started **at the moment of getting up** |
| Same Step, `con == 42` | Selects the farewell via `obj_napstablookdate_356` and opens the regular writer | Default to native localized farewell, then select new English text only when evidence qualifies |
| Same Step, `con == 44`, writer gone | Releases interaction and advances flag 93 to 3 | Let ordinary completion own the exit |
| `gml_Object_obj_napstablookdate_Other_11` and `gml_Object_obj_napstablookdate_music_Other_13` | Own existing transition/fade behavior | Compare the first as an unchanged control. Inspect the second for audible regressions |
| `gml_Object_obj_napstablook_Other_0` | Ruins encounter has a special resolution with flags 13/14 and monster removal | Keep fake defeat distinct from killing a regular monster |

## Reproduce the patch

Run the commands in [build and trace](../Build-and-Trace.md). The native time controller (`gml_Object_obj_time_Create_0`) normalizes non-Japanese locales to English; the existing localized lookup still runs on both paths. The patch inserts a scene-instance boolean immediately before the unique common flag-458 assignment. This samples the state before the effect can be unwound. It extends the existing farewell selection after the original lookup and retains its fallback. Because the state is instance-local, another visit cannot borrow it. This slice adds no persistent affinity or new audio.

Run `python3 undertale_reaction_lab.py --social`. The lab includes early exit, shared transition and another visitor as controls. The native verifier compiles and reopens the modified archive and compares the unaffected control event. For on-screen verification start from the same private save immediately before the eligible home visit on each pass.

| Run | Exact variation | Observe after getting up |
|---|---|---|
| EN early | Move before the ambient transition | Ordinary farewell, visible Frisk, responsive controls |
| EN stayed | Keep still until the transition is perceptible, then move | New acknowledgement once. Native fade ends and input returns |
| EN boundary | Move as the transition begins. Repeat on either side | Branch follows sampled `wavein`, receives one farewell and ends |
| JA stayed | Use Japanese and wait through the same cue | Existing Japanese farewell with normal writer behavior |
| Declined or unavailable | Decline the ordinary option or use an ineligible route | No forced floor scene, new writer or stray music |

If shared and early both produce the original, inspect `wavein` at departure and `global.language` at farewell before changing thresholds. If the line appears but leaves a stuck writer, compare text terminators with the working scene and observe `con == 44`. If the room music persists, inspect the existing fade controller and alarms. A second custom audio player would obscure the fault.
