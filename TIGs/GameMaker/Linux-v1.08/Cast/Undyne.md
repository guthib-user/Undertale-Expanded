# Undyne’s knowledge, house admission and letter call

The current model implements the **decision** to ask about a visit or look for Papyrus. A native search encounter and alternate introduction are future integrations. Choose a placement that can safely briefly interrupt duty. Do not repurpose an ending gate as a delivery bus. [Creative dossier](../../../../DCD/Cast/Recurring/Undyne/Interaction-Design.md)

## Read the three independent native decisions

| Code entry | Predicate or commit traced on Linux | Consequence |
|---|---|---|
| `gml_Object_obj_undynedate_outside_Create_0` | Papyrus can spawn at `354 == 2`, `67 == 0`, `88 >= 3` and `389 <= 2` (numbers are `global.flag` indices) | Physical presence for this part of the scene |
| Same Create event | Disables coordinator for `plot < 122`, `354 < 2`, `67 == 1`, `88 < 4`, `350` equal to 1 or 2, `389 >= 2`, or `global.kills > 0` | Full encounter admission. Some combinations spawn Papyrus and still disable the coordinator |
| `gml_Object_obj_undynedate_outside_Step_0` | Owns the staged progression after admission | Inspect active `con` states, interaction lock and participants before inserting new dialogue |
| `gml_Object_obj_undyne_lettercall_Create_0` | `General/Won >= 1`, `389 >= 3`, zero kills, `plot > 198` and `493 < 8` are required | Later call has its own availability |
| `gml_Object_obj_undyne_lettercall_Step_0` | Finishes the call after writer close, resumes music, advances flag 493 to at least 8, releases input | A social inquiry has no reason to commit these effects |

## Implement the private report

At a successful Papyrus refusal, append an observation for Papyrus. At an authored later meeting or connected call, open a directed contact opportunity. For the first case Papyrus elects to disclose only `visit_declined(human)`. Emit delivery at the point the conversation actually communicates it. Leave origin and delivery IDs inspectable. A room containing both actors still needs an authored reason to speak.

On Undyne’s next eligible occasion, pass her own memory to the selector. A report permits a question about the visit, nothing more. If the player made a different battle choice and Papyrus gives the same limited report, Undyne’s question must remain identical. Put a debugger probe at the reader and inspect the supplied memory. An accidental lookup of Papyrus’s private flags fails this test.

## Implement the missing-person branch separately

1. Register an expectation with observer Undyne, expected subject Papyrus, earliest and latest valid milestone, meeting place, and a catch-up rule if Waterfall was unloaded. Author how the original meeting was established.
2. At window closure, emit `missed_meeting(papyrus)` for Undyne only if the expected visit failed. An attempted and unanswered contact is a second event. A failed call to somebody else cannot satisfy it.
3. At an available meeting with Frisk, submit both facts. Search outranks visit gossip. If a native battle or room transition already owns presentation, retain the pending concern until a safe occasion.
4. Commit a bounded destination for the search. Entering the ordinary location during her absence needs a readable fallback, a route onward, and a later place to find her. On a credible newer sighting update the lead. Avoid a permanently missed handoff when Frisk backtracks.

Test `88 == 3` versus `88 == 4`, positive kills, post-house-burning state and an already-finished letter call. On a benign-delay save and a death save, identical observations should produce identical uncertainty. Actual knowledge of death requires another claim. A new friendly relationship never writes `389` or `493` as a shortcut.
