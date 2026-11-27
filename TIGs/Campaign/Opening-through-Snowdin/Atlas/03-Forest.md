# Placement and event ledger · Forest

One entry per distinct placed object type per room, with multiplicity in parentheses. Event suffixes are the actual code entries on that object. Combine `gml_Object_`, object name, underscore and suffix. A parent supplies inherited events when the child lacks its own implementation. Doors and support objects are grouped at the foot of each room. Source placements alone do not establish that an instance survives Create, that a speaker can hear, or that the room can be entered on this visit. See the [handoff](../README.md) for conditional and later-only rooms.

## 44 · `room_tundra1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_ruins_reentrance` | — | Create_0 |
| `obj_readable_room2 ×2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorA ×3`.

Placement support: `obj_sur`, `obj_mainchara`, `obj_solidsmall ×9`, `obj_markerB`, `obj_markerA`, `obj_tundramusic`, `obj_markers`, `obj_solidlong ×3`, `obj_overworldcontroller`.

## 45 · `room_tundra2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_stick` | obj_readable | Create_0, Alarm_2, Alarm_0, Collision_989 |
| `obj_creeptree1 ×3` | — | Step_2, Step_1 |
| `obj_creeptree_stickbreak` | obj_creeptree1 | inherited / static |
| `obj_darksanstrigger` | — | Create_0, Collision_1576 |
| `obj_convenientlamp` | obj_readable | Create_0, Alarm_0, Step_1, Collision_1576 |
| `obj_fakesanstrigger` | — | Create_0, Step_0, Collision_1576 |
| `obj_tundramusicspecial1` | obj_musicobjectparent | Create_0, Alarm_0, Other_5 |
| `obj_tundragatebar ×4` | — | Create_0 |
| `obj_sanscheckpoint` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×3`, `obj_doorA ×3`.

Placement support: `obj_solidlongleft`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_solidsmall ×17`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 46 · `room_tundra3`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_sansbox` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_encounterer_tundra1` | obj_encountererparent | Create_0, Step_0 |

Transitions: `obj_doorC ×3`, `obj_doorB ×3`, `obj_doorA ×3`.

Placement support: `obj_sul ×6`, `obj_sur`, `obj_mainchara`, `obj_solidsmall ×19`, `obj_sdr ×3`, `obj_markerA`, `obj_markerD`, `obj_markerB`, `obj_tundramusic`, `obj_sdl ×3`, `obj_solidlong`, `obj_overworldcontroller`.

## 47 · `room_tundra3A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_waterdivot_test ×12` | — | Create_0, Step_0 |
| `obj_ladiesfishingrod` | obj_readablesolid | Create_0, Alarm_0 |

Transitions: `obj_doorB ×3`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×2`, `obj_markerA`, `obj_sdr ×3`, `obj_solidlong`, `obj_overworldcontroller`.

## 48 · `room_tundra4`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papyrus1` | — | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_0, Collision_1576 |
| `obj_encounterer_tundra1` | obj_encountererparent | Create_0, Step_0 |
| `obj_papcheckpoint` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_snowdrakenpc` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_otherphonecall` | — | Create_0, Alarm_4, Step_0, Collision_1576 |

Transitions: `obj_doorD ×5`, `obj_doorA ×6`.

Placement support: `obj_sul ×4`, `obj_sur ×5`, `obj_mainchara`, `obj_markerC`, `obj_markerB`, `obj_tundramusic`, `obj_solidsmall ×40`, `obj_sdr ×2`, `obj_sdl ×2`, `obj_solidwide ×6`, `obj_overworldcontroller`.

## 49 · `room_tundra5`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogehouse` | — | Create_0 |
| `obj_dogehouseback` | — | Create_0 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_dogtreat` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_dogetrigger1` | — | Create_0, Alarm_0, Step_0, Collision_1576, Draw_0 |
| `obj_dogringbell` | obj_interactable | Create_0, Alarm_5, Alarm_0, Step_0, Draw_0 |

Transitions: `obj_doorB ×3`, `obj_doorA ×3`.

Placement support: `obj_sul`, `obj_sur`, `obj_mainchara`, `obj_solidsmall ×17`, `obj_markerA`, `obj_markerB`, `obj_solidlong`, `obj_solidwide ×8`, `obj_overworldcontroller`.

## 50 · `room_tundra6`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_iceevent ×44` | obj_doorparent | Create_0, Alarm_0, Other_19 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sans_room` | obj_readablesolid | Create_0, Alarm_4, Alarm_0, Step_1 |
| `obj_encounterer_tundra1` | obj_encountererparent | Create_0, Step_0 |

Transitions: `obj_doorB ×3`, `obj_doorA ×2`, `obj_doorC ×3`.

Placement support: `obj_solidtall_2 ×2`, `obj_sul ×5`, `obj_sur ×3`, `obj_mainchara`, `obj_solidsmall ×15`, `obj_markerA`, `obj_markerB`, `obj_markerD`, `obj_sdr ×2`, `obj_solidlong`, `obj_solidwide ×5`, `obj_overworldcontroller`.

## 51 · `room_tundra6A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_nicesnowman` | obj_readablesolid | Create_0, Alarm_0, Step_2 |

Transitions: `obj_doorB ×3`.

Placement support: `obj_sul ×2`, `obj_sur ×2`, `obj_mainchara`, `obj_markerA`, `obj_sdl ×2`, `obj_sdr ×2`, `obj_solidsmall ×12`, `obj_solidlong`, `obj_overworldcontroller`.

## 52 · `room_tundra7`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papyrus2` | — | Create_0, Alarm_4, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_0, Collision_1576 |
| `obj_shockblock` | — | Create_0, Alarm_0, Step_0, Collision_1576 |

Transitions: `obj_doorD ×3`, `obj_doorA ×3`.

Placement support: `obj_sur ×2`, `obj_mainchara`, `obj_markerC`, `obj_markerB`, `obj_sdr ×2`, `obj_solidsmall ×5`, `obj_solidlong ×2`, `obj_solidwide ×14`, `obj_overworldcontroller`.

## 53 · `room_tundra8`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_golfhole` | — | Step_0 |
| `obj_rollsnowgen` | — | Create_0, Alarm_0 |
| `obj_golfedge ×75` | — | inherited / static |
| `obj_iceeventx4 ×4` | obj_iceevent | Create_0 |
| `obj_nicecreamguy` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sans_room` | obj_readablesolid | Create_0, Alarm_4, Alarm_0, Step_1 |
| `obj_singletree ×2` | obj_solidsmall | Other_4 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_chilldrakenpc` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×3`, `obj_doorA ×3`, `obj_doorC ×3`.

Placement support: `obj_solidtall`, `obj_sul ×9`, `obj_sur ×6`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_snowdecahedron`, `obj_markerD`, `obj_solidsmall ×42`, `obj_sdl ×11`, `obj_sdr ×10`, `obj_solidlong ×3`, `obj_solidwide ×13`, `obj_overworldcontroller`.

## 54 · `room_tundra8A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogehouseback ×2` | — | Create_0 |
| `obj_dogehouse ×2` | — | Create_0 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×3`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_markerA`, `obj_solidsmall ×6`, `obj_sdr`, `obj_sdl`, `obj_solidwide ×6`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 55 · `room_tundra9`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papyrus3` | — | Create_0, Alarm_4, Alarm_2, Alarm_1, Alarm_0, Step_0, Collision_1576 |
| `obj_crossword` | obj_readablesolid | Create_0, Alarm_1, Alarm_0, Step_0, Draw_0 |

Transitions: `obj_doorA ×3`, `obj_doorD ×3`.

Placement support: `obj_sur`, `obj_sul`, `obj_mainchara`, `obj_markerB`, `obj_markerC`, `obj_sdr`, `obj_sdl`, `obj_solidwide ×6`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 56 · `room_tundra_spaghetti`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_mousehole` | obj_interactable | Create_0, Step_0 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_spaghetti` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_microwave` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_spagnot` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_trophy_awarder` | — | Step_0 |

Transitions: `obj_doorA ×3`, `obj_doorB ×3`.

Placement support: `obj_mainchara`, `obj_tundramusic`, `obj_markerB`, `obj_markerA`, `obj_solidsmall ×14`, `obj_sdr ×2`, `obj_sdl ×2`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 57 · `room_tundra_snowpuzz`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×3` | — | Create_0, Step_0 |
| `obj_snowfloor ×16` | — | Create_0, Draw_0 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_readable_room1 ×4` | obj_readable | Create_0, Alarm_0 |
| `obj_forcedright` | — | Create_0, Alarm_2, Alarm_0, Step_0, Collision_1576 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_encounterer_jerry` | obj_encountererparent | Create_0, Step_0 |
| `obj_singletree ×6` | obj_solidsmall | Other_4 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_icecap_npcg` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×3`, `obj_doorA ×4`.

Placement support: `obj_sur ×8`, `obj_sul ×7`, `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×75`, `obj_tundramusic`, `obj_markerB`, `obj_markerA`, `obj_sdl ×6`, `obj_sdr ×9`, `obj_solidlong`, `obj_overworldcontroller`.

## 58 · `room_tundra_xoxosmall`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_xoxo ×2` | — | Create_0, Alarm_0, Step_0 |
| `obj_xoxocontroller1` | — | Create_0, Alarm_2, Step_2, Collision_1576 |
| `obj_spikes_room ×3` | — | Create_0, Step_0 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_papyrus6` | — | Create_0, Alarm_4, Alarm_1, Step_0, Collision_1576 |

Transitions: `obj_doorB ×4`, `obj_doorA ×3`.

Placement support: `obj_solidtall`, `obj_sur ×3`, `obj_mainchara`, `obj_solidsmall ×16`, `obj_markerA`, `obj_markerB`, `obj_sdl ×2`, `obj_sdr ×2`, `obj_solidlong`, `obj_solidwide ×11`, `obj_overworldcontroller`.

## 59 · `room_tundra_xoxopuzz`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×8` | — | Create_0, Step_0 |
| `obj_xoxo ×15` | — | Create_0, Alarm_0, Step_0 |
| `obj_xoxocontroller1` | — | Create_0, Alarm_2, Step_2, Collision_1576 |
| `obj_papyrus5` | — | Create_0, Alarm_4, Alarm_2, Alarm_1, Step_2, Step_0, Collision_1576 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_readable_room5` | obj_readable | Create_0, Alarm_0 |
| `obj_chilldrakenpc` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×3`, `obj_doorA ×2`.

Placement support: `obj_sur ×6`, `obj_sul ×5`, `obj_mainchara`, `obj_solidsmall ×29`, `obj_markerA`, `obj_markerB`, `obj_solidthin ×11`, `obj_sdl ×3`, `obj_sdr ×4`, `obj_solidlong ×2`, `obj_solidwide ×6`, `obj_overworldcontroller`.

## 60 · `room_tundra_randoblock`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_specialtile ×48` | — | Create_0, Alarm_0, Draw_0 |
| `obj_papyrus4` | — | Create_0, Alarm_4, Alarm_2, Alarm_1, Alarm_0, Step_0, Collision_1576 |
| `obj_switch` | obj_readablesolid | Create_0, Alarm_0 |

Transitions: `obj_doorA ×3`, `obj_doorB ×2`.

Placement support: `obj_mainchara`, `obj_markerB`, `obj_markerA`, `obj_solidsmall ×13`, `obj_sdr ×2`, `obj_solidwide`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 61 · `room_tundra_lesserdog`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogpillarparent` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_dogneckparent` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_dogneck2` | obj_dogneckparent | inherited / static |
| `obj_dogpillar2` | obj_dogpillarparent | inherited / static |
| `obj_dogpillar3` | obj_dogpillarparent | inherited / static |
| `obj_dogneck3` | obj_dogneckparent | inherited / static |
| `obj_dogpillar4` | obj_dogpillarparent | inherited / static |
| `obj_dogneck4` | obj_dogneckparent | inherited / static |
| `obj_dogpillar5` | obj_dogpillarparent | inherited / static |
| `obj_dogneck5` | obj_dogneckparent | inherited / static |
| `obj_dogroom_npc` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_dogehouse` | — | Create_0 |
| `obj_dogehouseback` | — | Create_0 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3 ×3` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×3`, `obj_doorC ×3`.

Placement support: `obj_solidtall_2`, `obj_mainchara`, `obj_solidsmall ×12`, `obj_markerA`, `obj_markerD`, `obj_tundramusic`, `obj_sdl`, `obj_sdr`, `obj_solidlong ×2`, `obj_solidwide ×8`, `obj_overworldcontroller`.

## 62 · `room_tundra_icehole`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_sanssnowman` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_papyrussnowman` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_falltransition` | — | Create_0, Alarm_4, Alarm_3, Step_0 |
| `obj_icecap_npcb` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorA ×2`.

Placement support: `obj_solidtall ×2`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`, `obj_tundramusic`.

## 63 · `room_tundra_iceentrance`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_xoxo ×12` | — | Create_0, Alarm_0, Step_0 |
| `obj_xoxocontroller1` | — | Create_0, Alarm_2, Step_2, Collision_1576 |
| `obj_iceevent ×130` | obj_doorparent | Create_0, Alarm_0, Other_19 |
| `obj_superdrophole ×56` | — | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Collision_1576 |
| `obj_specialdrophole` | obj_superdrophole | Step_0 |

Transitions: `obj_doorB ×2`, `obj_doorD ×3`, `obj_doorC ×3`, `obj_doorA ×2`, `obj_door_ruins13 ×3`.

Placement support: `obj_sul ×2`, `obj_solidtall_2 ×6`, `obj_solidtall ×3`, `obj_mainchara`, `obj_markerA`, `obj_markerC`, `obj_sdl ×3`, `obj_markerB`, `obj_solidsmall`, `obj_markerX`, `obj_solidwide ×15`, `obj_overworldcontroller`, `obj_tundramusic`.

## 64 · `room_tundra_iceexit_new`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_sans_room` | obj_readablesolid | Create_0, Alarm_4, Alarm_0, Step_1 |
| `obj_doublesans` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_encoutnerer_gyftrot` | obj_encountererparent | Create_0, Step_0 |
| `obj_falltransition` | — | Create_0, Alarm_4, Alarm_3, Step_0 |
| `obj_gyftrotnpc` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_icecavewall ×3` | — | Create_0, Alarm_0, Draw_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall`, `obj_sur`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_markerA ×2`, `obj_solidsmall ×3`, `obj_sdr`, `obj_tundramusic`, `obj_sdl ×3`, `obj_markerB`, `obj_solidlong`, `obj_solidwide ×14`, `obj_overworldcontroller`.

Creation code: `gml_RoomCC_room_tundra_iceexit_new_6077_Create`.

## 65 · `room_tundra_iceexit`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_tinybghouse` | — | Create_0, Alarm_2, Alarm_1, Alarm_0, Step_0 |

Transitions: `obj_doorB ×2`, `obj_doorXmusicfade ×2`.

Placement support: `obj_mainchara`, `obj_markerA`, `obj_tundramusic`, `obj_markerX`, `obj_sdl`, `obj_solidsmall`, `obj_solidwide ×10`, `obj_overworldcontroller`.

## 66 · `room_tundra_poffzone`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogpoff` | — | Create_0, Step_0, Other_7 |
| `obj_pofftrigger` | — | Create_0, Alarm_4, Step_0, Collision_1576 |
| `obj_smalldoghouse` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_snowpoff ×8` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_icecap_npcr` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorA ×2`, `obj_door_ruins13 ×3`.

Placement support: `obj_sur`, `obj_mainchara`, `obj_markerB`, `obj_sdr`, `obj_sdl`, `obj_solidsmall ×17`, `obj_backgrounder_tundra`, `obj_markerX`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 67 · `room_tundra_dangerbridge`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papyrus7` | — | Create_0, Alarm_4, Alarm_0, Step_0, Collision_1576 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_encounterer_jerry` | obj_encountererparent | Create_0, Step_0 |

Transitions: `obj_doorB ×2`, `obj_doorAmusicfade ×2`.

Placement support: `obj_sul ×3`, `obj_mainchara`, `obj_solidsmall ×30`, `obj_markerA`, `obj_markerB`, `obj_sdr ×2`, `obj_backgrounder_tundra`, `obj_sdl`, `obj_tundramusic`, `obj_solidwide ×36`, `obj_overworldcontroller`.
