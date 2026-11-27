# Undertale Reactive World

The [opening through Snowdin handoff](TIGs/Campaign/Opening-through-Snowdin/README.md) contains the room-by-room instructions, relationship boundaries, original dialogue, live flag sheet and native verification commands. The [implementation standard](AGENTS.md) and [Toriel patch](TIGs/GameMaker/Linux-v1.08/Cast/Toriel.md) are the starting points for contributors.

This project explores how witnessed actions, private memories, and reports can change the playable story in Undertale. The first scenario follows Papyrus's decision about inviting the human home and what Undyne can learn afterward.

## Play the Linux chapter build

The [opening-through-Snowdin playtest](TIGs/GameMaker/Linux-v1.08/Snowdin-Playtest.md) includes the launch command, exact player routes, rebuild instructions and verification record. It runs offline in a separate copy of an owned Steam Linux 1.08 installation.

## Project references

- [Creative rules](Undertale_Creative_Rules.md) records the owner's current direction.
- [Vision brief](Undertale_Vision_Brief.md) describes the intended player experience.
- [Execution plan](Undertale_Execution_Plan.md) outlines integration, scene authoring, and playtesting.
- [Design and Creative Direction](DCD/README.md) contains the interaction model, relationship atlas, character dossiers, progression and performance direction.
- [Technical Implementation Guides](TIGs/README.md) contains the execution queue, native hook maps, runtime contracts, test matrix and offline release procedure.

## Run the decision prototype

```sh
python3 undertale_reaction_lab.py --demo
python3 undertale_reaction_lab.py --check
python3 undertale_reaction_lab.py --play
python3 undertale_reaction_lab.py --social
python3 undertale_reaction_lab.py --explain missing_friend_outranks_gossip
python3 gift_scene.py
python3 -m unittest discover -s tests -v
```

## Native patch probe

On 27 November 2026 the Linux UndertaleModTool CLI 0.9.2.0 successfully loaded a copy of the Steam v1.08 archive and compiled an original debug message into the exterior Papyrus object's Create event. Reopening the output and decompiling that event verified the message. The game launch and on-screen encounter are separate playtest steps.

Use an unpacked official Ubuntu x64 CLI and a fresh copy of the supported game data. Substitute those paths below. The output goes in the ignored local build folder.

```sh
mkdir -p build
"/path/to/UndertaleModCli" load "/path/to/clean/game.unx" -s patch/papyrus_doorstep_probe.csx -o build/probe.unx
"/path/to/UndertaleModCli" info build/probe.unx
```

The expected source SHA-256 is `cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334`. The tracked project contains the patch source, prototype, and design documents. Keep local game archives, decompiled outputs, saves, and tool binaries in the ignored directories.

The [Napstablook floor scene](TIGs/GameMaker/Linux-v1.08/Cast/Napstablook.md) now has a native conditional farewell. Its verifier builds a private archive, reopens it, checks the ordinary fallback and compares the unchanged control handler. Use the [build instructions](TIGs/GameMaker/Linux-v1.08/Build-and-Trace.md) to keep a verified copy for playtesting. The chapter build implements Papyrus’s refusal in-game. The longer Undyne report and neighbor-gift scenarios remain available in the offline lab.
