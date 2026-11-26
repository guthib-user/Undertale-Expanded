# Move the replay contract into legacy GameMaker

This packet bridges the working Python data model and individual native hooks. The current floor slice uses a scene-local variable. A general catalogue reader, memory store and scheduler have not been installed in the game. Define their interfaces with the same inputs and outputs already exercised by the lab.

## Storage and ownership for the first port

| Proposed entry point | Inputs | Result and owner |
|---|---|---|
| `ue_observe` | Event ID, observer, fact, subject, scope | Adds one owned memory; returns existing record for an identical resolve |
| `ue_contact` / `ue_tell` | Scene token, speaker, listener, claim, original evidence ID | Opens one directed window; delivery revalidates contact and proof |
| `ue_choose` | Actor, occasion, interaction subject | Returns rule ID from the actor-scoped view. No writer or mutation |
| `ue_apply` | Action ID, receipt ID, scene owner, effect-specific preconditions | Returns committed, already applied, unavailable or pending player input |
| `ue_present` | Rule/cue ID, actor instance and scene token | Starts or reuses the native writer. Releases only resources the scene acquired |
| `ue_end_scene` | Scene token | Expires local cues and contacts; closes pending uncommitted presentations |

These names are planned mod scripts. Treat actual native code entries from the cast guides separately. On this GameMaker target, use storage constructs demonstrated by the archive such as arrays, ds_maps and explicit scripts. Avoid assuming modern GameMaker structs, constructors or sequence APIs. Create one run-owned root during the verified start/load path. Free child maps on replacement. Store stable actor IDs and receipt IDs in the durable root; room instance handles belong to transient adapters.

## First port with a falsifiable parity test

1. Export the small catalogue at build time. Assign deterministic indices to stable string IDs in sorted order. Generate lookup tables or simple switch clauses supported by the verified compiler. Preserve a debug index mapping numbers back to names. Freeze published save IDs or migrate by stable string ID.
2. Port only Papyrus’s door occasion. Input A contains no relevant evidence. B contains `persisted_after_warning(human)`. C contains the same fact about a different visitor. The native decider must return the same three winning IDs as the Python evaluator. Print results using the debug channel on a private build.
3. Bind the native return to a scene **after** parity passes. Read the original eligibility checks first. Do not invoke a world-changing action for an actor whose Create event removed them. Add an ownership token to prevent the next Step from creating a second writer or replaying the same receipt.
4. Add Undyne’s mixed-subject absence rule next. Until that test passes, the port may be matching facts globally. Then port negative controls for sight/sound and replaying the same evidence through a different messenger. Compare canonical IDs and claims, not wording or object addresses.
5. Build on a fresh verified archive. Reopen each modified handler, dump one unrelated control and run the transition manually. Record both Python fixture output and actual game trace. Profile selection only after the behavior matches.

## Failure isolation

If Python and native select different rules, log the candidate list before comparing final actions. A mismatch at admission implies occasion, actor or native availability. A mismatch at preconditions implies actor scope, subject binding, lifetime or provenance. Equal winners with different player experiences imply commit, staging or cleanup. A correct first visit followed by a broken repeat usually means a receipt, room handle, or generation is being reused at the wrong lifetime.
