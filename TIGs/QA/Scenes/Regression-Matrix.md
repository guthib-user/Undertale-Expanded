# Regression matrix for the first social slices

Run the offline checks from a clean checkout. Python 3.11+ is the tested baseline. The first command includes the original six interactive histories and the authored catalogue. The gift demo also exercises an actual state change. Unit tests cover invariants whose failure can be masked by a sensible-looking line.

```sh
python3 undertale_reaction_lab.py --check
python3 undertale_reaction_lab.py --social
python3 gift_scene.py
python3 -m unittest discover -s tests -v
```

| Test pair | Change exactly this | Expected divergence | Evidence level |
|---|---|---|---|
| Busy insult / heard jab | Whether Papyrus received the ACT | Only the latter enables a clarification | Legacy lab; native heard branch traced |
| Back off / deliberately persist | Choice after clarification | Ordinary visit / refused visit; Papyrus survives both | Lab |
| Private / reported | Add one delivery after valid contact | Undyne’s question changes; she cannot quote the insult | Lab |
| Wrong subject / right subject | Refer both absence observations to Papyrus | Search only when both refer to him | Lab plus negative unit test |
| Concern alone / corroborated concern | Add a missed appointment to an unanswered call | Duty / search | Lab |
| Ordinary monster A / B / relative | Change identity, then add recognition | Same retreat for strangers; purposeful help for family | Lab |
| See / hear / neither | Open and close directed ports to a neighboring zone | Offer seat / ask about an unidentified sound / carry on | Lab |
| Hurt / hurt and frightening | Add visible expression with common subject | Offer aid while keeping distance only on the latter | Lab |
| Favor known / no favor | Add earlier observed return of a borrowed tool | Offer healing item / ordinary aid | Lab |
| Full / space / retry | Free one slot after failed acceptance, then accept again | Donor retains item while full; exactly one grant after space | Gift lab |
| Floor early / stayed | Get up before or after native ambient sequence starts | Two different farewells on English | Model and native compilation; in-game playtest pending |
| Same news twice | Return a claim to its source by relay | One origin. No apparent corroboration by echo | Unit test |

## Native gates before tagging a release

| Setup | Action and next observation | Fail the build if |
|---|---|---|
| Eligible ordinary and flirted Papyrus saves | Enter hosted visit and finish normally | New social system erases a native variation |
| Refusal just delivered | Walk, use menu, talk again, leave, return, attempt other entrance | Frisk is pulled through the door, becomes trapped, or refused date starts elsewhere |
| Waterfall eligibility boundary | Vary flag 88 from 3 to 4 on legitimate matching progression | Presence accidentally implies hangout eligibility |
| Informed and uninformed saves | Meet Undyne, then approach her house and later call location | Private data leaks or a social aside advances the letter |
| Napstablook eligible home | Early/stayed EN, stayed JA, mute, fast advance, exit/reenter | Text corrupts, movement fails, music leaks, or an untranslated branch replaces native JA |
| Gift offer open and collected | Reload before/after acceptance; retry with duplicates in bag | Item is duplicated or lost, stock and receipt disagree |
| Pacifist-compatible, ordinary Neutral, interrupted destructive route | Repeat encounter with actor present/absent | New branch resurrects someone, fabricates spectators, or strands progression |
| Save immediately before reported news | LOAD and take different path | Knowledge or a pending response survives beyond its timeline |

For every native row record clean archive digest, patch commit, language, route/setup, scene, exact input, expected/actual result and the first divergent frame or controller state. Keep private game data local. Report result as played only for the setups actually completed. When one fails, rerun the same setup on a clean private archive. A vanilla failure means the setup or expectation needs correction. A patched-only failure belongs to the adapter, not the storyteller.
