# Implementing the opening through Snowdin

**Build target** · Linux Steam Undertale 1.08, English catalogue, UndertaleModTool CLI 0.9.2.0. SHA-256 of the inspected game.unx is `cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334`. Astra on High owns the framework and critical native work. The [first native campaign patch](../../GameMaker/Linux-v1.08/Cast/Toriel.md) implements two Toriel responses. Its live playtest is pending. This packet specifies the change against a private decompilation of that build. The original execution plan remains the project roadmap.

The [native chapter playtest](../../GameMaker/Linux-v1.08/Snowdin-Playtest.md) now implements the 115 foreground catalogue rows and five private exchanges. See its verification record for current test coverage and presentation decisions.

Start a clean timeline at boot. Finish the chapter on the first eastward crossing from `room_fogroom` (81) into `room_water1` (82). Take the optional walk back for the visit, phone, shops, hidden encounters or social branches before crossing. Objects present on later visits have explicit gates. Hard Mode ends in the Ruins. The earlier draft’s layer names remain useful for design. Use the following boundaries when wiring events.

| Layer | Concrete unit | Example | What survives |
|---|---|---|---|
| 1 · moment | One completed, perceptible action or page | Actual injured greeting, unsuccessful purchase, an unanswered ring | Presentation or a delivery token. Most moments end here |
| 2 · encounter | The same participants and target across turns or pages | This Whimsun has been checked before a threatening gesture | Per-target/encounter record, expires on exit or replacement |
| 3 · personal | An individual remembers something they experienced | Papyrus received an insult after warning this human. Napstablook recognizes the human from the floor | Owner-scoped fact on this save |
| 3.5 · opportunity | A specific person could now disclose, notice an absence, reserve a gift or change access | Papyrus takes the spare plate in. His brother can ask about it. | A reason and an eligible contact. The recipient still needs a delivery |
| 4 · local consequence | The first actual change to an invitation, stock, social group or another person's knowledge | The house visit stays closed, the customer gets a real item, a brother receives an explanation | Durable local outcome with a tested ordinary path |
| 5 · continuity | A future scene interprets an eligible outcome alongside its own circumstances | Undyne may ask after a missed appointment. A later reunion can finish a door joke | Candidate with owner and evidence. Later content decides its use |

## Execution order

1. Open the [room and writer adapter](Execution/Native-Adapter.md). Implement scope, delivery and the save trailer. Run the control game with empty content. Movement, battle order, choices, stock and saves must agree.
2. Open the run sheet and matching placement ledger for the part being patched. Each line identifies the player action, failure or revisit, and what the involved people can know.

| Area | Run sheet | Native instances, inheritance, events and doors |
|---|---|---|
| Boot, opening, puzzles, side paths | [Ruins](Execution/Rooms-Ruins.md) | [0–31](Atlas/01-Opening-and-Ruins.md) |
| Home through the exit encounter | [Home](Execution/Rooms-Home.md) | [32–43](Atlas/02-Home-and-Basement.md) |
| Forest, sentries, puzzles and dogs | [Forest](Execution/Rooms-Forest.md) | [44–67](Atlas/03-Forest.md) |
| Town, date, capture, fog | [Town](Execution/Rooms-Town.md) | [68–81](Atlas/04-Town-and-Fog.md) |
| Hidden destinations and shared systems | [Side rooms](Execution/Rooms-Side-and-shared.md) | [Conditional rooms and battle shells](Atlas/05-Associated-Rooms.md) |

3. Use the [combat and common interaction rules](Execution/Interaction-Families.md) and [native scene index](Bindings/Native-Scenes.tsv) for native branches. The [flag sheet](Flags/README.md), [hook selectors](Bindings/Hooks.tsv), [receipts](Bindings/Receipts.tsv) and [English lines](Dialogue/English.tsv) are the data contract.
4. Install the [scripted scenes](Execution/Scripted-Cascades.md) in their listed owners. Consult the [relationship and continuity guide](Execution/Relationships-and-Continuity.md) before moving evidence between people. A new relationship, observer, report or exception needs an entry there.
5. Run the [verification and playtest sequence](QA/Playthroughs.md). A checked selector is evidence of the insertion location. The room pass and actual rendering, input, audio, save and route checks still require the patched game.

The 95 room entries include conditioned, later-only and shared resources. The indexes cover placed owners and selected spawned controllers, with extra tables for battle and phone dispatch. The default for each original interaction and menu outcome is to execute the native result. Only a listed delivered page or admitted scene adds a change. This makes thousands of combinations of prior actions tractable without promising a separate line for every combination. For a newly discovered interaction, add the observed owner, branch and control save, then register additional content if its consequences merit it.

## Find an exact instance

From the project root run the following. The first command lists the placed owners in east town with native IDs and coordinates. The second follows the daughter's own and inherited events in a private dump and prints local line numbers for message keys, choices, state writes, item calls and transitions. Use the supplied room creation entry for spawn-time variants and inspect native dispatch for dynamic objects. The raw placement tables are split into [opening](Bindings/Placements-000-031.tsv), [Home](Bindings/Placements-032-043.tsv), [forest](Bindings/Placements-044-067.tsv), [town](Bindings/Placements-068-081.tsv) and [side/shared rooms](Bindings/Placements-082-335.tsv). The room ledgers also list grouped scenery and collision support.

```sh
python3 TIGs/Campaign/Opening-through-Snowdin/inspect_room.py 69
python3 TIGs/Campaign/Opening-through-Snowdin/inspect_room.py 69 --instance 103305 --dump "$DUMP/CodeEntries"
python3 TIGs/Campaign/Opening-through-Snowdin/verify_spec.py --dump "$DUMP/CodeEntries"
```
