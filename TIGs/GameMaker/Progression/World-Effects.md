# Build world changes in increasing order of dependency

The [offline gift scene](../../../gift_scene.py) implements offer, refusal, full-inventory retry and once-only collection with immutable state. Run `python3 gift_scene.py` to reproduce it. All four native changes below are **implementation packets**. Begin each on a copied save with a known native control. Use one actor and one location until the close, interruption and retry paths work. Each packet identifies its downstream reader and the first failure to look for. [Creative outcomes](../../../DCD/World/Progression/Consequences.md)

## 1. One gift that can fail to fit

Trace `gml_Script_scr_itemget` and `scr_itemnospace` on the reference archive. The former scans ordinary inventory slots 0–7, uses slot 8 as a sentinel and can run INI/achievement and item-name logic after its search. Calling it as a “do I have room?” query can produce side effects.

Define `offered → collected | withdrawn`. From the offering scene, let the player accept, decline, or leave. A read-only capacity check prevents calling the mutating native grant routine for a full inventory. On acceptance, capture the intended empty slot and donor stock. Call the normal grant path once, verify the intended item actually landed, then commit stock and a stable offer receipt in the same gameplay transaction. Observe postconditions with duplicate item types and an already-full inventory. Persist the paired changes together. Verify leaving and returning before acceptance and after collection. A failed grant leaves the offer available. Put the human’s observable injury and the actual inventory slot in different layers.

## 2. Move one encounter earlier

Find every native reader and writer of the encounter’s completion state. Draw entry → presentation → irreversible commit → cleanup for the ordinary placement. Create an alternate admission predicate with a real cause (e.g., Undyne received a lead), plus the original hard prerequisites for participants and safe navigation. Both entries converge on the same completion receipt. Keep early departure as `available` until the irreversible beat. Enter the original room both before and after early completion. Verify exactly one completed scene. Test backtracking past both triggers and loading between them. If merely walking into the early room permanently removes the later encounter, move the commit point.

## 3. One companion across two rooms

Model `available, invited, active, suspended, departed` with companion ID, leader, destination, supported exits and reason for leaving. Resolve explicit consent before adding the roster entry. At room arrival, reconcile the roster with live instances: create only when absent, remove stale instances, and place at an authored entry marker reachable from Frisk. Record two-way door mappings. Walking animation follows a short history of leader positions with collision fallback to a known safe marker. Suspend the follower in unsupported cutscenes and battles; give an in-world reason and a deterministic reunion position. Test door reversal, reload in room two, repeated callbacks, leaving before recruitment and dismissing at the exit. A later combat-party slice needs explicit turn order, targeting, damage, menus and victory/defeat semantics.

## 4. One coda inside an existing ending family

Identify the native family decision, narrator selection, phone/text assembly, credits continuation and post-ending unlock commits on the target version. Record the ordinary ending on two neighboring saves first. Choose one eligible narrator, one report they could have received and one added consequence such as a shop reopening. Evaluate stable world state at finale admission. Filter the narrator’s account through their knowledge. Insert one optional beat in that family with the original text as fallback. Confirm that credits, phone conclusion, replay and post-ending unlocks remain correct. Before adding an entirely new family, produce a precedence table naming the winner for every overlap, unavailable narrator, empty government or unfulfilled party promise.

For each packet attach a semantic before/after table, a replay that forces its failure path, an unrelated native control, and the save generation where the change can be reversed. World flags read by downstream content must describe an event that actually happened.
