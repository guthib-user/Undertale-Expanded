# Playing the opening through Snowdin

The chapter build starts at Undertale's normal title screen. The Steam Linux 1.08 runner loads a patched game archive directly. English play uses authored dialogue, the original input controls and the normal save points. A player needs their own game. The runtime uses no model, account, subscription or network API.

## Start the local copy

From the repository on the build machine, run this in a graphical desktop terminal.

```sh
./build/Undertale-Expanded-Snowdin/Play.sh
```

The launcher mounts the copied game read-only and gives the runner a writable home under the copy's `profile/` directory. Continue, save, exit and relaunch through the same script to use that timeline. For a second independent run, use a fresh directory as shown below. The native title and introductory sequence look familiar by design.

```sh
UE_PLAYTEST_PROFILE="$PWD/build/snowdin-second-run" ./build/Undertale-Expanded-Snowdin/Play.sh
```

## Speak to someone

Face a character and press confirm. **Ask** opens two subjects. Finish the personal answer, choose **More**, and ask it again for a follow-up. The practical subject is always available. Choose the regular action to use the character's native dialogue, shop, puzzle or service. For an easy check, ask Grillby about the counter twice or ask the innkeeper about her beds before booking. [Conversation inventory and playtest checks](Overworld-Conversations.md)

## Continue a run that spared Papyrus in the fog

Fully exit the running game, relaunch the same copy and choose **Continue**. On an English save with the open-arms Papyrus battle recorded, Papyrus alive and his number unlocked, stand outside a menu at the grass save point (room 86) or on the approach before the first spear chase (room 91). The phone rings after 24 free game steps. This also works with a save made by the previous playtest. A fresh run can see the new fog farewell without his number.

| Where | Input | Consequence |
|---|---|---|
| Papyrus calls in Waterfall | **Answer → Tell him → Send word** | He remembers your decision in the fog. You can tell him about the posts you passed. With permission, he leaves a message for Undyne. At the next eligible chase reveal you hear her dispatch a patrol. The first spear volley starts 30 steps later while she listens. Subsequent volleys use native timing. |
| Same call | **Let it ring**, **Stay quiet**, or **Keep private** | Ringing out ends this call. Silence gives Papyrus no report. Keeping it private lets him recall what you told him while Undyne pursues on her regular timing. |
| Bridge out of the Ruins tutorial | Read Toriel's phone handoff and choose **Stay a bit** or **I'm ready** | Toriel answers in person. Later, when she shows you your bedroom, she remembers which answer she heard. |
| Sans on his shift, Papyrus in person or by phone, four Grillby's patrons, the library desk, and Monster Kid | Choose **Talk** or **Ask** when the character is available. Ask opens two contextual subjects. | The native talk remains available. Sans can notice a visibly injured player. Kid can keep your confidence. The librarians and bar patrons remember their own conversations. Native special scenes, unavailable phones and higher-priority existing choices still take precedence. |
| Ordinary battles in the Ruins and Snowdin | Defeat a monster, then meet another in the **same room**. Try three kills in one room and let Chilldrake speak. | The opening status notices stirred dust. Chilldrake can ask you not to hurt them. An injured Chilldrake or Whimsun with evidence of earlier violence can leave after the attack without paying kill rewards. Another room has its own history. Old saves retain known world facts, with no invented trail of dust. |
| Snowdin patrol | Kill Doggo before meeting the married pair. In the pair fight, kill one, attempt **Spare**, then try **Spare** again the following turn. | They call for the missing sentry. A bereaved partner objects, then asks for a way through. Let the survivor go and their seat at Grillby's is occupied, with an empty chair for their partner. Killing both leaves both seats empty. |
| Echo Flower at the save point after the first chase (room 94) | **Listen** to hear what's already there. **Speak** and pick a phrase. Later, talk to that flower again. | Only this flower repeats your words. A second recording replaces the first once you finish speaking. |
| Waterfall walk with Monster Kid | If you told Kid you were afraid, listen for the quieter greeting. Otherwise read through Kid's remarks and choose how to walk together. | Kid follows through on their promise, or responds to your request to slow down or keep up. |

The [route dialogue](../../../patch/route/dialogue.tsv), [route flag sheet](../../Campaign/Opening-through-Snowdin/Flags/Route-Flag-Sheet.tsv) and [native event bindings](../../../tools/route_reactions.py) document the implemented paths. Save files keep the original chapter trailer. Room evidence has three saturating boolean keys per site. During battle a single opponent tracks the highest fear response spoken, a pending departure, or the turn and HP at which it received a mercy offer. Temporary writer and battle fields expire with their owning instances.

## Other things you can try

| Place | Player action | Difference to look for |
|---|---|---|
| Flowey's first encounter | On a fresh opening, dodge the first wave, read his response, and dodge again. | Let the second outburst finish. Flowey gets an extra reply in his existing bubble. Confirm it to continue. Getting hit follows the native attack. |
| Ruins dummy and Home | TALK to the dummy and finish the exchange. Reach Toriel at Home. | At 3 HP or lower she offers her hand. At 4 HP or higher she remembers the introduction. A run with another dummy outcome has the ordinary greeting. Later she can recall seeing the injury without assigning blame. |
| Ruins cheese and spiders | Inspect the cheese twice. At the bake sale, finish a successful purchase, then choose **Wait** at the small web. | The second inspection gets another observation. A courier takes a folded receipt once. Declining, being broke or having a full bag gives the spiders no purchase to report. |
| Ruins flower bed and Sans's first station | After sparing Toriel, walk back to the start and speak to her on the flowers twice before leaving. At the blue-stop-sign station, talk to Sans again and choose to tell him the joke. | Frisk carries the joke between two people who know each other's voices. Sans can supply a reply for a future visit. The game still closes the Ruins door. |
| Snowman and Nice Cream stand | Show the Snowman a piece you are carrying. At the stand, buy a Nice Cream for 15G, finish the receipt, then hand back the wrapper. Return with positive HP at or below one third of maximum and choose **Lean**. | The vendor reserves a free Nice Cream. Take it on a later talk. A full bag keeps the reservation open. An available slot receives item 17 once with no gold deduction. The ordinary shop remains available. |
| Papyrus battle and house | INSULT through separate resolved ACTs. Read his warning. Spare him. If the third jab landed, speak to him at the house. If only the warning landed, choose **Insult** at his doorstep. | He closes the visit. You can still say hello or apologize. The apology changes his answer and expression. It leaves the invitation closed. Choosing **Drop it** after the warning starts the native invitation instead. |
| Papyrus's family | After he refuses, walk from the main street into Grillby's during ordinary occupancy, then return and knock. Compare with only going east from the street. | At the house a plate clinks, and you can ask Sans about it. He knows Papyrus canceled the visit. The eastward trip is a separate private contact with Flowey and cannot supply Sans's answer. |
| Town children | Hear Monster Kid's striped-shirt conversation and invite them on a return talk. Walk east into the slime family's street. Talk to the daughter twice and let her pick the game. Try the same choice without inviting Kid. | The daughter gets her turn either way. A nearby father and visiting Kid can answer independently. Kid's later bridge line needs Kid's own witness receipt. |
| Multi-monster battles | Repeat a qualifying ACT on the same opponent, then compare with acting on a different opponent of the same species. In a mixed encounter, compare a lethal hit on Jerry with one on another monster. | ACT memory belongs to one battle instance. A survivor can watch an empty spot. Jerry gets a distinct response. In the married dogs' fight the surviving spouse can receive a different line when their native solitary response plays. Selecting a battle command remains available during status text. |
| A route-adjacent Sans | Return to the first station during Sans's shift with earlier qualifying regional violence. Choose **Look** and hold still facing him. Try moving or turning away. | After 24 uninterrupted game steps with mutual sight, Sans comments on the stare. He answers differently on a repeat. He can only respond while present. |
| Fog and Waterfall | Visit the town and optional side rooms before taking the east exit from the fog. | The arrival closes the original chapter dispatcher. The route conversations and room-specific battle evidence have explicit readers across that boundary. |

## How this build implements the catalogue

The [English catalogue](../../Campaign/Opening-through-Snowdin/Dialogue/English.tsv), [page bindings](../../Campaign/Opening-through-Snowdin/Bindings/Hooks.tsv) and [flag sheet](../../Campaign/Opening-through-Snowdin/Flags/Mod-Flag-Sheet.tsv) are build inputs. The builder checks its page selectors, resolves priority against the actual native message, and generates the GML dispatch and English pages. [Chapter patch sources](../../../patch/snowdin/) supply owner checks, special scene transitions and native transactions.

- **115 foreground rows** comprise 113 emitted by the chapter dispatcher and the two previously verified Toriel lines. Five other catalogue entries, D070, D078, D079, D098 and D099, describe private exchanges. The run resolves their participant-specific knowledge and subsequent decisions. Frisk hears none of their private dialogue.
- **126 native page bindings** include evidence sources as well as response opportunities. A discarded text lookup cannot teach anyone anything. When two native assignments write the same slot, only the text retained by the constructed writer can deliver a receipt. Finishing the final authored page commits its effects. The real inventory insertion commits the gift immediately.
- **Target and save ownership** differ. A Froggit's ACT memory disappears with that individual encounter instance. Flowey's tutorial observation belongs to that tutorial actor. His separate Ruins-history branch requires the native mixed Toriel history. Run facts serialize by stable key alongside the original save. A missing or invalid chapter section supplies no chapter facts. Both ordinary and temporary native slots use the same writer.
- **Battle presentation** uses the native battle bubble or narration box. Timed bubbles for Loox, Migosp and the dog spouses can schedule one line for the following battle status. This keeps the attack clock intact. Turn status prioritizes a partner's death over a repeat remark and deduplicates survivors of the same loss. Flowey's second opening dodge explicitly holds his own next alarm while the player reads.
- **Presentation choices in this pass** use native fonts, voice sounds, music and portraits. Papyrus's refusal and apology switch his existing expressions. The vendor's visible gesture and the daughter's invitation use text beats. The daughter's invitation is spoken in place, and the plate clink is described in text. A staged walking animation, dedicated ceramic sound, additional score changes and later-region payoffs remain future production work.

## Build from another owned installation

Use Python 3.11 or newer, GJS or Node.js, UndertaleModTool CLI 0.9.2.0 and the supported Linux Steam archive. The launcher uses Bash, bubblewrap, a graphical X11/Xwayland session, and the runner's i386 libraries. Steam's legacy runtime supplies the two OpenSSL 1.0 libraries. Supply their directory with `--runtime-libs` if it lives elsewhere. The builder refuses an existing destination and checks the source hash before compiling.

```sh
python3 tools/build_snowdin.py /path/to/UndertaleModCli \
  "$HOME/.local/share/Steam/steamapps/common/Undertale" \
  build/Undertale-Expanded-Snowdin
```

The builder first compiles the Toriel patch, applies the chapter changes, reopens the candidate archive, compares native controls, and replays the round-tripped helper code before installing the copy. To repeat verification on an existing copy, use the commands below.

```sh
python3 tests/verify_snowdin.py --cli /path/to/UndertaleModCli \
  --archive build/Undertale-Expanded-Snowdin/game/assets/game.unx
bash tests/verify_playtest_launcher.sh
python3 TIGs/Campaign/Opening-through-Snowdin/verify_spec.py
python3 -m unittest discover -s tests -v
```

## Route update verification · 28 November 2026

The builder compiled or modified 95 entries after the original Toriel patch, then reopened and decompiled them. The rehearsal passed 420 assertions covering the prior chapter and the new conversations, checkpoint migration, privacy, room-local danger, surviving spouse, flight, overwritten echo and Flowey's final input. The behavior tests use simulated engine primitives. Text layout, portraits, real input timing and a complete graphical route playthrough still need an in-game pass.

## Previous build verification · 28 November 2026

| Check | Result |
|---|---|
| Clean source archive | SHA-256 `cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334` before and after |
| Private chapter archive | SHA-256 `3e6f921995d111cc1ef18fa64807eee2fe5b98f53975a70ca7fbdbe763b23ac8` |
| Native registration and compilation | 49 chapter scripts/handlers compiled or edited after the Toriel patch, 22 new callable scripts resolved in the final archive |
| Off-engine behavior | 293 assertions. Covers catalogue selection and page text, both inventory outcomes, full-page delivery, separate targets, spouse/Jerry exceptions, witnesses, mutual gaze, save round trip, and rejection of truncated or duplicate keys. New helper bodies are decompiled from the actual archive. Scene entry snippets and simulated engine primitives run in the harness. |
| Existing checks | 16 project unit tests passed. The catalogue validator checked 159 specified hooks, 127 flag definitions and 120 dialogue rows. The standalone Toriel verifier passed. |
| Launch isolation | A stand-in executable ran through the actual launcher and wrote into the isolated profile. All directly required i386 libraries were located on the build machine. |
| Graphical playthrough | Pending. The build session could not connect to the desktop display. Runner startup, text fit, portraits, sound, controls, battle timing and walking the entire route remain unobserved on screen. |

The first desktop acceptance pass should establish title → fresh name → opening Flowey → dummy → save → quit/reload before testing town. The interrupted Flowey outburst, Papyrus's return to movement, the gift with a full bag, and the eastward chapter boundary are the highest-value follow-up cases.
