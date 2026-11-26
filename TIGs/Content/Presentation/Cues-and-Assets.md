# Implement a performance cue without stealing scene control

Start from the [beat sheet](../../../DCD/Performance/Scene/Beat-Sheets.md). Convert one winning rule into named presentation needs: which actor turns, intended expression, line slot, voice, music policy, visible duration and exit owner. Inspect the original room controller for existing text objects, faces, sound handles, alarms and movement locks. Record which ones the native scene owns before adding your own.

| Resource | Preferred binding | Failure and fallback |
|---|---|---|
| Portrait or actor pose | Existing verified resource plus frame/facing mapping | Missing variant uses an approved neutral pose and an intentional pause. Track whether readers understood the beat |
| Text, speed, voice | Existing writer and speaker setup, new text only in the owned slot | Missing localization uses native localized exchange; check every supported language and control token |
| Movement | Native scene controller with named positions and one release | Interrupted exit releases only this scene’s lock and restores collision |
| SFX | One-shot at the gesture that produces it, deduplicated per beat | Suppress on repeat frame; confirm visual cue also communicates the event |
| Score or ambience | Existing room music owner with explicit retain, duck, fade or resume | Preserve original track/volume on early exit. Avoid two controllers fighting a fade |
| Bespoke art | Original asset in a mod namespace with dimensions, pivot, frames, timing and transparent edge spec | Play the existing fallback until an art review and native import pass |

## Worked example: the quiet farewell

At the departure branch store whether the floor transition has begun. At the existing farewell slot select the new line only for the tested language and qualifying observation. Use the normal writer, actor animation and score. Let the original state machine release Frisk. Regression-test the next track and input at the door, not just the new text. No art request is needed for this variant. If readers miss the emotional shift, first check the timing of the line against the end of the fade.

## Request a new asset during development

Record the scene and cue IDs, a before/after frame reference kept privately, the emotional action the player must perceive, what existing resources fail to communicate and the desired fallback. For a Papyrus guarded expression, a useful request names the head angle, whether the smile is held, the textbox scale, how many frames are needed and the point at which the ordinary expression returns. “Make him sad” supplies none of these.

For delivery, validate against a local copy of the asset at native scale and palette, inspect transparent borders and anchor stability, then import into a fresh private archive. Reopen the result and compare the asset dimensions, frame order and origin. Confirm the speaker identity survives at game resolution without a textual explanation. Publish original additions or build instructions and stable resource names. Do not commit original game atlases.

For large multilingual catalogues move authored strings into keyed locale data. Bind each key to a speaker, occasion, line slots, control-token policy and fallback. A translation reviewer needs the preceding/following beats and permitted knowledge. Test substitutions, overflow, fast advance, mute, held interaction and immediate scene exit. Never invent a localized asset or translation simply to satisfy a coverage count.
