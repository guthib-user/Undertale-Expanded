# Select a response and commit its effects

A response rule has an ID, actor, occasion, preconditions, priority, action and cue. The interaction’s subject is the default subject of each requirement. `subjects` can bind individual requirements to a different named person. During a meeting with the human, Undyne’s missed-meeting and unanswered-call facts must both refer to Papyrus. Matching only a fact name creates a subtle false accusation.

## Selection in the current lab

1. Filter the catalogue by actor and occasion. Compute the required `(fact, subject)` pairs for each candidate.
2. Remove candidates whose requirements are missing. Keep the missing pairs for a development trace.
3. Take the unique eligible candidate of highest priority. Treat a tie as an authoring error. A zero-requirement default covers the ordinary occasion.
4. Return winning rule ID, action, cue, supporting evidence and absent requirements. The caller can explain the choice with no access to another person’s memories.

For the Waterfall meeting, duty is priority 0, the delivered visit report is 10 and a missing trainee with two observations is 30. The numbers express precedence within this occasion. Adding “injured human” at 40 would silence the search in every case where both qualify. Write the mixed case first: can she delegate aid and still leave? If so author one compatible compound action or a brief interjection with a return point.

## Native implementation contract

Separate four operations. **Admit** checks scene feasibility and ownership (a valid host, entry still open, required surface present). **Decide** chooses what the actor wants from their observations and motive. **Commit** applies world changes at the designated boundary. **Present** drives writers, motion and sound from the committed result. Some choices, such as acceptance of a gift, require a player response during presentation. Treat that response as the next resolved event and commit inventory there.

| Effect | Preconditions to recheck at commit | Atomic result | Retry result |
|---|---|---|---|
| Decide invitation | Undecided, host present, refusal scene can run | Set one invite disposition on this timeline | Read stored disposition, use repeat beat |
| Deliver report | Still reachable, speaker still has claim, no later correction | Add one delivery record to listener | Previously delivered claim with same origin is available once |
| Give one item | Offer open, donor owns item, a real slot is free | Insert once, decrement stock and mark collected | Return existing receipt or keep offer open if full |
| Complete early event | Base prerequisites, native commit not already passed | One completion with source occasion | Original trigger takes its completed path |
| Part from companion | The active roster owns this companion | Update roster and reconcile scene instance | Subsequent room entry has one expected instance or none |

## Detect contradictory writes

Give each contested resource an owner: the scene writer, inventory slot, character schedule, room transition or ending family. Two readers can enqueue desires. Only the owner commits. For a gift interrupted by a room change, validate all fields before insertion, snapshot the old slot and offer state, commit in one game event and save their generation together. Failed insertion retains the offer. For an escort crossing a room, retain canonical roster state and recreate the visual instance idempotently on entry.

During development emit a compact trace per decision with event, actor, eligible and rejected rules, winning rule, original evidence IDs, effect receipt and presentation owner. Give QA a view that hides privileged facts while blind-playing. The automated lab stops at decision output. Inventory, native save commits and scheduling require the separate integration gates in [world effects](../../GameMaker/Progression/World-Effects.md).
