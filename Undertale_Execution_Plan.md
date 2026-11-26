# Undertale reactive world · execution plan
**26 November 2026 · Astra's proposal for the first development cycle**

Read this alongside **Undertale_Creative_Rules.md** and **Undertale_Vision_Brief.md**. The six creative rules govern this design. Scope choices, estimates, and story outcomes in this plan are recommendations for playtesting. The owner can revise them.

## The decision

Build a patch for the original PC game. Keep its room traversal, battle controls, dialogue renderer, audio, and existing scenes. Add an event-driven layer that gives characters memories, access to specific information, and a choice of authored actions. A character's decision must be able to change something the player can actually encounter later. An offline, deterministic runtime is my recommendation. Development assistance can use models for analysis, alternatives, content checks, and tooling. Other players can run the result without an AI account, model download, or network service.

Start with one social decision involving Papyrus that carries into Waterfall. Spend the first development effort finding out whether a consequence can survive an actual battle, an actual save, a return trip, and a later encounter. Spend the first writing effort on whether the player buys his reason. Either finding can change the architecture or creative direction much more cheaply now than after writing two hundred reactions.

## What we have verified

| Evidence | Bearing on the work |
|---|---|
| The installed native Linux Steam archive is 62,960,358 bytes. Its MD5 matches Undertale **v1.08, Linux Steam**, and its header's bytecode marker is 16. The Steam manifest gives build 4279148. | We have a concrete first target on the owner's Nobara system. The SHA-256 for build identification is `cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334`. [Version table](https://github.com/UnderminersTeam/UndertaleModTool/wiki/Undertale-versions-and-bytecode) |
| A read-only inspection found `obj_papyrusboss`, `obj_papyrus_houseoutside`, `obj_papdate`, `obj_savepoint`, `room_tundra_paproom`, `room_papdate`, and `room_water_undynehouse`. The archive indexes 336 rooms and 6,272 code entries. | These are real starting points for tracing the battle input, invitation, and downstream scenes. The specific event that commits each decision and the flags it touches still need inspection. |
| UndertaleModTool documents a Linux CLI and scriptable editing of GameMaker data files. A released co-op mod describes adding another HP bar, changing turns, and editing cutscenes. | A mod of this depth is technically plausible. These precedents establish different things from a working patch on our installation. [Tool documentation](https://github.com/UnderminersTeam/UndertaleModTool) · [Co-op mod creator's notes](https://www.moddb.com/mods/undertale-together/features/undertale-together-info/1000) |
| Papyrus already interprets early insults generously. The exchange changes with repetition and with the phase of his battle. His friendship feeds the Undyne hangout, which feeds later Pacifist content. | Count resolved interactions at the point he actually responds. Trace the exterior invitation, the later call, and the return to Undyne's house. A refusal at one doorway alone would leave contradictory scenes. [Papyrus battle](https://undertale.wiki/w/Papyrus/In_battle) · [Papyrus hangout](https://undertale.wiki/w/Papyrus_date) · [Undyne hangout](https://undertale.wiki/w/Undyne_date) |

The candidate game data is at `~/.local/share/Steam/steamapps/common/Undertale/assets/game.unx`. Planning inspection read archive metadata and identifiers. Patch application, runtime hooks, save isolation, and playthrough behavior are outstanding engineering tests. The usual locations checked had no UndertaleModTool CLI. Direct release download from the workspace shell failed at DNS resolution.

## The first playable build

**One battle, one doorstep, one consequence in Waterfall.** A tester starts before the Papyrus battle. Papyrus treats the initial insult with his familiar generosity. A later authored exchange lets him recognize that the player might mean it. The player has a legible opportunity to drop it, explain, or deliberately continue. On the escalation path he can still accept mercy and decide against inviting the human into his house. The choice to continue has to read as intentional. Counting repeated menu presses across combat phases would misread someone exploring the ACT menu or choosing an action Papyrus was too busy to hear.

At the doorstep his manner and the invitation reflect the decision he remembers. In Waterfall, first test what happens when he keeps it private. Undyne should have her own business with the human and no specific opinion about that conversation. Then test a version where Papyrus has an occasion and a reason to tell her something. Give her exactly the information he chose to share. For an early prototype, use a reachable authored phone or in-person exchange and a later visit to the house from a checkpoint. The entire trip also needs one continuous end-to-end playthrough before release.

| Playtest run | Expected proof |
|---|---|
| Friendly or ordinary | Normal battle resolution and both vanilla social variants remain reachable under their original conditions. |
| Single jab or backing off | An appropriate acknowledgement, with no automatic cancellation. A battle input that never reached him creates no social memory. |
| Deliberately continuing after a warning | He can refuse the invitation. The game records mercy separately, changes subsequent staging, and allows the player to continue on a valid route. |
| Later apology | He may acknowledge it and still keep his boundary. Any restoration of trust is a distinct authored decision. Test re-entering the room after each result. |
| Private versus reported | Keep all player actions equal and vary whether the report was actually delivered. Only the informed Undyne can use its contents. |
| Positive action plus visible injury | A small kindness can earn later help. A helper who sees injury has a reason to offer it now. On accepting a gift it enters inventory once. A full inventory gets an appropriate response and the gift remains available if intended. |
| Reload or abandon | Save before the exchange, reload after it, and play differently. Reload a later save twice. Memory, rewards, invitations, room occupancy, presentation, and delivered reports match the chosen history. |

Build the first three rows first. Add the report, a positive branch, and persistence checks before calling the slice representative. A proposal worth testing is for Papyrus to refuse the date yet later defend the human on a matter of fairness. That gives the player two different judgments by the same person. The long-term effect on True Pacifist, the possibility of reconciliation, and the wording of all new exchanges belong to creative review. In early builds, trace every affected prerequisite and explicitly show testers which future branch is pending.

## How the game decides

### Runnable decision experiment

The companion file **undertale_reaction_lab.py** runs with Python 3 and its standard library. Six example histories and regression checks exercised friendly behavior, an unheard ACT, backing off, a private refusal, a delivered report, and an apology. The command-line playtest also passed a bookmark, undo, and replay check. These are diagnostic scene summaries. In-engine timing, dialogue, artwork, and patch application remain to be tested in Undertale.

```bash
python3 undertale_reaction_lab.py --demo
python3 undertale_reaction_lab.py --play
python3 undertale_reaction_lab.py --check
```

For the clearest comparison, enter `jab`, `warn`, `press`, `spare`, `door`, `contact`, and `meet`. Undyne still has no knowledge of the refusal. Enter `undo`, then `report` and `meet`. She can now ask about the refused visit. Papyrus only told her that he declined. The insult and apology remain private. Use `mark` to save the triggering sequence and a design note, then run `python3 undertale_reaction_lab.py --replay case.json` with your bookmark's filename. These fixtures can later exercise the same outcomes in the game adapter.

### Runtime responsibilities

| Part | Design and responsibility |
|---|---|
| Game integration | Small version-specific adapters observe committed ACT choices, battle resolutions, conversations, room transitions, and save operations. The same adapters execute supported game actions. Map named resources to the verified target build. |
| World history | Record significant events with stable IDs, people involved, place, logical time, and relevant details. Maintain compact current facts such as alive, available, invited, and present. Keep event identity even when two incidents use the same immediate response. A relative might care about one of them much later. |
| Character knowledge | Record who perceived what, through which senses or speaker, and when. Perception can be partial. Reports can omit details. A character can remember a claim, doubt it, or act on a suspicion. Model separately the absence, the death, and the identity of the person responsible. |
| Character decisions | At a meaningful occasion, get plausible responses for that character and situation. Filter by known facts, motive, obligations, prior commitments, and what they can do here. Give authored exceptions precedence over ordinary responses where both apply. Use repeat history and stable tie-breaking. Preserve the selected result on save. |
| World changes | Validate effects before committing them. A gift needs an item and space, a call needs a speaker and recipient, a meeting needs both characters available. Apply related changes together and mark one-time effects as consumed. Fire follow-up events only after success. |
| Presentation | Each authored beat chooses words, expression, movement, pauses, dialogue sound, effects and, when warranted, a music transition. Give the scene control over music and return it cleanly when interrupted, skipped, or exited. |
| Playtest tools | Record which conditions admitted or rejected a response, what the character knew, what they intended, and what changed. Capture the scenario before the decision and replay alternatives. These diagnostics belong in the developer build. |

**World facts and an NPC's evidence need distinct scopes.** A room may need the true state of a door or whether someone is alive in order to stage the scene correctly. The person in that room can only speak or plan from their experience. Make the authoring validator reject a character line that requires knowledge of an unreported killer using a private global flag. Give the world scheduler access to global state for physical consequences. Give the character's decision access to their immediate senses, prior knowledge, beliefs, and obligations.

**Start with authored priorities.** If too many actions compete when several characters are present, add a small scoring system for optional behaviors such as whom to check on. Keep decisive story commitments inspectable. Re-evaluate on an event or a scene boundary. Bullet movement, collisions, text rendering, and music playback keep their ordinary update loops. Offscreen events can use appointments and logical scene progression. A missing friend matters when a familiar contact or meeting was due, regardless of how long the player left the game paused.

**Preserve meaningful history while sharing outcomes.** Many strangers can flee after witnessing a killing, or thank the player for any one of several ordinary favors. Choose a specific variation when identity, prior treatment, relationship, duty, audience, or visible condition changes the decision. Jerry can inspire little personal grief in a witness who still fears the human. An observer standing outside hearing distance can react to someone leaving upset and remain unaware of what was said. At battle entry, explicitly decide which nearby participants can see the action and whether an overworld observer can perceive anything inside that encounter.

## Authoring at a scale we can finish

Build a small, sourced relationship register as each region enters production. Each entry records the direction of the relationship, the evidence, the opportunity for contact, what each party normally expects, and how the relationship might affect a decision. Distinguish **established in the game**, **supported inference**, and **authored for the mod**. Keep location proximity as its own fact. For example, Onionsan lives in the room before Shyren's. A proposed routine where they regularly hear her practicing can be established in play, so that a later silence has meaning. Undyne already notices Papyrus missing a meeting and breaking his usual phone habit. [Onionsan](https://undertale.wiki/w/Onionsan) · [Undyne's encounter](https://undertale.wiki/w/Undyne/In_battle)

For each principal speaker, build a short voice and behavior guide from observed scenes. Record what they want, where they're perceptive, what they consistently misread, what embarrasses them, how they evade a question, and what can make them drop an act. Write original interactions around those decisions. In reviews, hide the speaker name and portrait for selected lines and ask who the owner hears. Then restore performance and judge the scene in motion. Capture why a line sounded wrong. Capitals, punctuation, and familiar verbal habits can never carry all of Papyrus's characterization on their own.

A writer should be able to add a common reaction without editing game logic. Start with readable content records compiled at build time into native game data or GML, depending on the first tool test. Each record carries a stable ID, occasion, speaker, eligibility, effect, presentation references, and repeat behavior. Let specialist scenes call supported actions such as declining an invitation, delivering a report, scheduling a visit, offering an item, or starting an encounter. Implement a new action once when playtesting reveals a need. Use named asset references and validate them against the owner's installed build. This supports a large body of content while keeping effects reviewable.

Manage breadth with a coverage sheet per region. Give ordinary interactions a shared response, select personal exceptions from the relationship register, and trace high-impact branches through their later dependencies. Track authoring time and bugs per accepted branch during the slice. Use those numbers to revise the regional schedule. A catalogue of thousands of lines before anyone has played the first ten minutes would give a misleading impression of progress.

## Playtesting as an authoring tool

In the playtest build, a tester can mark the current moment and describe what they expected. Preserve the checkpoint or the nearest replayable start, recorded input, code/content revision, RNG seed where applicable, room, participants, knowledge, selected response, consequential changes, and presentation cue IDs. The export should explain why the current outcome happened. Capture mod-owned records by default and keep any game-derived checkpoint private to the tester's installation.

Give each request the smallest change that can satisfy it. A missing line can need an existing response with different wording. A wrong invitation can mean the character heard the insult but the doorway never consulted the decision. A missing portrait or sound can become an asset request with speaker, trigger, dimensions or timing after inspecting the target, existing fallback, and the exact scene for review. A fundamentally new behavior goes into the action vocabulary. Replay the triggering case, a nearby case that should diverge, and at least one later scene that consumes the result. Give the owner a **keep, revise, or drop** decision after experiencing it. Ship accepted changes as a tested patch version.

## Saves, routes, and presentation

1. **Trace the original save boundary first.** Identify when this build commits, reloads after death, returns to title, and resets. Test with a separate profile and check where the runner actually writes. Compare vanilla and mod state before and after an interrupted save. Keep player saves and Steam Cloud outside experiments until isolation is verified.
2. **Store mod state with a format version and a save generation.** Prefer committing it with the base game at a verified compatible boundary. If a sidecar is necessary, write complete generations and associate them with the corresponding base checkpoint. Test failure between the two writes, two saves from the same room with different histories, copied saves, first load from an existing run, and migration after an update. Report conflicts and offer recovery to a verified pair. Use unknown history for imported saves where the base state cannot prove a prior interaction.
3. **Separate evidence within a run from explicitly authorized timeline memories.** Default new social memories to ordinary SAVE/LOAD semantics. Keep established vanilla timeline behavior under the game. Adding Frisk's independent memory, changing Flowey's awareness, or adopting the owner's Player/Frisk continuity is a creative decision. Keep event ownership flexible enough to represent it later.
4. **Audit the consumers of each major route event.** For a changed invitation, trace who appears at the doorstep, what Papyrus says on the phone, whether Undyne's hangout can begin, and which ending prerequisites read the resulting state. Physical invitation, completed date, trust, and willingness to introduce someone can diverge. If a meeting moves earlier, check actor availability, room setup, rewards, revisit logic, and the old trigger. Log when a route closes intentionally. Treat an unwinnable main path as a defect.
5. **Review what the player can perceive.** Low health can produce visible strain. Fear can make an opponent leave space during a conversation. A character can notice an unsettling expression midway through an uncleared area or after a violent run is abandoned. A hidden route label belongs to progression logic. Use visible behavior and prior experiences to justify character reactions. Test interruption, text advance, room exit, audio overlap, and restored music for each major scene.

## Engineering milestones and effort

These are planning estimates in focused person-days for a developer familiar with the tools, with owner playtest feedback available. They are not delivery dates. Re-estimate after the first patch and again after the complete slice.

| Milestone | Work and dependency | Exit evidence | Estimate |
|---|---|---|---|
| 0. Known build | Fingerprint the local archive, acquire and pin the official CLI, work against a separate copy, isolate saves, run a neutral scene marker and a clean control. | Reproducible patch, vanilla control, observed marker on Nobara, clean uninstall and intact test saves. Inventory portion completed. | 1–3 days |
| 1. One lasting decision | Trace the actual ACT resolution, invitation consumer, and save/door transitions. Add one friendly and one escalation outcome. | Play both histories from the same starting point and verify after reload and room re-entry. | 3–8 days |
| 2. The social slice | Add report delivery, later Waterfall behavior, injury or a positive favor, character-specific performance, and creative review. Exercise the neutral continuation and ordinary friendship route. | The player can tell what mattered. A blind observer cannot know the private incident. Repeated visits have coherent outcomes. | 5–15 days |
| 3. Branch authoring and packaging | Automate checkpoints and diagnostics, asset requests, rule validation, versioned state and a clean install rehearsal. Fold these tools into milestones 1–2 as needed. | Owner flags a missed beat, developer authors a fix, tester replays both affected and control branches on a second machine. | 3–10 days |
| 4. Regional pilot | Extend across Snowdin and Waterfall, including ordinary monsters, absences, positive ties, a delayed consequence, and representative content volume. | Measure authoring throughput, replay time, branch defects, memory use, and platform costs. | Re-estimate from the slice |
| 5. Larger changes | Introduce a short-lived overworld companion, then a combat intervention, then party turns where justified. Add an earlier encounter and a playable finale divergence one at a time. | Follower survives transitions, combat and departure, early events resolve once, and at least two distinct finales play through to credits. | Estimate per approved feature |

The first four rows total roughly **12–36 person-days** before regional expansion, with overlap possible. Volunteer schedules, toolchain problems, and dialogue revisions can lengthen elapsed time considerably. Full Underground coverage is a multi-stage production. Budget it after we know how many accepted situations one person can actually author, integrate, and replay.

## The failure modes that would change this plan

| Finding in play | Response |
|---|---|
| The runtime hook fires every frame, on highlighting an ACT, or during an encounter where the action was never heard. | Move to the resolved action event. Give each committed action an identity and verify one effect per occurrence. |
| Room scripts silently re-create characters or restore vanilla route assumptions. | Map the competing writers for this scene and adapt the smallest authoritative transition. Keep a regression fixture for the return visit. If commitments are scattered across too many consumers, reduce the first region and establish a single adapter before expanding. |
| Reconciliation contradicts Pacifist progression. | Decide what constitutes a friendship and what is sufficient for each introduction. Give later scenes explicit conditions, and play through to credits before releasing a change to ending eligibility. |
| Reactions feel generic despite producing valid state. | Rework motive, scene initiation, and delivery. Test a pair of characters with the same evidence and different stakes. Use the owner's feedback before bulk writing. |
| Quicker, compact choices restrict essential player expression. | Add a typed-intent experiment at one dialogue prompt. Offer a correction when a phrase is ambiguous. Measure recognition and correction burden on held-out inputs. Keep outcome decisions and spoken lines authored. |
| Model, tools, or graphics assets become a setup burden for players. | Compile authoring content ahead of time, ship a local patch and original additions, and keep a fallback for missing optional presentation assets. Players install against a supported game they own. |

## Working together and distributing the result

A private repo is useful once implementation begins. Organize it around `docs/creative/` for the living rules, `research/` for sourced relationship notes and build identifiers, `content/` for new scenes and reactions, `patch/` for version-specific game integration, and `tests/` for fixtures and acceptance runs. Keep the original game archive, extracted material, developer test saves, and personal paths outside version control. Share new authored code, assets, and a patch that uses each player's installed copy. Verify a clean install and restore on each advertised build. Linux native Steam is the first candidate, with Windows Steam the next recommended target once a corresponding build and tester are available.

The developer owns the harness, patch, regression coverage, content tooling, first writing passes, and project maintenance. The owner directs creative changes and plays selected contrasting scenes. Ask for targeted judgments such as whether Papyrus would still intervene for this person, or whether a particular pause makes him sound hurt or threatening. Incorporate accepted creative changes into the living rules and link the affected scenarios. GitHub can be connected when there is code worth collaborating on. No model switch or further game-asset upload is needed to begin.

**Immediate dependency for an in-game patch:** supply the path to an existing official UndertaleModTool CLI, or make the upstream Ubuntu x64 CLI ZIP available to this workspace. The first machine already has the game, Steam, Git, and Python. On receipt, pin and test the actual binary, confirm its command syntax, isolate the game and saves, then perform milestone 0. [Official releases](https://github.com/UnderminersTeam/UndertaleModTool/releases)

**Creative choice with near-term impact:** whether contextual dialogue choices satisfy the first playable test or typing freely is part of the minimum experience. The provisional build uses existing ACTs and one authored clarification. Decide the Player/Frisk timeline model before authoring special reset-aware scenes, combat-party depth before planning battle UI, and new ending conditions before promising a route to players.
