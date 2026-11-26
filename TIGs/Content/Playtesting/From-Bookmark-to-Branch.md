# Turn a promising playtest moment into an implemented branch

The existing [reaction lab](../../../undertale_reaction_lab.py) can capture a replay during `--play`. The current bookmark records a version, actions and note. This is a working developer-side loop. A native hotkey, private save capture and in-game overlay are specified below as the next tooling slice.

```sh
mkdir -p private
python3 undertale_reaction_lab.py --play
python3 undertale_reaction_lab.py --replay private/example.json
python3 undertale_reaction_lab.py --social
```

During play type `help` to see available commands and use `mark` at the interesting response. Enter `private/example.json` at the filename prompt, or use the actual saved path printed by the lab for `--replay`. The example path above only works if you put a bookmark there. Keep private saves and game footage out of the published source.

## Work one lead

**Observed:** Frisk deliberately presses after Papyrus has made a boundary clear, spares him, and arrives at his house. **Desired test:** he can refuse to host today. Replay `jab → warn → press → spare → door`. Control A replaces `press` with `back_off`. Control B begins `missed → spare → door`. Neither control warrants a refusal. Close the date writer and walk to the next room in both outcomes. An invitation line changing while Frisk walks through the door is a mechanical failure.

1. **Reproduce.** Save the shortest action list yielding the problem; record build, baseline scene and first impossible or surprisingly ordinary beat. Identify the moment the player could tell something happened.
2. **Choose the intervention.** Missing expression needs a performance cue. Missing shared consequence needs a decision rule. Missing practical consequence needs a world effect with an owner and commit point. If an existing branch already means the same thing, reuse it.
3. **Check evidence.** Write one sentence for what each actor knows, how they learned it, what they want, and who remains uninformed. Give a contradictory or unrelated case that keeps the ordinary outcome.
4. **Create the smallest native change.** Add or update the DCD dossier. Add a positive and a negative fixture to `content/social_cases.json`. Locate the native writer and the actual scene completion in the TIG. Implement the adapter only after the fixture predicts the intended outcome.
5. **Request resources when needed.** Attach a cue/spec and fallback to the lead. A missing portrait can wait while the decision and exit are tested. A missing collision-safe room exit blocks that particular native scene.
6. **Close the lead with evidence.** Record patch digest or commit, fixture IDs, observed line/action, return of input and next-room result. An unimplemented but compelling new case stays open with a reproducible bookmark.

## Native bookmark extension

Capture a short ring buffer of resolved inputs, decision IDs, room/actor keys, source and delivery IDs, rejected rules, effect receipts and cue ownership. On the bookmark key copy the buffer plus the build hash and a **local** reference to an optional save snapshot. Freeze the snapshot when the key is pressed. A later scene must not overwrite it. On replay reject mismatched archive/schema versions with a readable diagnostic. Group repeated leads by actor, occasion, missing consequence and divergent decision. Keep playtester notes separate so two descriptions of the same fault can coexist. Ship the game with developer capture optional and all decisions executable offline.
