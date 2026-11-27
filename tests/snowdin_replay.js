// Execute the GML submitted to UMT. Only syntax and engine primitives are adapted.
const c = {global: {flag: Array(512).fill(0), language: "en"}, noone: -4,
    id: 123456, mystring: [], ue_actor: [], ue_delivery: [], ue_delivery_count: 0,
    obj_floweybattle1: 26, room_floweybattle: 307, ue_solo_pending: 0, ue_gaze:-1, ue_gaze_x:0, ue_gaze_y:0, bbox_top:0, bbox_left:0, bbox_right:8, direction:0, ue_timed_slot:-1, ue_solo_slot: 0, ue_solo_who: 0, ue_extra_outburst: 0, obj_mandog: 15, obj_womandog: 16, obj_jerry: 17, room_battle: 306, room_water1: 82, room_fogroom: 81, room_tundra_town: 68,
    room_tundra_town2: 69, room_tundra_grillby: 73, room_tundra8: 53, room_tundra6: 50,
    obj_paphouse_entrance:{}, obj_smallweb:{}, obj_nicesnowman:{}, obj_nicecreamguy:{}, obj_sans_room: {}, obj_papyrus_houseoutside: {talkedto: 0, con: 0}, obj_dialoguer: {}, obj_golddisplay: {},
    obj_townnpc_slimedaughter: 21, obj_townnpc_slimedad: 22, obj_solidparent: 23,
    obj_mainchara: {x: 4, y: 3}, x: 0, y: 0, con: 0, myinteract: 0, mydialoguer: 0, talkedto: 0,
    obj_townnpc_monsterkid1: 25, spr_mkid_l: 26, depth: 3, ue_visitor: null,
    stringno: 0, room: 18, degree: 0, ds_type_map: 1, noroom: 0, haveit: 0, SCR_TEXT: 1};
let count = 0;
function check(ok, name) { if (!ok) throw Error(name); count++; }
let actors = new Map(), wall = false;
const actor = v => v === c.id ? c : actors.get(v) || (v && typeof v === "object" ? v : null);
Object.assign(c, {
    resolve: actor, round: Math.round, point_direction:(x,y,a,b)=>(Math.atan2(y-b,a-x)*180/Math.PI+360)%360, string: String, real: Number, chr: String.fromCharCode, max: Math.max,
    string_pos: (a,b) => b.indexOf(a)+1, string_copy: (s,start,len) => s.substr(start-1,len),
    string_repeat: (s,n) => s.repeat(n), string_length: s => s.length,
    string_delete: (s,p,n) => s.slice(0,p-1) + s.slice(p-1+n),
    string_replace_all: (s,a,b) => s.split(a).join(b),
    ds_map_create: () => new Map(), ds_map_destroy: map => map.clear(),
    ds_map_set: (map,k,v) => map.set(k,v), ds_map_exists: (map,k) => map.has(k),
    ds_map_size: map => map.size, ds_map_find_first: map => [...map.keys()][0],
    ds_map_find_next: (map,k) => [...map.keys()][[...map.keys()].indexOf(k)+1],
    ds_exists: map => map instanceof Map, variable_global_exists: k => k in c.global,
    variable_instance_exists: (a,k) => !!actor(a) && k in actor(a) && actor(a)[k] !== undefined,
    variable_instance_set: (a,k,v) => actor(a)[k] = v, instance_exists: a => !!actor(a),
    instance_find: o => actors.get(o) || (typeof o==="object" ? o : -4), collision_line: () => wall ? 1 : -4,
    collision_rectangle: () => wall ? 1 : -4, scr_marker: (x,y) => ({x,y}),
    point_distance: (x,y,a,b) => Math.hypot(x-a,y-b), instance_create: () => ({}),
    scr_murderlv: () => c.degree, scr_deaddog: () => 0, scr_gettext: k => k,
    script_execute: (_,m) => { c.global.msg = ["base" + m, "%%%"]; },
    scr_itemget: k => {const i = c.global.item.indexOf(0); c.noroom = +(i < 0); if (i >= 0) c.global.item[i] = k;},
    scr_itemcheck: k => {c.haveit = +c.global.item.includes(k);},
    ossafe_file_text_write_string: (f,s) => {f.lines[f.lines.length-1] += s;},
    ossafe_file_text_writeln: f => f.lines.push(""),
    ossafe_file_text_read_string: f => f.lines[f.index] || "",
    ossafe_file_text_readln: f => f.index++,
    ossafe_file_text_eof: f => f.index >= f.lines.length
});
for (const [key, gml] of Object.entries(scripts)) {
    const body = gml.replace(/\bwitness\./g, "ctx.resolve(witness).").replace(/\brepeat\s*\(([^\n]+)\)\s*\n/g,
        "for (let iter=0, limit=($1); iter<limit; iter++)\n")
        .replace(/\bexit;/g, "return;").replace("var parts, total;", "var parts=[], total;").replace("var parts;", "var parts=[];")
        .replace(/\bargument(\d+)\b/g, "args[$1]").replace(/\bargument_count\b/g, "args.length")
        .replace(/\bargument\[/g, "args[").replace(/\\([A-Z])/g, "\\\\$1");
    const func = new Function("ctx", "args", "with(ctx){"+body+"}");
    c["scr_ue_"+key] = (...args) => func(c,args);
}
const g = c.global;
function reset() {c.scr_ue_start(); g.flag.fill(0); g.language="en"; c.room=18; g.ue_last_room=18; c.degree=0;
    g.item=Array(8).fill(0); g.gold=40; g.maxhp=20; g.hp=6; g.plot=98; actors.clear();}
function has(k) { return g.ue_run.has(k); }
function copy(msg) {g.msg=[...msg,"%%%"]; c.mystring=[]; c.ue_delivery=[]; c.ue_actor=[]; c.scr_ue_copy_pages();}
function ackAll() {for(let i=0;i<c.ue_delivery_count;i++) {c.stringno=i;c.scr_ue_ack();}}
function tag(k, text, scope) {return c.scr_ue_tag(text,events[k],scope);}
function choice(n, value) {g.msc=n;g.choice=value;g.msg=["old","stale","%%%"];check(c.scr_ue_choice(), "admit "+n);
    const pages=g.msg.slice(0,g.msg.indexOf("%%%"));copy(pages);}
function contains(s) {return c.mystring.some(p=>p.toLowerCase().includes(s.toLowerCase()));}
reset();
const cheese=()=>tag("page.18.obj_cheesetable1_59","* Table./%%",18);
copy([cheese()]);check(c.ue_delivery_count===1 && !has("frisk.cheese"),"read vs acknowledged");
copy(["overwritten/%%"]);ackAll();check(!has("frisk.cheese"),"overwritten lookup has no effect");
copy([cheese()]);ackAll();check(has("frisk.cheese"),"first visit");
copy([cheese()]);check(contains("corner") && c.mystring[0]==="* Table./" &&
    c.mystring[c.ue_delivery_count-1].endsWith("/%%"),"native close transferred");
check(!c.mystring.join("").includes(String.fromCharCode(30)), "private data not printable");
g.language="ja";check(cheese()==="* Table./%%","localization fallback");g.language="en";
g.flag[7]=1;check(cheese()==="* Table./%%","postgame fallback");g.flag[7]=0;
c.room=19;check(cheese()==="* Table./%%","room fallback");
reset(); c.room=306;g.ue_last_room=8;
let frog="page.fight.obj_froggit_225";
c.id=501;actors.set(501,{});actors.set(502,{});
let first=tag(frog,"* Flattered./^",-1);c.id=700;copy([first]);ackAll();
check(actors.get(501).fight_froggit===1 && !has("fight.froggit"),"target memory");
c.id=502;let other=tag(frog,"* Flattered./^",-1);c.id=700;copy([other]);check(c.ue_delivery_count===1,"same species, separate body");
c.id=501;first=tag(frog,"* Flattered./^",-1);c.id=700;copy([first]);check(c.ue_delivery_count>1 && c.mystring[c.ue_delivery_count-1].endsWith("/^"),"fight continuation");
actors.delete(501);ackAll();check(!has("fight.froggit"),"destroyed subject");
reset();c.room=307;actors.set(26,701);actors.set(701,{});
copy([tag("page.307.SCR_TEXT_3524","Miss./",307)]);ackAll();check(actors.get(701).flowey_firstmiss===1 && !has("flowey.firstmiss"),"opening Flowey owns memory");
copy([tag("page.307.SCR_TEXT_3528","Bullets!!!",307)]);check(c.ue_extra_outburst===1 && c.ue_delivery_count===1,"timed controller gets followup");
reset();c.room=306;g.ue_last_room=81;
function jab(n) {copy([tag("page.fight.obj_papyrusboss_"+n,"OK/%%",-1)]);}
jab(1661);ackAll();jab(1663);check(!has("pap.warned") && c.ue_delivery_count>1,"warning pending");
c.stringno=0;c.scr_ue_ack();check(!has("pap.warned"),"native preface insufficient");ackAll();check(has("pap.warned"),"warning delivered");
c.room=68;g.flag[88]=1;c.scr_ue_pap_door();check(g.msc===9000,"elective door jab");
choice(9001,0);check(c.obj_papyrus_houseoutside.con===1 && !has("pap.pressed"),"drop it: native invite");
choice(9001,1);check(!has("pap.refused") && !has("pap.pressed"),"unread insult");
ackAll();check(has("pap.pressed") && has("pap.refused") && g.flag[88]===1,"refusal without native date progression");
choice(9003,1);ackAll();check(has("pap.apology") && has("pap.refused"),"apology respects boundary");
g.ue_last_room=68;c.room=69;c.scr_ue_arrival();check(has("flowey.knows_refusal") && !has("sans.knows_refusal"),"east contact private");
g.flag[89]=1;g.ue_last_room=68;c.room=73;c.scr_ue_arrival();check(!has("sans.knows_refusal"),"Sans busy");
g.flag[89]=0;g.ue_last_room=68;c.scr_ue_arrival();check(has("sans.knows_refusal"),"brothers' contact");
g.ue_last_room=81;c.room=82;c.scr_ue_arrival();c.room=18;check(cheese()==="* Table./%%","later return suppressed");
reset();c.room=4;
function garden(){copy([tag("page.4.obj_torinteractable7_83","Flowers./%%",4)]);ackAll();}
garden();check(has("tor.flowers")&&!has("frisk.joke"),"Toriel first visit");
garden();check(has("frisk.joke")&&!has("sans.joke"),"unshared joke");
c.room=50;choice(9005,0);ackAll();check(!has("sans.joke"),"decline joke");
choice(9005,1);ackAll();check(has("sans.joke")&&!has("sans.answer"),"joke arrived");
choice(9007,1);ackAll();check(has("sans.answer"),"return joke");
reset();c.room=53;g.flag[60]=15;
copy([tag("page.53.SCR_TEXT_682","Here./%%",53)]);ackAll();c.scr_ue_nicecreamguy();
check(g.msc===9010,"receipt unlocks wrapper");choice(9011,0);check(g.msc===230 && c.mystring[0]==="base230","shop remains accessible");
choice(9011,1);ackAll();g.msc=0;g.hp=7;c.scr_ue_nicecreamguy();check(g.msc===0,"healthy customer");
g.hp=6;c.scr_ue_nicecreamguy();check(g.msc===9012,"injured customer");choice(9013,1);ackAll();
g.item.fill(2);choice(9015,1);ackAll();check(!has("vendor.claimed") && has("vendor.offered"),"full bag reservation");
g.item[3]=0;choice(9015,1);check(g.item[3]===17 && g.gold===40 && has("vendor.claimed"),"atomic gift before close");
g.item[4]=0;choice(9015,1);check(g.item[4]===0,"gift cannot be duplicated");
function family(kid,dad,obstructed) {
    reset();wall=obstructed;c.room=69;const d={x:78,y:164};actors.set(21,d);
    if(kid)d.ue_visitor={x:102,y:164};if(dad)actors.set(22,{x:50,y:130});
    choice(9023,1);ackAll();check(has("slime.turn") && has("kid.witness")===(kid&&!wall) &&
        has("dad.seen_turn")===(dad&&!wall),"independent family witnesses");
}
family(false,true,false);family(true,false,false);family(true,true,false);family(true,true,true);wall=false;
reset();c.room=51;g.flag[56]=1;g.ue_run.set("snowman.received",1);g.msc=0;c.scr_ue_nicesnowman();check(g.msc===0,"empty bag");
g.item[0]=16;c.scr_ue_nicesnowman();check(g.msc===9016,"present snow piece");
reset();c.room=68;choice(9015,1);ackAll();check(!has("vendor.claimed") && g.item.every(x=>x===0),"stale gift prompt in wrong room");
reset();c.room=69;choice(9023,1);ackAll();check(!has("slime.turn"),"absent daughter");
reset();g.ue_run.set("vendor.claimed",1);g.ue_run.set("pap.refused",1);const f={lines:[""],index:0};c.scr_ue_save(f);
c.scr_ue_start();c.scr_ue_load(f);check(has("vendor.claimed")&&has("pap.refused"),"round-trip");
for(const lines of [[],["END-UE1"],["UE-SNOW1","pap.warned"],["UE-SNOW1","pap.warned","bad","END-SNOW1"],
    ["UE-SNOW1","pap.warned","pap.warned","END-SNOW1"]]){
    c.scr_ue_start();c.scr_ue_load({lines,index:0});check(g.ue_run.size===0,"atomic legacy/corrupt input");}
function defeat(group, kind, hp, dead, hurtStage) {
    reset();c.id=810;c.room=306;g.ue_last_room=54;g.battlegroup=group;c.myself=0;c.killed=dead;
    c.object_index=kind;c.takedamage=4;c.ue_loss_handled=undefined;
    const survivor={object_index:kind===c.obj_mandog?c.obj_womandog:c.obj_mandog};
    g.monster=[1,1,1];g.monsterinstance=[810,survivor,{}];g.monsterhp=[hp,1,3];
    g.hurtanim=[hurtStage,0,0];
    c.scr_ue_loss();return survivor;
}
let survivor=defeat(36,c.obj_jerry,0,1,2);check(survivor.fight_saw_jerry && !survivor.fight_saw_ordinary,"Jerry classified");
g.monster[0]=0;check(c.scr_ue_turnline().includes("gap") && c.scr_ue_turnline()==="", "one Jerry status for two survivors");
survivor=defeat(6,99,0,1,2);check(survivor.fight_saw_ordinary && !survivor.fight_saw_jerry,"ordinary loss");
g.monster[0]=0;g.monster[1]=0;check(c.scr_ue_turnline().includes("opponent"), "remaining witness takes next status");
for(const params of [[6,99,1,1,2],[6,99,0,0,2],[6,99,0,1,0],[27,99,0,1,2]]) {
    survivor=defeat(...params);check(!("ue_loss_pending" in survivor), "exclude nonlethal, spared, scripted, boss");
}
survivor=defeat(25,c.obj_mandog,0,1,2);check(has("dog.saw_husband_die") && !has("dog.saw_wife_die"),"wife witnesses");
check(!("ue_loss_pending" in survivor),"no generic spouse reaction");g.monster[0]=0;g.monster[2]=0;
actors.set(819,survivor);c.id=819;let line=tag("page.fight.obj_womandog_277","Her words",-1);
c.id=820;copy([line]);c.stringno=0;c.originalstring="Her words";c.stringpos=1;
c.scr_ue_solo_delivery();check(c.scr_ue_turnline()==="","interrupted bubble");
c.stringpos=9;c.scr_ue_solo_delivery();check(c.scr_ue_turnline().includes("space") && c.scr_ue_turnline()==="", "spouse status");
survivor=defeat(25,c.obj_womandog,0,1,2);check(has("dog.saw_wife_die") && !has("dog.saw_husband_die"),"husband witnesses");
reset();c.room=50;c.x=0;c.y=0;g.interact=0;
Object.assign(c.obj_mainchara,{x:0,y:20,facing:2,cutscene:0,bbox_top:15,bbox_left:0,bbox_right:8});
Object.assign(c,{ue_gaze:0,ue_gaze_x:0,ue_gaze_y:20});wall=false;
for(let f=0;f<23;f++) c.scr_ue_gaze();
check(c.ue_gaze===23&&!has("sans.stare"),"gaze requires sustained mutual sight");
c.obj_mainchara.x=1;c.scr_ue_gaze();check(c.ue_gaze===-1&&!has("sans.stare"),"moving cancels gaze");
c.obj_mainchara.x=0;c.ue_gaze=0;wall=true;c.scr_ue_gaze();check(c.ue_gaze===-1,"wall cancels gaze");wall=false;c.ue_gaze=0;
for(let f=0;f<24;f++) c.scr_ue_gaze();copy(g.msg.slice(0,g.msg.indexOf("%%%")));ackAll();check(has("sans.stare"),"heard Sans after mutual gaze");
reset();c.room=306;g.ue_last_room=22;const loox={};actors.set(845,loox);
function looxBubble(){c.id=845;const b=tag("page.fight.obj_loox_205","Look.",-1);c.id=846;copy([b]);c.stringno=0;c.stringpos=5;c.originalstring="Look.";c.scr_ue_solo_delivery();}
looxBubble();check(loox.fight_loox===1 && !loox.ue_reply_pending,"timed bubble first exposure");
looxBubble();g.monster=[1,0,0];g.monsterhp=[1,0,0];g.monsterinstance=[loox,null,null];
check(c.scr_ue_turnline().includes("Loox") && c.scr_ue_turnline()==="","repeat bubble gets one spoken status");
for (const row of spec) {
    reset(); c.id=711; c.room=18; const subject={}; actors.set(712,subject);
    for (const [key,val] of Object.entries(row.wants)) {
        if (val==="0") continue;
        if(key.startsWith("fight.") || key==="flowey.firstmiss") subject[key.replace(".","_")]=1;
        else if(key==="flowey.prior") subject.ue_flowey_prior=1;
        else g.ue_run.set(key,1);
    }
    if(row.n===55) g.ue_run.set("door.joke_offer", 1);
    if(row.event.startsWith("page.")) check(c.scr_ue_select(events[row.event],712)===row.n, "priority D"+row.n);
    g.msg=[];const end=c.scr_ue_dialog(row.n,0);copy(g.msg.slice(0,end));
    check(end===row.pages.length && row.pages.every((p,i)=>c.mystring[i].includes(p)), "catalogue D"+row.n);
}
if (typeof print === "function") print("PASS " + count + " chapter assertions"); else console.log("PASS " + count + " chapter assertions");
