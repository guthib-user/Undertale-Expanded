# Add a reaction without losing a more important one

Open [the JSON catalogue](../../../content/social_cases.json). Its `rules` declare actor, occasion, ID, requirements, priority, action and cue; its `cases` declare ordered events and expected actions. The engine can show the winning rule, every eligible rule, missing requirements and the path to each supporting observation. The current catalogue uses original diagnostic action names. Native text, sprite frames, timing and effects bind to the action at the adapter layer.

```sh
python3 undertale_reaction_lab.py --explain fear_and_concern
python3 undertale_reaction_lab.py --explain favor_recalled_when_help_is_needed
python3 undertale_reaction_lab.py --check
```

## One authoring pass

1. Choose the actor and occasion. Write the default ordinary outcome first. In the shop example the neighbor continues their errand unless they perceive something relevant. Add exactly one default and give it a lower priority than conditional branches.
2. Write the first concrete difference the player should experience. A neighbor who remembers having a borrowed tool returned sees the injured human and offers a healing item. One fact is historical and belongs to the neighbor. The other is live and clears at the next scene. Both refer to the same human.
3. Add the rule and two fixtures. Start with a positive fixture, then remove only the returned-tool observation. The negative control should still offer a seat because injury is visible. Change the sight port to sound-only. The helper can ask about an unidentified voice but cannot select an item recipient from that sound.
4. Write the overlap before tuning priority. Add a threatening visible expression to the favorable history. Current proposed ordering gives precedence to guarded help. If both helping actions should coexist, create a single guarded handoff with a once-only item receipt; define what happens on full inventory. A larger priority number alone cannot express two compatible acts.
5. Bind to an owned action and a cue. If an offer was selected, the inventory may still be full, the item out of stock or the player uninterested. The [gift example](../../../gift_scene.py) rechecks feasibility and updates donor, receipt and inventory together. Reuse an existing outcome if it covers the desired effect.
6. Print the winning explanation, replay all cases, add the native admission/cleanup checks, and record which dossier changed. Voice review happens in full scene context with the selected action visible.

## Relevant-state audit per occasion

| Input dimension | Can affect | Counterexample for the door scene |
|---|---|---|
| Actor identity, life and location | Native admission | Papyrus absent; selecting a fallback line cannot create him |
| Run progression and room | Available occasion | A finished visit cannot silently begin again |
| Witness and subject | Knowledge | A jab at another person cannot satisfy his boundary about this interaction |
| Previous encounters and motives | Actor decision | One jab, later back-off, deliberate persistence have distinct implications |
| Audience, injuries and visible demeanor | Presentation and compatible actions | A refused guest can receive urgent aid outside |
| Active duties, schedule and contacts | Who is available, who may hear later | Undyne cannot hear a private decision just because she and Papyrus are friends |
| Inventory, traversal, party, other scene owners | Whether an action can be committed | A companion cannot force their way into a private invitation |
| Native route readers, persistence, language | Long-term effects and fallback | In ordinary Japanese play the scene must finish even when a new localized line is unavailable |

For each dimension record the named predicate, a test that changes it, or a short reason it is irrelevant to this particular scene. A projected state view is sufficient. Passing all raw flags into every NPC’s decision would bypass observer knowledge and make decisions impossible to audit.

For two independent conditions, cover ordinary, each alone, and both. For three or more, enumerate the combinations that can change the winning action, all known conflict pairs, and every high-reach gate. An ending or irreversible transfer deserves boundary and recovery tests even when a random sample happens to pass. Add a failure case for ambiguous priorities and a default missing from an occasion. Stable IDs let an author revise wording without invalidating replay history.
