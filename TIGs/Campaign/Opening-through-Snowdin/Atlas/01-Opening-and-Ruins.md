# Placement and event ledger · Opening and Ruins

One entry per distinct placed object type per room, with multiplicity in parentheses. Event suffixes are the actual code entries on that object. Combine `gml_Object_`, object name, underscore and suffix. A parent supplies inherited events when the child lacks its own implementation. Doors and support objects are grouped at the foot of each room. Source placements alone do not establish that an instance survives Create, that a speaker can hear, or that the room can be entered on this visit. See the [handoff](../README.md) for conditional and later-only rooms.

## 0 · `room_start`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_time` | — | Create_0, Step_2, Step_1, Other_72, Other_70, Other_4, Other_2, Draw_77, Draw_76, Draw_75, Draw_64, KeyPress_114, KeyPress_75 |

Placement support: `obj_screen`.

## 1 · `room_introstory`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_introimage` | — | Create_0, Alarm_2, Alarm_1, Alarm_0, Step_1, Step_0 |

Placement support: `obj_unfader ×2`.

## 2 · `room_introimage`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_titleimage` | — | Create_0, Alarm_1, Alarm_0, Step_0, Draw_0, KeyPress_27 |

## 3 · `room_intromenu`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_intromenu` | — | Create_0, Step_0, Draw_0, KeyPress_27 |

## 4 · `room_area1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_flowers1` | obj_readable | Create_0, Alarm_0 |
| `obj_torinteractable7` | obj_readablesolid | Create_0, Alarm_0, Step_1, Other_4 |

Transitions: `obj_doorA`.

Placement support: `obj_solidtall ×2`, `obj_sur ×2`, `obj_sul`, `obj_mainchara`, `obj_solidsmall ×6`, `obj_sdr ×2`, `obj_sdl ×3`, `obj_markerB`, `obj_solidlong ×4`, `obj_overworldcontroller`, `obj_unfader`.

## 5 · `room_area1_2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_floweytrigger` | — | Create_0, Alarm_4, Alarm_3, Alarm_2, Alarm_0, Step_0, Collision_1576 |
| `obj_floweytalker1` | — | Create_0, Alarm_1, Alarm_0, Step_0, Other_7 |
| `obj_npc_marker ×2` | — | inherited / static |

Transitions: `obj_doorB ×4`, `obj_doorAmusicfade ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×26`, `obj_markerA`, `obj_markerB`, `obj_solidlong`, `obj_overworldcontroller`.

## 6 · `room_ruins1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_toroverworld2` | obj_toroverworld1 | Create_0, Alarm_5, Step_0, Collision_879 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_doorBmusicfade ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall ×2`, `obj_sur ×3`, `obj_sul ×3`, `obj_solidtall_2 ×10`, `obj_mainchara`, `obj_solidsmall ×20`, `obj_sdr ×4`, `obj_sdl ×4`, `obj_ruinsmusic`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×3`, `obj_overworldcontroller`.

## 7 · `room_ruins2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_floorswitch1 ×6` | — | Create_0, Collision_1576, Collision_862 |
| `obj_wallswitchcut1` | — | Create_0, Step_0 |
| `obj_ruinsdoor1` | — | Step_1 |
| `obj_torieltrigger1` | — | Create_0, Alarm_5, Alarm_4, Alarm_3, Alarm_2, Step_0, Collision_1576 |
| `obj_toroverworld3` | obj_toroverworld1 | Step_1, Step_0, Collision_879, Other_7, Other_4 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_toribuster` | — | inherited / static |
| `obj_trophy_awarder` | — | Step_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×4`, `obj_sdl ×2`, `obj_sdr ×2`, `obj_markerB`, `obj_markerA`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 8 · `room_ruins3`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×2` | — | Create_0, Step_0 |
| `obj_readable_sign1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_toroverworld4` | obj_toroverworld3 | Other_4 |
| `obj_plotwall1` | obj_solidparent | Create_0, Step_0 |
| `obj_torieltrigger2` | — | Create_0, Alarm_5, Alarm_4, Step_0, Collision_1576 |
| `obj_torinteractable1` | obj_readablesolid | Create_0, Alarm_0, Step_1, Other_4 |
| `obj_npc_marker` | — | inherited / static |
| `obj_plotswitch1` | obj_switchbasic | Create_0, Step_0 |
| `obj_torinteractable2` | obj_torinteractable1 | Alarm_0, Other_4 |
| `obj_plotswitch2` | obj_switchbasic | Create_0, Step_0 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_switch1` | obj_readable | Create_0, Alarm_0 |
| `obj_switchadvice2` | obj_readable | Create_0, Alarm_0 |
| `obj_switchadvice1` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_fakewateropenr ×2`, `obj_fakewateropenl ×2`, `obj_fakewaterl ×6`, `obj_fakewaterr ×6`, `obj_fakewatershadowl ×2`, `obj_fakewatershadowr ×2`, `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×25`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 9 · `room_ruins4`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_torieltrigger3` | — | Create_0, Alarm_7, Step_0, Other_4 |
| `obj_torinteractable4` | obj_torinteractable1 | Alarm_0, Other_4 |
| `obj_dummy1` | obj_solidnpcparent | Create_0, Destroy_0, Step_0, Other_4 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_doorB ×2`, `obj_doorA`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×10`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 10 · `room_ruins5`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spiketile1 ×40` | — | Create_0, Alarm_0, Collision_1576, Collision_865 |
| `obj_spiketile2 ×16` | obj_solidsmall | Create_0 |
| `obj_encountertrigger1` | — | Create_0, Collision_1576 |
| `obj_toroverworld5` | obj_toroverworld3 | Step_2, Other_4 |
| `obj_plotwall2` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_fakewateropenr`, `obj_fakewateropenl`, `obj_fakewateropenm ×16`, `obj_fakewaterl`, `obj_fakewaterm ×4`, `obj_fakewatershadowl`, `obj_fakewatershadowm ×16`, `obj_fakewaterr ×2`, `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×43`, `obj_markerA`, `obj_markerB`, `obj_ruinsmusic`, `obj_solidlong ×4`, `obj_overworldcontroller`.

## 11 · `room_ruins6`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_torinteractable6` | obj_torinteractable1 | Alarm_0, Other_4 |
| `obj_toroverworld7` | obj_toroverworld1 | Create_0, Step_0, Other_0 |
| `obj_torieltrigger4` | — | Create_0, Step_0, Collision_1576, Other_4 |
| `obj_pillar_1` | obj_solidsmall | Create_0 |
| `obj_npc_marker` | — | inherited / static |

Transitions: `obj_doorBmusicfade ×2`, `obj_doorAmusicfade ×2`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×6`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`, `obj_ruinsmusic`.

## 12 · `room_ruins7`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_encounter_ruins1` | obj_encountererparent | Create_0, Step_0 |
| `obj_torielcall1` | — | Create_0, Step_0, Collision_1576 |
| `obj_smallfrog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorC ×2`, `obj_doorA ×2`, `obj_doorBmusicfade ×2`.

Placement support: `obj_solidtall ×2`, `obj_solidtall_2 ×6`, `obj_mainchara`, `obj_solidsmall ×9`, `obj_markerA`, `obj_markerB`, `obj_markerD`, `obj_ruinsmusic`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 13 · `room_ruins7A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_candydish1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`.

Placement support: `obj_fakewatershadowr ×2`, `obj_fakewatershadowl ×2`, `obj_fakewaterr ×10`, `obj_fakewaterl ×10`, `obj_solidtall_2 ×2`, `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×4`, `obj_markerA`, `obj_solidlong`, `obj_overworldcontroller`.

## 14 · `room_ruins8`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_encounter_ruins1` | obj_encountererparent | Create_0, Step_0 |
| `obj_holeup ×2` | — | Alarm_2, Alarm_0, Collision_1576 |
| `obj_holedown2` | obj_holedown | Create_0 |

Transitions: `obj_doorA ×2`, `obj_doorD ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markerB`, `obj_markerC`, `obj_solidlong ×4`, `obj_solidwide ×2`, `obj_overworldcontroller`.

## 15 · `room_ruins9`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×6` | — | Create_0, Step_0 |
| `obj_encounter_ruins1` | obj_encountererparent | Create_0, Step_0 |
| `obj_pushrock3` | obj_pushrock1 | Create_0, Step_0, Collision_879 |
| `obj_plotwall4` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_torielcall3` | — | Create_0, Step_0, Collision_1576 |
| `obj_torielcall2` | — | Create_0, Step_0, Collision_1576 |
| `obj_torielcall4` | — | Create_0, Step_0, Collision_1576 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_doorA ×2`, `obj_doorB ×2`.

Placement support: `obj_solidtall`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_solidsmall ×5`, `obj_markerB`, `obj_markerA`, `obj_solidlong ×2`, `obj_solidwide`, `obj_overworldcontroller`.

## 16 · `room_ruins10`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_holedown ×2` | — | Create_0, Alarm_2, Alarm_1, Alarm_0, Collision_1576 |
| `obj_holeup` | — | Alarm_2, Alarm_0, Collision_1576 |
| `obj_encounter_ruins2` | obj_encountererparent | Create_0, Step_0 |
| `obj_readable_plaque_1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_plaque_2` | obj_readable | Create_0, Alarm_0 |
| `obj_rock_activator` | — | Create_0, Alarm_0, Step_0, Collision_1576 |

Transitions: `obj_doorA ×2`, `obj_doorB ×2`.

Placement support: `obj_solidtall_2 ×13`, `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×4`, `obj_markerB`, `obj_markerA`, `obj_solidlong ×6`, `obj_solidwide ×11`, `obj_overworldcontroller`.

## 17 · `room_ruins11`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×6` | — | Create_0, Step_0 |
| `obj_pushrock1` | — | Create_0, Step_0, Collision_1576, Collision_879 |
| `obj_pushrock2` | obj_pushrock1 | Create_0, Step_0, Collision_879 |
| `obj_goofyrock` | obj_readablesolid | Create_0, Alarm_2, Alarm_1, Alarm_0, Step_1, Collision_1576 |
| `obj_rock_activator` | — | Create_0, Alarm_0, Step_0, Collision_1576 |
| `obj_plotwall5` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_encounterer_ruins3` | obj_encountererparent | Create_0, Step_0 |
| `obj_toribuster ×2` | — | inherited / static |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_fakewatershadowr ×2`, `obj_fakewatershadowl ×2`, `obj_fakewaterl ×2`, `obj_fakewaterr ×2`, `obj_solidtall_2 ×7`, `obj_mainchara`, `obj_solidsmall ×3`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_solidwide ×6`, `obj_overworldcontroller`.

## 18 · `room_ruins12A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_mousehole` | obj_interactable | Create_0, Step_0 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_cheesetable1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_trophy_awarder` | — | Step_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidwide ×7`, `obj_solidlong`, `obj_solidsmall ×2`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_markerA`, `obj_ruinsmusic`, `obj_markerB`, `obj_overworldcontroller`.

## 19 · `room_ruins12`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_napstablook1` | obj_readablesolid | Create_0, Alarm_4, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`, `obj_door_ruins13 ×2`, `obj_doorA ×2`.

Placement support: `obj_mainchara`, `obj_solidsmall ×8`, `obj_markerA`, `obj_markerX`, `obj_markerB`, `obj_solidwide ×6`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 20 · `room_ruins12B`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_bigweb` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_smallweb` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`.

Placement support: `obj_solidtall`, `obj_solidlong ×2`, `obj_solidwide ×4`, `obj_mainchara`, `obj_markerA`, `obj_overworldcontroller`.

## 21 · `room_ruins13`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_encounterer_ruins5` | obj_encountererparent | Create_0, Step_0 |
| `obj_torielcall5` | — | Create_0, Step_0, Collision_1576 |
| `obj_readable_sign2` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_smallfrog_xadvice` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_smallfrog ×2` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_door_ruins13 ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall ×2`, `obj_solidtall_2 ×4`, `obj_mainchara`, `obj_markerX`, `obj_markerB`, `obj_solidlong ×2`, `obj_solidwide ×2`, `obj_overworldcontroller`.

## 22 · `room_ruins14`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×2` | — | Create_0, Step_0 |
| `obj_holedown3` | obj_holedown | inherited / static |
| `obj_holeup2 ×6` | — | Alarm_2, Alarm_0, Collision_1576 |
| `obj_napstablook2` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_vegetoid_overworld ×2` | obj_readablesolid | Create_0, Alarm_1, Alarm_0, Step_1 |
| `obj_ribbon_pickup` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_plotswitch3` | obj_switchbasic | Create_0, Step_0 |
| `obj_encounterer_ruins6` | obj_encountererparent | Create_0, Step_0 |
| `obj_plotwall6` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorA ×2`, `obj_doorB ×2`.

Placement support: `obj_solidtall ×5`, `obj_solidtall_2`, `obj_mainchara`, `obj_solidsmall`, `obj_markerB`, `obj_markerA`, `obj_solidlong ×7`, `obj_solidwide ×4`, `obj_overworldcontroller`.

## 23 · `room_ruins15A`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×4` | — | Create_0, Step_0 |
| `obj_pillar_1 ×3` | obj_solidsmall | Create_0 |
| `obj_encounterer_ruins5` | obj_encountererparent | Create_0, Step_0 |
| `obj_redswitch_1` | obj_readablesolid | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_1 |
| `obj_blueswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_greenswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall_2 ×8`, `obj_solidtall`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_markerX`, `obj_solidwide ×5`, `obj_solidlong`, `obj_overworldcontroller`.

## 24 · `room_ruins15B`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×4` | — | Create_0, Step_0 |
| `obj_pillar_1 ×3` | obj_solidsmall | Create_0 |
| `obj_encounterer_ruins4` | obj_encountererparent | Create_0, Step_0 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |
| `obj_redswitch_1` | obj_readablesolid | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_1 |
| `obj_greenswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_blueswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_switchhelptrigger` | — | Create_0, Step_0, Collision_1576 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall`, `obj_solidtall_2 ×6`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_solidlong`, `obj_solidwide ×7`, `obj_overworldcontroller`.

## 25 · `room_ruins15C`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×4` | — | Create_0, Step_0 |
| `obj_pillar_1 ×3` | obj_solidsmall | Create_0 |
| `obj_encounterer_ruins4` | obj_encountererparent | Create_0, Step_0 |
| `obj_redswitch_1` | obj_readablesolid | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_1 |
| `obj_greenswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_blueswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |

Transitions: `obj_doorB ×2`, `obj_doorA ×2`.

Placement support: `obj_solidtall`, `obj_solidlong`, `obj_solidtall_2 ×6`, `obj_solidwide ×5`, `obj_solidsmall ×2`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_overworldcontroller`.

## 26 · `room_ruins15D`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_spikes_room ×4` | — | Create_0, Step_0 |
| `obj_pillar_1 ×3` | obj_solidsmall | Create_0 |
| `obj_encounterer_ruins4` | obj_encountererparent | Create_0, Step_0 |
| `obj_blueswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_greenswitch_1` | obj_redswitch_1 | Create_0, Alarm_0, Step_1 |
| `obj_redswitch_1` | obj_readablesolid | Create_0, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_1 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_plotwall_room` | obj_solidparent | Create_0, Step_0, Collision_1576 |

Transitions: `obj_doorB ×2`, `obj_doorC ×2`.

Placement support: `obj_solidtall`, `obj_solidlong`, `obj_solidtall_2 ×3`, `obj_solidwide ×3`, `obj_solidsmall ×16`, `obj_mainchara`, `obj_markerA`, `obj_markerD`, `obj_overworldcontroller`.

## 27 · `room_ruins15E`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| — | — | Traverse using the native transition |

Transitions: `obj_door_ruins13 ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markerX`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 28 · `room_ruins16`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| — | — | Traverse using the native transition |

Transitions: `obj_doorA ×2`, `obj_doorD ×2`, `obj_door_ruins13 ×2`.

Placement support: `obj_solidtall_2 ×8`, `obj_mainchara`, `obj_markerB`, `obj_markerC`, `obj_markerX`, `obj_ruinsmusic`, `obj_solidlong ×2`, `obj_solidwide ×11`, `obj_overworldcontroller`.

## 29 · `room_ruins17`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_smallfrog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`, `obj_doorA`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_solidlong ×2`, `obj_solidwide ×4`, `obj_overworldcontroller`.

## 30 · `room_ruins18OLD`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_knife_pickup` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`.

Placement support: `obj_solidtall_2 ×3`, `obj_mainchara`, `obj_solidsmall`, `obj_markerA`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 31 · `room_ruins19`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_nastrytree_bottom` | obj_readable | Create_0, Alarm_0 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_torieltrigger5` | — | Create_0, Alarm_5, Alarm_4, Alarm_3, Alarm_2, Step_0, Collision_1576 |
| `obj_nastytree` | obj_solidnpcparent | Create_0, Alarm_0, Step_1 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_door_ruins13 ×2`, `obj_doorAmusicfade ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markerX ×2`, `obj_markerB`, `obj_ruinsmusic`, `obj_solidwide ×18`, `obj_overworldcontroller`.
