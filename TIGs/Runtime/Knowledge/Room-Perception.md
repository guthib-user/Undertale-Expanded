# Room geometry and what each observer can learn

The [room resolver](../../../perception.py) and the last four [catalogue cases](../../../content/social_cases.json) are executable. A room snapshot supplies actors with a zone, available senses and optional skills. Its directed ports describe which sense crosses which zone boundary **at this moment**. Cues declare an emitter, channel, fact, subject and optional skills. Resolution yields observer-specific claims. A new `scene` boundary discards these momentary cues and expires contact. A lasting social interpretation can be expressed separately as a resolved `observe` event.

| Arrangement | Output supplied to the neighbor | Decision |
|---|---|---|
| Hall visible and audible from the counter | Visible injury belongs to the human. Sound belongs to an unidentified voice | Offer a seat |
| Door blocks sight but passes sound | A pained sound, source identity unknown | Ask if someone needs help |
| Door closed to both channels | No observation | Continue the errand |
| Hall visible, human both visibly hurt and frightening | Two visible cues about the same human | Offer help from a distance |

Changing the underlying HP in a native fixture without changing the observable cue must leave a blind observer’s decision alone. Equally, a wounded sprite can legitimately trigger a reaction regardless of which battle produced it. Only the native adapter can decide that the current lighting, facing, animation and costume visibly communicate injury. The rule evaluator receives a description of the observed condition.

## Adapt a room to the lab

1. Draw zones that actually change perception. For a shop this could be street, open doorway, counter, and back room. Use door state and positions at the moment the action resolves. Avoid permanent room-wide witness lists.
2. Mark directional ports separately for sight and sound. A direct port grants passage for that channel. Two connected ports do not automatically grant a view around a corner. Add a direct logical port only if the scene author verifies the whole path. Within a zone the prototype assumes the cue is perceivable by actors with the matching sense. Split the zone for an obscured alcove.
3. Emit limited cues. The hall contains Frisk, but an indistinct sound can have subject `unknown_voice`. The emitter tells the adapter where the sound originates; it does not identify the person to the listener. Add an identifying cue only when the listener can actually recognize it.
4. For a voice beyond a screen, emit a tone and recognizable words as separate cues. Give the words a skill requirement. A character can react to the tone while missing the content. Authors currently supply these capabilities and cue meanings.
5. Test reversing a port, closing the door, removing the observer, and two people seeing different details of one event. On room transition clear live cues. A reported recollection of an earlier limp should use a dated past-tense claim when persistent history is implemented.

For continuous native movement sample on meaningful changes such as entering an observation region, a door changing state, a battle act resolving or a staged expression appearing. Cache ports by room and door state. Reevaluate on boundary changes. The lab uses discrete snapshots. Dynamic raycasts, audio attenuation, witness facing and NPC schedules are native adapter tasks with authored fixtures as the oracle.
