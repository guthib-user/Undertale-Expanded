# Resolving an observation and delivering a claim

The game adapter can read the game’s truth. A character decision receives a view of one actor’s evidence. Keep the boundary in the function signature. The current [replay engine](../../../social_model.py) makes the rule evaluator take an actor, occasion, subject and that actor’s memories. The adapter is the only layer that should turn an encounter result into observations.

## Input contract

| Event | Required meaning | Failure behavior |
|---|---|---|
| `scene` | Start a new scene boundary | Expire all prior contact opportunities. Keep run-scoped evidence |
| `perceive` | Scene supplies cast, directed ports and narrowly identified cues | Resolve sight, hearing and comprehension. These current observations expire at the next scene |
| `observe` | Adapter identifies the witnesses of one fact about one subject | Add exactly that claim for each eligible observer |
| `contact` | This speaker can reach this listener within this scene | Create a directed opportunity. Reverse contact requires its own opportunity |
| `tell` | Opportunity still open and speaker has this exact fact about this subject | Deliver one claim. Reject wrong subject, invented detail or expired contact |
| `decide` | Actor has an active occasion and subject | Evaluate eligible rules once. Return action, cue, evidence and missing preconditions |

The authored fixtures use compact event IDs local to a replay. In a native integration namespace each resolved event by timeline, scene instance and monotonically assigned occurrence. Re-running a Step event on the next frame must produce the same occurrence if the underlying action has already committed. Two different acts in the same room need different occurrences even if both were INSULT. Reject reuse of an ID with different payload in development.

```json
[
  {"id":"r1","kind":"observe","fact":"visit_declined","subject":"human","witnesses":["papyrus"]},
  {"id":"r2","kind":"contact","speaker":"papyrus","listener":"undyne"},
  {"id":"r3","kind":"tell","speaker":"papyrus","listener":"undyne","subject":"human","fact":"visit_declined"},
  {"id":"r4","kind":"decide","actor":"undyne","occasion":"meet","subject":"human"}
]
```

That sequence authorizes an inquiry. Remove `r3` and the exchange never reaches Undyne. For multiple independent sources, an optional `basis` on a tell selects the speaker’s evidence event ID. The lab otherwise takes the shortest available provenance chain, with stable ID order for ties. Replace the report with “human killed Papyrus” and the replay must reject it. A future rumor/retraction feature needs a claim kind such as `speaker_alleges`, the time described, reliability, and a superseding evidence ID. Keep unverified allegations out of the positive fact set.

## Wiring physical scenes

1. For each native branch, identify the resolved action, observable channels and timing. A selected ACT is only an intent until the boss controller resolves hearing.
2. Bind named participants to actual instances in this scene. Build observer-specific visible and audible cues. A cutscene wall can permit sound while obscuring identity. A background NPC who is absent gets neither.
3. Emit the narrowest useful fact. A movement behind a screen can support `heard_disturbance`. Add `recognized_attacker` only on the channel that establishes identity.
4. Evaluate social links after observation. Family membership increases the priority of a response or creates an expectation. It cannot add a sensory channel.
5. At disclosure, log evidence IDs, speaker, listener and delivery occasion. The lab retains a causal path of event IDs and suppresses echoes of the same observation per listener, fact and subject. Inspect it with `python3 undertale_reaction_lab.py --explain report_delivered`. In a future scheduler, also deduplicate by listener, original claim and information version. Forwarded reports must retain origin so the same story coming home through two people cannot corroborate itself.
6. Use a world projection for physical availability and the actor’s evidence for what the actor can infer. A dead NPC cannot answer. Another NPC who called and got no answer knows only that the call failed.

Use [regression controls](../../QA/Scenes/Regression-Matrix.md) for an unrelated subject, a missing channel and a source unable to supply the claim. For native time progression use named milestones and due windows until a real game clock has an explicit pause/load contract.
