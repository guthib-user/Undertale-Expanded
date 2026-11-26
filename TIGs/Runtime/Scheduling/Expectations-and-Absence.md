# Implement a missing-person event without running every NPC every frame

A schedule has an owner, expected participant, place, earliest/latest story milestone, allowed alternate arrangements, and who can notice failure. Start with one expectation that Undyne and Papyrus have reason to share. The current fixtures supply the resulting observations explicitly. The scheduler described here produces those observations from world events.

| State | Input | Writes and next state |
|---|---|---|
| Proposed | Both participants commit or an existing native routine is positively mapped | Register one schedule instance `due`, with a unique occurrence ID |
| Due | Credible attendance within the window | Mark `met`. Observer who was present may remember meeting |
| Due | Observer learns in time of an agreed change | Mark `rescheduled`. Create a new occurrence with its own window |
| Due | Closing milestone reached with expected participant absent and observer in position to notice | Mark `missed`. Emit `missed_meeting` to that observer |
| Due | Window closes while observer is unable to attend or observe | Mark `unobserved`. Create a possible inquiry only if later discovery has a source |
| Missed | Observer chooses to call and there is no answer | Append `unanswered_call`, tied to subject and contact attempt |
| Under inquiry | Credible later sighting or direct contact | Resolve or redirect; store the time the evidence describes |

Implement `advance(old_milestone, new_milestone)` over registered due occurrences sorted by closing milestone then occurrence ID. Process each crossed boundary once. A player jumping past the window still gets equivalent consequences. Moving backwards via LOAD restores the saved schedule generation; ordinary backtracking between rooms cannot rewind it. If rescheduling occurs during catch-up, enqueue the new occurrence only if its earliest valid point is after the change that created it. Bound same-tick work and report a content cycle instead of quietly dropping events.

Do not silently simulate presence from the fact that an NPC is alive. A detour, agreed cancellation or competing duty can generate the same initial observation as a tragedy. For offscreen events, author a minimal attendance resolver that can answer where the observer and participant were at this milestone. Persist the resulting occurrence. A future expansion can model finer motion while retaining the occurrence and observer interfaces.

## Acceptance fixture for Sol

Start at milestone 10 with a meeting due at 12. Advance to 15 by walking and by a region skip. In both paths Undyne should have one observation if present and Papyrus absent. Advance again to 16 and verify no duplicate. Repeat with Papyrus alive but delayed, Papyrus dead, meeting cancelled in advance, and Undyne reassigned. The first two give Undyne identical initial knowledge; the last two give her no missed-meeting inference. A call she actually makes can change her decision. Then inject an unrelated failed call and a sighting predating the window. Neither identifies Papyrus’s present location. Persist and restore between the missed meeting and attempted call.
