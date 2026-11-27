# Toriel remembers the dummy outside Home

The input is a resolved conversation Toriel witnessed in the Ruins. The output is one change in how she welcomes the child outside Home. When a hurt child reaches her, her immediate responsibility can take precedence over the joke she might otherwise make. This patch implements D091 and D120 for Linux Steam 1.08. The threshold of 4 HP comes from the original greeting.

| What happened in this timeline | Native greeting and added response | Evidence boundary |
|---|---|---|
| Frisk talked to the dummy and acknowledged the final response. Arrives with 4 HP or more. | Keep the native health-specific greeting. After the invitation to come along, Toriel remembers the introduction and offers the prospect of a host with a chair. | Toriel saw one act of courtesy. It supports a personal recollection. |
| Same lesson, arrives below 4 HP. | Keep the urgent native page. Insert D120 immediately afterward, followed by the original reassurance. “Here. Squeeze my hand. I can do the talking this time.” | She sees an injured child who tried talking through a problem before. She offers a hand and leaves the cause open. This line adds no claim about an assailant or the child's feelings. |
| Other dummy outcome, interrupted writer, or earlier save | Play the original greeting, including its own variation with health. | Selecting TALK or constructing Toriel's response alone cannot commit the memory. |
| Original non-English greeting | Keep the native localized pages, timing and ending. | The completed lesson still occurred. English is the only authored locale for the new responses. |

## Native handoff

1. The dummy's TALK arm assigns a marker to its specific new writer. Only an acknowledged terminal on page index 2 writes the run memory. Aborted and unrelated writers bypass it. Uses the original controller's page 447 and the base writer's Other_10 close path.
2. At the final native greeting selection, before healing, use the original HP threshold and current language. Urgent inserts after native page index 1, moving the remaining pages and closing once. Ordinary English transfers the original close to the end of D091. Both paths retain the ordinary writer and movement controller. The existing portrait and voice carry the follow-up.
3. Save the one implemented memory in a UE1 trailer inside the actual slot handled by scr_saveprocess. Rebuild defaults on SCR_GAMESTART. Parse it in scr_load before the game creates its temporary save. A legacy save starts without evidence of an acknowledged page. The trailer reader in this first patch recognizes one fact. Extend the writer and reader together when implementing the next persistent key.
4. A later conversation may use Toriel’s separately specified injury memory at the stairs. Her greeting supplies neither her friend's knowledge through the sealed door nor a judgment about how Frisk treats all monsters.

## Build and evidence

Run from the repo root. Use Python 3.11+, UndertaleModTool CLI 0.9.2.0 and either gjs or Node.js for the off-engine rehearsal. Give the verifier a fresh output path if keeping the archive.

```sh
python3 tests/verify_toriel_patch.py "$UTCLI" "$UTDATA" --output build/toriel-dummy-v1.unx
```

The verifier builds and reopens a private archive, checks the six edited native handlers against their reviewed decompilation, compares five unaffected handlers, verifies the clean input digest and executes the inserted logic against stand-ins for message arrays and line-oriented file I/O. The matrix varies receipt, locale and HP. It also exercises an unrelated writer, the wrong page, slot rollback, a legacy slot and a truncated trailer. The fingerprint check is intentional: inspect a diff before changing expected digests for a new patch.

**In-game acceptance remains open.** Use an isolated game and save profile. Play the dummy with TALK and another outcome. Save after the lesson, reload, then enter Home at 3 HP, 4 HP and full health on the appropriate profiles. Inspect face and voice, line fit, healing, close timing and movement into the next room. Restore a pre-lesson save and take the other path. Check the Japanese greeting separately. Publish patch source and evidence without original assets or tester saves. See [build and trace](../Build-and-Trace.md).
