# Technical Implementation Guides

Start from the repository root. The native target is Linux Steam v1.08. The Python lab runs without Undertale, external services or third-party packages. Keep one unmodified game install as the control.

```sh
python3 undertale_reaction_lab.py --demo
python3 undertale_reaction_lab.py --social
python3 gift_scene.py
python3 -m unittest discover -s tests -v
```

## Opening through Snowdin handoff

Use the [campaign implementation guide](Campaign/Opening-through-Snowdin/README.md) for this slice. Its room passes, original dialogue, native selectors, flag sheet and playtest controls give the steps for implementing the specified changes. The packets below provide the shared engine and earlier prototypes.

The [Toriel native example](GameMaker/Linux-v1.08/Cast/Toriel.md) implements a witnessed memory, an injury-sensitive response and a one-key save trailer. Compilation and off-engine replay have passed. Live playthrough is pending.

## Implementation packets

Pick the first packet whose prerequisites are satisfied. Each row ends in an observable result. Commit the native hook, its fixture, and its failure control together.

| Packet | Inputs and guide | Work product and exit test | Current state |
|---|---|---|---|
| 01. Perception at a room boundary | [Room perception](Runtime/Knowledge/Room-Perception.md), [evidence](Runtime/Knowledge/Events-and-Evidence.md) | Feed a staged native sight/sound snapshot to the adapter; match the four room fixtures | Spatial and report logic runnable in lab. Native room adapter pending |
| 02. Play the floor farewell | [Build and trace](GameMaker/Linux-v1.08/Build-and-Trace.md), [Napstablook](GameMaker/Linux-v1.08/Cast/Napstablook.md) | Obtain both EN outcomes plus JA fallback in a private launch; verify following room | English native branch compiled and reopened. Screen/audio checks pending |
| 03. Papyrus hears and sets a boundary | [Papyrus native guide](GameMaker/Linux-v1.08/Cast/Papyrus.md) and [selection](Runtime/Decisions/Selection-and-Effects.md) | Heard/ignored branch in battle, readable choice, refusal releases input at the door | Replay and native doorstep diagnostic exist. Full native branch pending |
| 04. Bind the timeline | [Save/load](Runtime/Persistence/Save-Load-Reset.md) | Two saves with identical apparent progress and distinct memories restore correctly across interrupted writes | One Toriel fact compiled and replayed off-engine. In-game save/load and additional keys pending |
| 05. Deliver a private report | 03 + 04, [Undyne](GameMaker/Linux-v1.08/Cast/Undyne.md) | One permitted report changes an eligible meeting without advancing the letter sequence | Replay active. Native delivery pending |
| 06. A reason to look for Papyrus | 04, [expectations](Runtime/Scheduling/Expectations-and-Absence.md) | Same concern after a benign delay and an unknown death; no duplicate after backtracking | Selection in lab. Clock/attendance producer specified |
| 07. A favor comes back as a real gift | 01 + 04, [world effects](GameMaker/Progression/World-Effects.md) | Full bag defers the gift, freeing a slot permits collection exactly once | Offline transaction runnable. Native inventory integration pending |
| 08. Expand reach | 03–07 as applicable, [effects](GameMaker/Progression/World-Effects.md), [regional coverage](../DCD/Cast/Recurring/Regional-Coverage.md) | One early encounter, two-room companion, and an ending coda with ordinary controls | Separate implementation packets |
| 09. Author and ship | [Catalogue authoring](Content/Authoring/Catalogue-and-Coverage.md), [playtest intake](Content/Playtesting/From-Bookmark-to-Branch.md), [cue production](Content/Presentation/Cues-and-Assets.md), [regressions](QA/Scenes/Regression-Matrix.md), [release](QA/Release/Offline-Distribution.md) | Reproduce a lead, fix its visible consequence, prove it on a clean second install | Offline bookmark/replay active; native capture and player release pending |

The [native runtime adapter](GameMaker/Linux-v1.08/Runtime-Adapter.md) gives script interfaces and a parity test for porting the same authored decisions into legacy GameMaker. Inspect a winning rule and its supporting and missing evidence with `python3 undertale_reaction_lab.py --explain missing_friend_outranks_gossip`.

## First work session

Run all four commands. Open the paired Papyrus traces for a heard versus busy ACT, and inspect the exterior `Alarm_0` and `Step_1` before touching the door. In a separate private build, run the [floor verifier](../tests/verify_floor_patch.py) and keep the clean archive hash. If a display and an eligible Waterfall save are available, record packet 02. Otherwise packet 03 can start with battle instrumentation and a fixture without waiting on the display. Keep a new cutscene out of the playable build until it restores control and survives the route checks in its guide.

The DCD [interaction surface](../DCD/World/Interactions/Interaction-Surface.md) owns the behavior being implemented. The named native entries here belong to the verified Linux build. A new technical shortcut that changes what an NPC can know or which route remains open is a design decision. Trace its player-facing effect back to the relevant dossier before merging.
