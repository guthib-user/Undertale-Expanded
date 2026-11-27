# Placement and event ledger · Town and Fog

One entry per distinct placed object type per room, with multiplicity in parentheses. Event suffixes are the actual code entries on that object. Combine `gml_Object_`, object name, underscore and suffix. A parent supplies inherited events when the child lacks its own implementation. Doors and support objects are grouped at the foot of each room. Source placements alone do not establish that an instance survives Create, that a speaker can hear, or that the room can be entered on this visit. See the [handoff](../README.md) for conditional and later-only rooms.

## 68 · `room_tundra_town`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_waterdivot_test ×13` | — | Create_0, Step_0 |
| `obj_bigdog` | obj_readablesolid | Create_0, Alarm_4, Alarm_1, Step_0 |
| `obj_papshed` | — | Create_0 |
| `obj_icecube_room` | — | Create_0, Step_0 |
| `obj_townnpc_bunlady` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_bunboy` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_bear1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_beartree` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_reddemon` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_unfunny` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_monsterkid1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_savepoint` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_paphouse` | — | Create_0 |
| `obj_papmailbox` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sansmailbox` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_xmastree` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_paphouse_entrance` | obj_readable | Create_0, Alarm_2, Alarm_0, Step_1, Step_0, Other_12 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_papyrus_houseoutside` | obj_papyrusparent | Create_0, Alarm_2, Alarm_0, Step_1, Step_0 |
| `obj_undyne_lettercall` | — | Create_0, Alarm_4, Step_0, Collision_1576 |
| `obj_sansbox` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_teleigloo ×2` | — | Create_0, Step_0, Collision_1576 |
| `obj_sign_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room4` | obj_readable | Create_0, Alarm_0 |
| `obj_grillbynpc_womandog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_mandog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_doggo` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_snowdinlogo` | obj_readable | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorA ×4`, `obj_door_w`, `obj_doorXmusicfade ×6`, `obj_door_u`, `obj_doorBmusicfade ×2`, `obj_door_t ×2`.

Placement support: `obj_sul ×2`, `obj_solidextall_2 ×2`, `obj_sur`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_markerX`, `obj_markerw`, `obj_townmusic`, `obj_markerv`, `obj_markeru`, `obj_sdl ×2`, `obj_solidsmall ×19`, `obj_backgrounder_tundra`, `obj_markers`, `obj_markert`, `obj_markerr`, `obj_solidthin ×2`, `obj_solidlong`, `obj_solidwide ×24`, `obj_solidexwide ×30`, `obj_overworldcontroller`, `obj_iceflower ×7`, `obj_librarysign`.

Creation code: `gml_RoomCC_room_tundra_town_6078_Create`.

## 69 · `room_tundra_town2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_iceconveyorbelt` | — | Create_0, Alarm_0, Draw_0 |
| `obj_silo1` | — | inherited / static |
| `obj_throwwolf` | — | Create_0, Alarm_0, Step_0 |
| `obj_knock_room` | obj_readable | Create_0, Alarm_5, Alarm_0, Step_1 |
| `obj_townnpc_slimedad` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_slimeson` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_slimedaughter` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_icewolf` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorAmusicfade ×3`, `obj_doorB ×4`.

Placement support: `obj_solidtall`, `obj_solidextall_2 ×4`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_solidsmall ×19`, `obj_markerB`, `obj_townmusic`, `obj_markerA`, `obj_solidexwide ×8`, `obj_solidlong`, `obj_overworldcontroller`.

## 70 · `room_tundra_dock`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogboat_thing` | obj_interactable | Create_0, Alarm_5, Alarm_4, Step_0, Draw_0 |
| `obj_wrongnumbersong` | — | Create_0, Alarm_4, Step_0, Collision_1576 |

Transitions: `obj_doorBmusicfade ×3`.

Placement support: `obj_mainchara`, `obj_markerA`, `obj_ambientwater`, `obj_markerX`, `obj_solidsmall ×13`, `obj_overworldcontroller`.

## 71 · `room_tundra_inn`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_townnpc_innlady` | obj_readablesolid | Create_0, Alarm_6, Alarm_5, Alarm_0, Step_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_door_t ×2`.

Placement support: `obj_mainchara`, `obj_solidsmall ×46`, `obj_townmusic`, `obj_markert`, `obj_overworldcontroller`.

## 72 · `room_tundra_inn_2f`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_innevent1` | — | Create_0, Alarm_5, Alarm_4, Alarm_3, Alarm_2, Alarm_0, Step_0, Draw_0 |
| `obj_snoozer ×3` | — | Create_0, Alarm_1, Alarm_0 |

Placement support: `obj_mainchara`, `obj_markerA`, `obj_overworldcontroller`.

## 73 · `room_tundra_grillby`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_bigdog` | obj_readablesolid | Create_0, Alarm_4, Alarm_1, Step_0 |
| `obj_grillbynpc_hotandbothered` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_foodmonster` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_booth` | obj_solidsmall | Create_0 |
| `obj_pokertable` | obj_solidsmall | Create_0 |
| `obj_bottomtable` | obj_solidsmall | Create_0 |
| `obj_lessdogtable` | obj_solidsmall | Create_0 |
| `obj_grillbynpc_lesserdog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_womandog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_mandog` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_doggo` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_weirdfish` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_townnpc_hatescity` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_grillby` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_grillbynpc_hot2` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sansmusic` | obj_musicobjectparent | Create_0, Alarm_0 |
| `obj_grillbynpc_sansdate` | — | Create_0, Alarm_2, Step_0 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_door_w ×3`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markerw`, `obj_solidsmall ×5`, `obj_solidwide ×10`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 74 · `room_tundra_library`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_libcounter` | — | Create_0 |
| `obj_cutetable` | — | Create_0 |
| `obj_readable_modernbook` | obj_readable | Create_0, Alarm_0, Step_1 |
| `obj_librarynpc_lizard2` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_librarynpc_lizard1` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room4` | obj_readable | Create_0, Alarm_0 |
| `obj_librarynpc_wordsearch` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_librarynpc_jumbler` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_readable_room5` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_door_u ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markeru`, `obj_solidsmall ×17`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 75 · `room_tundra_garage`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_dogfood` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_doggiebed` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_spagnot` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_chewtoy` | obj_readablesolid | Create_0, Alarm_0 |
| `obj_tundragatebar ×4` | — | Create_0 |

Transitions: `obj_door_v ×2`.

Placement support: `obj_solidtall ×2`, `obj_solidtall_2`, `obj_mainchara`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 76 · `room_tundra_sanshouse`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_paptrash` | obj_readable | Create_0, Alarm_0, Step_0, Collision_1576 |
| `obj_papfridge` | obj_readable | Create_0, Alarm_0, Step_0, Collision_1576 |
| `obj_papsink` | obj_readable | Create_0, Alarm_2, Alarm_0, Step_0, Collision_1576, Other_5 |
| `obj_papstove` | obj_readable | Create_0, Alarm_0, Step_0, Collision_1576, Draw_0 |
| `obj_kitchenchecker` | — | Create_0, Alarm_2, Alarm_1, Step_0, Draw_0 |
| `obj_sansdoor` | obj_readable | Create_0, Alarm_3, Alarm_0, Step_0, Collision_1576, Other_5, Draw_0 |
| `obj_paptable` | obj_solidsmall | Create_0, Draw_0 |
| `obj_npc_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_sansmusic` | obj_musicobjectparent | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_paptv` | obj_readablesolid | Create_0, Alarm_2, Alarm_0, Step_0, Other_5 |
| `obj_papcouch` | obj_readable | Create_0, Alarm_0 |
| `obj_booktable` | obj_readable | Create_0, Alarm_0, Draw_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_papyrus_guide` | obj_papyrusparent | Create_0, Alarm_0, Step_1 |
| `obj_papdoor` | obj_readable | Create_0, Alarm_2, Alarm_0, Step_1, Step_0, Other_12 |

Transitions: `obj_door_s_musfade`.

Placement support: `obj_mainchara`, `obj_solidthin ×29`, `obj_solidsmall ×9`, `obj_markerB`, `obj_markerA`, `obj_markert`, `obj_solidwide ×5`, `obj_solidline ×2`, `obj_solidlong`, `obj_overworldcontroller`, `obj_markerX`.

## 77 · `room_tundra_paproom`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room2 ×4` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_carbed` | obj_readable | Create_0, Alarm_0 |
| `obj_papbookshelf` | obj_readable | Create_0, Alarm_0 |
| `obj_papcomputer` | obj_readable | Create_0, Alarm_0 |
| `obj_actiontable` | obj_readable | Create_0, Alarm_0 |
| `obj_bonebox` | obj_readable | Create_0, Alarm_0 |
| `obj_papyrus_hisroom` | obj_papyrusparent | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB ×2`.

Placement support: `obj_solidextall_2 ×5`, `obj_mainchara`, `obj_solidthin ×4`, `obj_solidsmall ×17`, `obj_markerA`, `obj_solidexwide ×2`, `obj_solidlong`, `obj_overworldcontroller`.

## 78 · `room_tundra_sansroom`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room1 ×3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room4 ×3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room5 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_trashnado` | — | Create_0, Step_0 |
| `obj_npc_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_treadmill_event` | — | Create_0, Alarm_4, Step_0 |

Transitions: `obj_door_t ×2`.

Placement support: `obj_mainchara`, `obj_solidsmall ×33`, `obj_markert`, `obj_overworldcontroller`.

## 79 · `room_tundra_sansroom_dark`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_darkroom_event` | — | Create_0, Alarm_4, Step_2, Step_1, Step_0 |

Transitions: `obj_door_t ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_markert`, `obj_solidsmall ×2`, `obj_solidlong`, `obj_solidexwide ×11`, `obj_overworldcontroller`.

## 80 · `room_tundra_sansbasement`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room4 ×3` | obj_readable | Create_0, Alarm_0 |
| `obj_sansmusic` | obj_musicobjectparent | Create_0, Alarm_0 |

Transitions: `obj_door_s_musfade ×2`.

Placement support: `obj_solidextall_2 ×2`, `obj_mainchara`, `obj_solidsmall ×7`, `obj_markers`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 81 · `room_fogroom`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_waterdivot_test ×42` | — | Create_0, Step_0 |
| `obj_fogmaker` | — | Create_0, Draw_0 |
| `obj_icecube_room` | — | Create_0, Step_0 |
| `obj_papyrus8` | — | Create_0, Alarm_4, Alarm_0, Step_0, Collision_1576 |
| `obj_undyne_lettercall` | — | Create_0, Alarm_4, Step_0, Collision_1576 |

Transitions: `obj_doorXmusicfade ×4`, `obj_doorAmusicfade ×3`.

Placement support: `obj_sur ×3`, `obj_sul ×3`, `obj_mainchara`, `obj_markerX`, `obj_markerB`, `obj_solidsmall ×5`, `obj_sdr ×2`, `obj_solidlong ×2`, `obj_solidexwide ×9`, `obj_overworldcontroller`.
