# Design and Creative Direction

Start with a question about the player’s experience. If Papyrus refuses to let Frisk in, what could the player have done differently? What does he still owe them? Who could find out? The design is ready for implementation when two authors can answer those questions from the same scene record.

| Work being authored | Read first | Deliver |
|---|---|---|
| A new ACT, conversation, or room interaction | [Interaction surface](World/Interactions/Interaction-Surface.md) | Perception, choice, mechanical consequence, ordinary control |
| A relationship or meaningful absence | [Relationship atlas](World/Relationships/Snowdin-and-Waterfall.md) | Directed relationship with a source and an opportunity |
| A local encounter or an exception | [Shared encounters](Cast/Encounters/Shared-Reactions.md) | Shared response family plus the smallest justified exception |
| A recurring actor or plot gate | [Recurring cast](Cast/Recurring/Authoring-Contract.md) | Character design, dependencies and a way out of the scene |
| A performance change | [Dialogue and staging](Performance/Scene/Beat-Sheets.md) | A timed beat with a visible return to ordinary play |
| A new gift, ally, early event, or ending | [World consequences](World/Progression/Consequences.md) | A change the player can test, a cost, and a downstream reader |
| Results from a session | [Playtest to branch](../TIGs/Content/Playtesting/From-Bookmark-to-Branch.md) | A replay, a competing explanation, and an authored decision |

The first three worked dossiers are [Papyrus](Cast/Recurring/Papyrus/Interaction-Design.md), [Undyne](Cast/Recurring/Undyne/Interaction-Design.md), and [Napstablook](Cast/Recurring/Napstablook/Interaction-Design.md). Their first playable opportunities differ. Papyrus can set a boundary at his own door. Undyne can investigate a friend’s absence with incomplete information. Napstablook can acknowledge someone who stayed for the music. One universal affection score would erase what makes those choices interesting.

Use [motive and repair](Cast/Recurring/Motive-and-Repair.md) to work out why a character can set a boundary yet still offer help. The [route and visible conduct guide](World/Progression/Routes-and-Visible-Conduct.md) covers interrupted destructive runs, and the [regional coverage table](Cast/Recurring/Regional-Coverage.md) names the first buildable scene for each remaining region.

## Authority and revision

The [creative rules](../Undertale_Creative_Rules.md) are the owner-maintained source of direction. The [original roadmap](../Undertale_Execution_Plan.md) describes the larger project. These guides elaborate the first implementation. A table entry marked **native** describes observed behavior in the supported build. **Canon** describes a documented event or relationship. **Inference** gives an interpretation with supporting evidence. **Proposal** gives the team a specific design to build and evaluate. **Lab** means the repository can replay the decision. **Compiled** means the game archive can be patched and reopened. A playtest must record what the player actually saw before upgrading either label to **played**.

When the owner changes a rule, date the change in the creative rules. Follow the rule to the relevant dossier, performance beat, native adapter, and regression case. Update the expected outcome before changing code. Example: permitting a later Papyrus visit changes repair and downstream eligibility. It does not give Undyne knowledge of a private apology. Record which existing save states should benefit. Keep discarded proposals in Git history so the current brief can be read straight through.

The early campaign also has dossiers for [Flowey](Cast/Recurring/Flowey/Interaction-Design.md), [Sans](Cast/Recurring/Sans/Interaction-Design.md) and [Toriel](Cast/Recurring/Toriel/Interaction-Design.md). Maintain directional recognition, private disclosures and future opportunities in the [campaign relationship register](../TIGs/Campaign/Opening-through-Snowdin/Execution/Relationships-and-Continuity.md). Record changes to the project’s hard rules in [creative rules](../Undertale_Creative_Rules.md) and link any affected scene IDs.
