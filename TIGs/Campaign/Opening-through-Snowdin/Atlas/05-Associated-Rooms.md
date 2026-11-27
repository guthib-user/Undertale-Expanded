# Placement and event ledger · Associated Rooms

One entry per distinct placed object type per room, with multiplicity in parentheses. Event suffixes are the actual code entries on that object. Combine `gml_Object_`, object name, underscore and suffix. A parent supplies inherited events when the child lacks its own implementation. Doors and support objects are grouped at the foot of each room. Source placements alone do not establish that an instance survives Create, that a speaker can hear, or that the room can be entered on this visit. See the [handoff](../README.md) for conditional and later-only rooms.

## 265 · `room_icecave1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_mysterydoor` | — | Create_0 |
| `obj_glowshroom ×4` | obj_readablesolid | Create_0, Step_0 |
| `obj_icecave_fader` | — | Create_0, Step_1 |
| `obj_glowfly1 ×9` | obj_interactable | Create_0, Alarm_0, Draw_0 |
| `obj_mysterymusic` | obj_musicobjectparent | Create_0 |
| `obj_encounterer_glyde` | obj_encountererparent | Create_0, Step_0 |

Transitions: `obj_doorXmusicfade ×2`.

Placement support: `obj_solidtall ×2`, `obj_solidtall_2 ×6`, `obj_mainchara`, `obj_markerX`, `obj_solidsmall ×2`, `obj_markerB`, `obj_solidwide ×4`, `obj_solidexwide ×2`, `obj_overworldcontroller`.

## 266 · `room_ice_dog`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papcomputer` | obj_readable | Create_0, Alarm_0 |
| `obj_iceroom_dog` | obj_readablesolid | Create_0, Alarm_0, Step_0 |
| `obj_npc_room` | obj_readablesolid | Create_0, Alarm_0, Step_1 |
| `obj_iceroom_fakedog` | obj_readablesolid | Create_0, Alarm_0, Step_0 |
| `obj_readable_room3` | obj_readable | Create_0, Alarm_0 |
| `obj_readable_room4` | obj_readable | Create_0, Alarm_0 |

Transitions: `obj_doorBmusicfade ×2`.

Placement support: `obj_solidextall_2 ×5`, `obj_mainchara`, `obj_markerA`, `obj_solidsmall ×2`, `obj_solidexwide ×5`, `obj_overworldcontroller`.

## 270 · `room_soundtest`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_soundtest` | — | Create_0, Step_0, Draw_0 |

## 288 · `room_settings`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_settingsmenu` | — | Create_0, Step_0, Other_5, Draw_0 |

## 289 · `room_controltest`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_controltest` | — | Create_0, Other_5, Draw_0 |

## 306 · `room_battle`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_battlebg` | — | Create_0 |
| `obj_fightbt` | obj_btparent | Step_0 |
| `obj_talkbt` | obj_btparent | Step_0 |
| `obj_itembt` | obj_btparent | Step_0 |
| `obj_sparebt` | obj_btparent | Step_0 |
| `obj_heart` | — | Create_0, Step_0, Collision_762, Collision_761, Collision_760, Collision_759, Keyboard_40, Keyboard_39, Keyboard_38, Keyboard_37, Other_17 |
| `obj_hpname` | — | Step_0 |
| `obj_battlecontroller` | — | Create_0, Destroy_0, Alarm_0, Step_1, Step_0, Keyboard_57, Keyboard_56, Other_10, Other_5, Draw_0, KeyPress_117, KeyPress_80, KeyPress_50, KeyPress_49, KeyPress_46, KeyPress_40, KeyPress_39, KeyPress_38, KeyPress_37 |
| `obj_battlefader` | — | Create_0, Step_0 |

Placement support: `obj_uborder`, `obj_lborder`, `obj_dborder`, `obj_rborder`.

## 307 · `room_floweybattle`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_floweydraw` | — | Create_0, Draw_0 |
| `obj_floweybattle1` | — | Create_0, Alarm_11, Alarm_10, Alarm_9, Alarm_8, Alarm_7, Alarm_6, Alarm_5, Alarm_4, Alarm_3, Alarm_2, Alarm_1, Alarm_0, Step_0, Other_0 |
| `obj_fakeheart` | — | Create_0, Step_0, Collision_762, Collision_761, Collision_760, Collision_759 |
| `obj_battlefader` | — | Create_0, Step_0 |

Placement support: `obj_lborder`, `obj_dborder`, `obj_uborder`, `obj_rborder`.

## 308 · `room_fastbattle`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_fakeheart` | — | Create_0, Step_0, Collision_762, Collision_761, Collision_760, Collision_759 |
| `obj_floweydraw` | — | Create_0, Draw_0 |
| `obj_quickgen` | obj_bulletgenparent | Create_0, Alarm_0, Step_0 |

Placement support: `obj_lborder`, `obj_dborder`, `obj_uborder`, `obj_rborder`.

## 309 · `room_storybattle`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_fakeheart` | — | Create_0, Step_0, Collision_762, Collision_761, Collision_760, Collision_759 |
| `obj_floweydraw` | — | Create_0, Draw_0 |
| `obj_storybattle_gen` | — | Create_0, Alarm_4, Step_0, Draw_0 |

Placement support: `obj_lborder`, `obj_dborder`, `obj_uborder`, `obj_rborder`.

## 310 · `room_gameover`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_gameover` | — | Create_0, Step_0 |

## 311 · `room_shop1`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_shop1` | — | Create_0, Alarm_3, Alarm_2, Other_11, Draw_0 |
| `obj_shopmouth1` | — | Create_0, Step_0, Draw_0 |

## 317 · `room_papdate`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| `obj_papdate` | — | Create_0, Alarm_3, Alarm_2, Step_0, Draw_0 |

## 335 · `room_dogshrine`

| Placed owner | Native parent | Own event suffixes |
|---|---|---|
| — | — | Traverse using the native transition |

Transitions: `obj_doorXmusicfade ×2`.

Placement support: `obj_solidextall_2 ×4`, `obj_mainchara`, `obj_solidexwide ×3`, `obj_overworldcontroller`, `obj_markerX`.
