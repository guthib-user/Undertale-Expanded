# Walk-up conversations in the Linux 1.08 build

Face a present character and press the normal confirm button. After their greeting the left choice runs the usual interaction, such as Talk, Shop, Stay, Cross or Help. Ask opens two subjects. The first has an authored follow-up once the player finishes hearing the first answer. The second gives information that remains available on later visits. More returns to the same conversation, where the player can ask the other question or choose the original action. Goodbye releases movement. A return visit has its own greeting even if the player chose only the original interaction the first time.

## What counts as a speaker

The [bindings](../../../patch/conversations/bindings.tsv) match 131 authored profiles through 162 object and condition combinations. Profiles identify an individual across locations when the game provides that connection. Four advisory Froggits plus the text-skipping Froggit have separate answers. Six Tem Village residents sharing one native object resolve individually. The living-room chair checks whether Toriel occupies it. At the Snowdin inn, the child and the decoy share a readable object and take different paths. The same hotel door object can be a guest expecting tea, another expecting a bun, or a shuffling sound beneath a door. Use the actual bindings for a character-by-character inventory.

The [voices](../../../patch/conversations/voices.tsv) give the exact greeting, return greeting, two player topics, two answers, follow-up and native interaction label. The [context table](../../../patch/conversations/context.tsv) overrides individual fields. Earlier matching rows win for a given speaker and field. For example, Papyrus can remember refusing a visit, Dogamy can remember witnessing his wife's death, and Toriel can recall the control for the current room. An absent actor cannot deliver a line. A silent character can answer by moving, making a sound, or declining to speak.

Snowdin, Gerson, Bratty and Catty, Burgerpants and the Tem Shop use their five native shop interfaces. Selecting a native Talk subject at an occupied counter now unlocks a shop-specific return greeting. Shop stock, prices and topic selection continue through the original handlers. In Waterfall, face north and confirm beside Onionsan while they are above water and following you during their walk. Walk on ends that conversation. Scripted-only encounters and battle ACT menus have their own scene implementations. These counts describe the matched conversations across the game, including later locations. They do not certify that a tester can meet every speaker on one route.

## Native handoff

1. In each of the four collision directions in `obj_mainchara.Other_10`, resolve the physical target. Call `scr_ue_chat_open` in that instance. If it declines, execute the original `scr_interact` immediately. Room furniture, forced scenes and unrelated script callers retain their original input paths.
2. Admission requires English, the run ledger, free movement, no active battle, and no active dialogue writer. The actor's native Create logic has already run. The resolver checks additional conditions for actors sharing an object. The optional Onionsan input also checks the native introduction state, surface state, follower and horizontal distance.
3. Save the original message pages, message code, previous choice, portrait, expression and text type. Create one dialoguer and link its writer to that dialoguer and target. Choice codes 9301, 9303 and 9305 dispatch only within the owning conversation. At the question screen, displaying a subject has no inventory, plot, native visit or purchase effect.
4. After the initial menu selection, write the meeting receipt. Tag the final personal-answer page for the existing writer acknowledgement. An interrupted answer does not unlock the follow-up. The informational topic can be repeated without prerequisites. The actor can still react to current, local evidence on any visit.
5. Native interaction selection schedules a handoff. After this writer closes, its owning dialoguer restores the prior message state and sets the original surviving target's interaction request once. From there the original actor owns its menu, facing, purchase, offer, fight, puzzle or departure. Goodbye skips this handoff. This preserves an earlier route-specific dialogue menu when one is available on the native path.

## Persistent flags

| Stable key | Owner | Write | Reader |
|---|---|---|---|
| `chat.met.<key>` | The individual identified by the voice table | Player selects either first-menu option | Return greeting on the next contact, including after loading a save |
| `chat.asked.<key>` | Same individual | The writer acknowledges the final personal-answer page | Asking that topic again adds the authored follow-up. The practical answer is always available |
| `chat.shop.<1..5>` | Native shop counter | Player chooses a valid Talk subject while the shopkeeper is present in the ordinary shop state | The next native topic-selection greeting |

The loader bounds its scan by the size of the compiled recognized key set and the closing marker. The preceding playtest used a 256-line bound, which would discard a valid long conversation history. The new keys start empty on older saves. The mod cannot reconstruct individual conversations the previous build never recorded.

## Acceptance checks

| Playtest | Expected observation |
|---|---|
| Go to Grillby's. Ask Grillby about the counter, finish the answer, and choose More. Ask again. | He uses coasters to answer. On the second ask he slides another within reach. Another patron has their own topics and memory. |
| Ask the Snowdin innkeeper about her beds, then choose Goodbye and speak again. | No charge, sleep or room transition. She recognizes you. Stay still opens the original room offer. |
| Talk to Toriel at the practice dummy. Ask for the local reminder twice. | Both answers explain how to reach ACT and Talk. Asking her for help leaves the dummy encounter available. |
| Talk to two differently placed frogs in the same Ruins room, or to Bob and the neighboring Tem. | Each offers their own subjects. Speaking to one does not consume the other's introduction. |
| In a history where Dogamy witnessed Dogaressa die and survived, approach him at the bar. | His opening sets a boundary. The personal topic is her chair. Later questions respect what he witnessed. |
| Use Talk to open an existing route-specific choice, or Shop to buy from the Nice Cream vendor. | The original action starts after the conversation writer closes. Asking a personal question alone has no transaction effect. |
| Save after exhausting conversations and continue. | Completed subjects and previous route receipts remain readable, including a synthetic history exceeding 256 records. |

The archive was re-opened and its compiled helpers rehearsed off-engine. The rehearsal exercises each authored profile, native interaction handoff, repeatable information, and a full conversation ledger. The engine's physical target selection, actual viewport fit, portraits, voice sounds, map availability and timing still require graphical playtesting.
