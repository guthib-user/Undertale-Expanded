# Placement and event ledger · Home and Basement

One entry per distinct placed object type per room, with multiplicity in parentheses. Event suffixes are the actual code entries on that object. Combine `gml_Object_`, object name, underscore and suffix. A parent supplies inherited events when the child lacks its own implementation. Doors and support objects are grouped at the foot of each room. Source placements alone do not establish that an instance survives Create, that a speaker can hear, or that the room can be entered on this visit. See the [handoff](../README.md) for conditional and later-only rooms.

## 32 · `room_torhouse1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_torieltrigger6` | — | Create_0, Alarm_0, Step_0 |
| `obj_staircollission` | obj_solidsmall | Step_0 |
| `obj_stairstep ×11` | — | Create_0, Collision_1576 |
| `obj_torgen_house1` | — | Create_0, Alarm_1 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_toribuster ×2` | — | inherited / static |

Transitions: `obj_doorBmusicfade ×2`, `obj_doorA ×3`, `obj_doorC ×3`, `obj_door_ruins13`.

Placement support: `obj_solidtall_2 ×4`, `obj_mainchara`, `obj_solidsmall ×8`, `obj_markerA`, `obj_housemusic`, `obj_markerB`, `obj_markerD`, `obj_solidrailing`, `obj_solidrailing2`, `obj_solidrailing3`, `obj_markerX`, `obj_solidwide ×6`, `obj_solidlong`, `obj_overworldcontroller`.

## 33 · `room_torhouse2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_chairiel` | obj_readablesolid | Create_0, Alarm_0, Step_1, Other_7 |
| `obj_readable_room2 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_kitchentable` | obj_solidparent | Create_0, Alarm_0, Step_1 |
| `obj_lchair` | obj_solidparent | Create_0, Alarm_0, Step_1 |
| `obj_rchair` | obj_solidparent | Create_0, Alarm_0, Step_1 |
| `obj_uchair` | obj_solidparent | Create_0, Alarm_0, Step_1 |
| `obj_hearthflame` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_doorB ×2`, `obj_door_ruins13`.

Placement support: `obj_sur`, `obj_mainchara`, `obj_solidsmall ×36`, `obj_markerA`, `obj_markerX`, `obj_solidwide ×5`, `obj_overworldcontroller`.

## 34 · `room_torhouse3`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_mirrorreflection` | — | Create_0, Step_2, Draw_0 |
| `obj_torieltrigger7` | — | Create_0, Alarm_5, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_0, Draw_0 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room2 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_asriellamp` | obj_readable | Create_0, Alarm_0, Step_2 |
| `obj_readable_room4 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_toribuster` | — | inherited / static |

Transitions: `obj_doorD ×3`, `obj_doorA`, `obj_doorC`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×6`, `obj_markerC`, `obj_markerB`, `obj_markerD`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 35 · `room_torielroom`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room2 ×3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_sockdrawer` | obj_readable | Create_0, Alarm_0 |
| `obj_cactus` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_smallchair` | obj_readablesolid | Create_0, Alarm_0, Step_1 |

Transitions: `obj_doorB`.

Placement support: `obj_solidsmall ×28`, `obj_mainchara`, `obj_markerA`, `obj_solidwide ×3`, `obj_overworldcontroller`.

## 36 · `room_asrielroom`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room2 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room1 ×2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_asriellamp` | obj_readable | Create_0, Alarm_0, Step_2 |
| `obj_pie_pickup` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_asrielbed` | obj_readable | Create_0, Alarm_3, Alarm_2, Alarm_0, Step_1 |

Transitions: `obj_doorD`.

Placement support: `obj_mainchara`, `obj_solidsmall ×48`, `obj_markerC`, `obj_overworldcontroller`.

## 37 · `room_kitchen`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_readable_room1` | obj_readable | Create_0, Alarm_0 |
| `obj_bigpie` | — | Create_0 |
| `obj_readable_room2` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room4 ×2` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_door_ruins13`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_solidsmall ×5`, `obj_markerX`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 38 · `room_basement1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_downstairs` | — | inherited / static |
| `obj_basementmusic` | obj_musicobjectparent | Create_0, Alarm_0 |
| `obj_torieltrigger8` | — | Create_0, Step_0, Collision_1576 |
| `obj_npc_marker` | — | inherited / static |
| `obj_torieltrigger9` | — | Create_0, Step_0, Collision_1576 |

Transitions: `obj_door_ruins13 ×3`, `obj_doorA ×2`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_sdl`, `obj_solidsmall`, `obj_markerX`, `obj_markerB`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 39 · `room_basement2`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_torieltrigger10` | — | Create_0, Step_0, Collision_1576 |

Transitions: `obj_doorA ×2`, `obj_doorB ×2`.

Placement support: `obj_solidtall`, `obj_mainchara`, `obj_markerB`, `obj_markerA`, `obj_solidlong ×2`, `obj_overworldcontroller`.

## 40 · `room_basement3`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_torieltrigger11` | — | Create_0, Step_0, Collision_1576 |
| `obj_npc_marker ×2` | — | inherited / static |

Transitions: `obj_doorB ×3`, `obj_doorA ×4`.

Placement support: `obj_solidtall`, `obj_solidtall_2 ×2`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_solidlong`, `obj_solidwide ×3`, `obj_overworldcontroller`.

## 41 · `room_basement4`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_finaldoor` | — | inherited / static |
| `obj_torieltrigger12` | — | Create_0, Alarm_5, Alarm_4, Alarm_3, Alarm_2, Alarm_1, Step_0, Collision_1576 |

Transitions: `obj_doorB ×4`, `obj_doorAmusicfade ×2`.

Placement support: `obj_solidtall_2 ×12`, `obj_mainchara`, `obj_markerA`, `obj_markerB`, `obj_solidwide ×4`, `obj_overworldcontroller`.

## 42 · `room_basement5`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| — | — | Traverse using the native transition |

Transitions: `obj_doorA ×2`, `obj_doorB ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×4`, `obj_markerA`, `obj_markerB`, `obj_overworldcontroller`.

## 43 · `room_ruinsexit`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_floweytalker1` | — | Create_0, Alarm_1, Alarm_0, Step_0, Other_7 |
| `obj_npc_marker ×2` | — | inherited / static |
| `obj_floweytrigger2` | — | Create_0, Alarm_2, Alarm_1, Step_0, Collision_1576 |
| `obj_demodoorA` | obj_doorparent | Create_0, Alarm_2, Other_19 |

Transitions: `obj_doorB ×2`.

Placement support: `obj_solidtall ×2`, `obj_mainchara`, `obj_solidsmall ×26`, `obj_markerA`, `obj_markerB`, `obj_markers`, `obj_solidlong`, `obj_overworldcontroller`.
