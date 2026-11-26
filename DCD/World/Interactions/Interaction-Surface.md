# How an interaction crosses the world

The unit of design is a **resolved action in a particular scene**. Pressing INSULT, Papyrus hearing it, Papyrus interpreting it as intentional, and a later refusal are four different moments. A player should be able to alter the chain by changing the relevant moment. A scene author should be able to identify exactly where it broke.

## Four overlapping maps

| Map | Nodes and directed edges | What traverses an edge | Example break |
|---|---|---|---|
| Physical perception | Participants, positions, barriers, channels | A visible change, identifiable sound, or intelligible words | A wall hides the actor. A listener hears a crash and lacks an identity |
| Relationships | Individual people, households, roles, routines | A motive to notice, help, withhold, seek or contact | A friend has reason to ask and no opportunity to call |
| Knowledge | Observer, claim, subject, source and delivery | One claim with the specificity the source can support | “I declined the visit” omits what the human said |
| World consequences | Action, owned state, readers, alternate exits | A committed change to access, possessions, schedule or ending | An optional hangout closes while the route through Waterfall stays traversable |

```mermaid
flowchart TD
 A["Resolved act"] --> B["Direct witnesses"]
 A --> C["Changed world"]
 B --> D["Private memories"]
 C --> E["Expected person absent"]
 E --> F["Observer notices"]
 D --> G["Decision at next opportunity"]
 F --> G
 D --> H["A report is delivered"]
 H --> I["Listener's memory"]
 I --> G
 G --> J["Visible response or changed access"]
```

## Build the player-facing surface

| Surface | Author’s question | Valid observation | Visible response |
|---|---|---|---|
| Battle ACT | Did the intended recipient hear and understand the resolved action? | Papyrus heard an early insult. Froggit can respond to tone | A changed ACT opportunity, expression or subsequent invitation |
| Overworld talk | Who opens, who can leave, who else is within earshot? | A refusal delivered at the door | The door stays shut for this social visit. Movement returns |
| Passing or idle | What can a character notice without a conversation? | A visible limp, someone turning away, an empty regular seat | Make space, offer help, go looking, or continue waiting |
| Remote contact | Who initiates, is the recipient reachable, what exactly is said? | The speaker reports declining the invitation | Listener can raise that specific topic at a later meeting |
| Revisit | Which unresolved need survives room exit? | A previously declined visit, an undelivered item | A shorter acknowledgement or an actionable new offer |
| Offscreen | What appointment or task can mature without the human? | A named rendezvous passes without the expected person | An inquiry becomes available at a later contact |
| Group scene | Who owns the foreground and whose response can wait? | Two people witness the same help from different positions | One speaks. The other changes position or retains a later topic |

Write one ordinary path first. Change one fact and predict the first divergent beat. Continue past the line to where Frisk regains control. Add a return visit, an absent witness, and a relevant conflicting need. If two cases have the same motive, available action, and downstream writes, share an outcome and vary the performance only as needed.

## Scale by cost to the world

A flinch has one owner and ends in the beat. A changed repeat greeting needs a memory and an expiry. A closed visit needs a gate and downstream readers. An altered schedule needs a time or progression window and a catch-up rule. An ending needs a policy for incompatible outcomes and callers who can tell the player what happened. Choose the smallest consequence that delivers the scene’s promise. A quiet favor may justify putting a scarce item in the inventory. A spectacular confrontation may warrant only a retreat.

Test mixed signals. An injured human with a frightening expression may receive a healing item placed on the ground while the witness keeps their distance. Affection and fear can coexist. Vary who could see the injury, whether the witness has supplies, and whether a current emergency leaves them time to act. Each change should move a specific beat.
