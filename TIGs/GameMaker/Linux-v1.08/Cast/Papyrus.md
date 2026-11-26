# Papyrus battle → Snowdin front door

**Delivered:** a [six-path interaction lab](../../../../undertale_reaction_lab.py), a [data-driven decision catalogue](../../../../content/social_cases.json), and a [native doorstep diagnostic](../../../../patch/papyrus_doorstep_probe.csx). **Next native slice:** make a prior battle decision affect entry at the door. [Creative dossier](../../../../DCD/Cast/Recurring/Papyrus/Interaction-Design.md)

| Exact code entry on the reference build | Native evidence | Integration point |
|---|---|---|
| `gml_Object_obj_papyrusboss_Step_0` | The accepted INSULT branch checks `whatiheard == 1`, `insult <= 2` and `truefight == 0`. It increments `insult` and creates a response writer | Observe the accepted branch once. The busy/rejected path is a negative control |
| `gml_Object_obj_papyrusboss_Alarm_6` | The ensuing exchange also reads battle conversation state | Use for tracing delivery if needed. Give one chosen event ownership of the increment |
| `gml_Object_obj_papyrusboss_Other_12` | Battle resolution writes survival/death flag 67 and plot progression | Commit survival independently of invitation disposition |
| `gml_Object_obj_papyrus_houseoutside_Create_0` | Flag 67 can remove the actor. Flag 88 controls eligible staging | Preserve native presence and stage checks |
| `gml_Object_obj_papyrus_houseoutside_Alarm_0` | Flag 66 selects flirt flavor. Sets up dialogue, increments repeat count, then sets `con = 1` | Branch at scene admission. Retain the native path for normal visits |
| `gml_Object_obj_papyrus_houseoutside_Step_1` | After the writer closes at `con == 1`, advances to 2, disables solidity and starts positioning actors. Later `con == 15` advances flag 88 to 2 | Keep refusal out of this movement sequence |
| `gml_Object_obj_papyrus_houseoutside_Step_0` | When the tracked dialoguer is gone at `myinteract == 3` and `con == 0`, the actor releases interaction | Reuse the ordinary no-walk cleanup if verified on screen |

## Implement in three reviewable changes

1. **Resolve the warning.** Instrument accepted, busy and repeated cases separately. Give the first perceived jab an interpretation. Author one clearly communicated clarification, then expose a legible way to drop it or persist. Only mark `persisted_after_warning` when the clarification was delivered and that later choice was accepted. Suspend on death/defeat and test resuming the correct encounter instance. Trace the writer that actually delivered the warning.
2. **Own the invitation.** At an eligible door interaction read the run-scoped memory. On refusal, initialize the actor’s normal textbox presentation, show one refusal/repeat, record the committed decision, then leave the coordinator in a verified non-walking state. Use the real tracked dialoguer for cleanup and initialize message termination so stale vanilla dialogue does not follow. Avoid setting `con = 1` on this branch. Do not advance flags 66, 67 or 88 to fake a visit.
3. **Audit other entrances.** Dump readers/writers of flag 88, the room’s transition object and other ways to reach the social scene. Map ordinary house access, the hosted visit, later phone availability, and the Waterfall introduction separately. Reject a build where an alternate door silently starts the refused date. Keep a recoverable navigation route through Snowdin. Pair the new memory with the native save before calling the refusal persistent.

Run friendly, flirted, unheard insult, back-off, refusal, repeat refusal and death controls. On refusal compare player position, input, solidity, phase, active writer, and flag 88 before/after. Exit and return. If movement starts as the line ends, inspect `con`. If nobody moves afterward, inspect the writer handle and `myinteract` cleanup. A text change alone cannot implement this consequence.
