# Saving a social timeline beside a native save

For the Linux opening-through-Snowdin patch, follow the [slot trailer binding](../../Campaign/Opening-through-Snowdin/Execution/Native-Adapter.md). It identifies the save, load and temporary slot entry points. The general companion-file protocol below applies to targets that need separate storage.

**Implementation specification.** The existing native floor sample holds one decision on its live scene instance. The social lab rebuilds state by replaying events. Durable per-save social state belongs in a later slice. This guide defines how to add it without allowing lost writes or importing another run’s memories.

## Inspect the supported build

Dump `gml_Script_scr_save`, `gml_Script_scr_saveprocess` and `gml_Script_scr_load`. In the traced build, `scr_save` invokes the save processor for the current file choice, invokes it again with file choice 9, restores the original choice, writes summary values to `undertale.ini` and calls `ossafe_savedata_save`. A callback inside the inner save processor fires more than once. Map the launch, death/continue, ordinary LOAD, RESET and true-reset entry points by tracing each using a private profile before attaching a writer. Record which file the game actually loads on each.

## Proposed paired-generation protocol

1. Assign a per-install profile namespace, timeline ID, logical slot and incrementing save generation. Serialize only durable state: invitation disposition, active expectations, provenanced claims, committed receipts, schedules, companion identity, pending offers and content schema version. Omit live instance IDs, writer tokens and frame-local locks.
2. Establish a recoverable **binding** between a native save generation and its social snapshot. Prefer a version-tested harmless native extension or a broker that stages both files, hashes final native bytes and records an explicit generation token. Identical native bytes can represent two different social histories. A byte hash alone cannot disambiguate them. Demonstrate this case before selecting a backend. If the native slot cannot be identified unambiguously, keep the feature in development with explicit paired save profiles.
3. In a staging directory write the proposed social snapshot, checksum and binding. Flush, then publish via an atomic same-filesystem rename. Retain the previous complete pair. Journal the pending generation before handing off to native save. After native completion, finalize the pair and advance the current manifest. Recovery inspects both generations and the binding; a timestamp match is insufficient.
4. On LOAD, restore only the matching complete pair. A verified pending pair can be finalized. A mismatched sidecar cannot overwrite current native state. For a vanilla save without a sidecar, initialize unknown social history and preserve existing native progression. Give the player a recoverable diagnostic if a previously modded save has an unreadable companion file. Preserve the originals for recovery.
5. Use versioned migrations on a copy. For instance a legacy `declined=true` proves the disposition only. It cannot reconstruct a witness or reason. Keep the old copy until the upgraded state passes invariants.

| Interruption or lifecycle event | Expected recovery |
|---|---|
| Crash before native commit | Old pair is authoritative. Ignore or retain unbound staging for diagnosis |
| Crash after native commit, before manifest update | Bind the pending snapshot to the observed token, finalize once |
| LOAD before a report | Restore pre-delivery state. Undyne is uninformed |
| Death and continue | Restore the social generation paired to the checkpoint actually used |
| New run | Empty run-scoped memories and receipts. Retain original game behavior |
| RESET or true reset | Draft policy clears ordinary mod memories. Exceptional cross-timeline awareness needs an owner-approved, character-specific rule |
| Cloud sync or copied save | Validate native/social pair locally. Offer recovery for a missing member. Never guess from the profile name |

To test, instrument a deliberate interruption after each durable write. Keep two native saves with identical plot/HP/room but different social decisions. Swap their sidecars, load a legacy save, then retry the same gift after restore. Release only when all recover deterministically and the base game can still load an unmodified save.
