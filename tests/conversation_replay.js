// The archive decompiler uses resource names for comparisons. Give the rehearsal the same stable room numbers.
Object.assign(c,{room_ruins2:7,room_ruins3:8,room_ruins4:9,room_ruins5:10,room_ruins7:12,
    room_ruins13:21,room_torhouse2:33,room_tundra_inn:71,room_water_onionsan:100,room_fire_hoteldoors:185});
for (const resource of (scripts.chat_profile+" "+scripts.chat_line).match(/\b(?:obj|spr|room)_\w+/g)||[]) {
    if (!(resource in c)) c[resource]=resource;
}
reset();c.id=301;c.room=12;g.plot=9;g.inbattle=0;g.interact=0;g.msg=["before/%%","%%%"];g.msc=214;
g.choice=1;g.hp=g.maxhp;g.faceemotion=1;g.facechoice=1;g.typer=4;
c.ue_chat_saved=[];
let box;
const saveCreate=c.instance_create;
c.instance_create=()=>{box={writer:{}};return box;};
c.object_index=c.obj_smallfrog;
check(c.scr_ue_chat_open() && box.writer.ue_chat_person==="frog_mercy" && g.interact===1,"actual native-facing frog entry");
check(box.ue_prior_pages[0]==="before/%%" && box.ue_prior_msc===214,"snapshot before opening");
check(!c.scr_ue_chat_open(),"modal owns the confirm press");
const target={myinteract:0};box.ue_chat_target=target;
function pickChat(code,pick) {
    c.ue_chat_person=box.writer.ue_chat_person;c.ue_chat_box=box;
    g.msc=code;g.choice=pick;
    check(c.scr_ue_chat_choice(),"owned menu "+code);
    copy(g.msg.slice(0,g.msg.indexOf("%%%")));
}
pickChat(9301,1);check(has("chat.met.frog_mercy") && !target.myinteract,"questions bypass native ACT");
pickChat(9303,0);check(!has("chat.asked.frog_mercy"),"unread answer cannot become a follow-up");
ackAll();check(has("chat.asked.frog_mercy"),"final page delivered to the right frog");
pickChat(9305,0);pickChat(9301,0);check(box.ue_chat_resume && target.myinteract===0,"defer real talk until custom writer closes");
Object.assign(c,box);c.scr_ue_chat_close();check(g.interact===0&&target.myinteract===1&&g.msg[0]==="before/%%"&&g.choice===1&&g.msc===214&&g.facechoice===1&&g.typer===4,"native action and original state restored");
c.instance_create=saveCreate;
function cleanWords(s){return s.replace(/\\(?:[FTE].)/g,"").replace(/\*/g,"").replace(/[&|]/g," ").replace(/\s+/g," ").trim();}
const allKeys=new Set();
for(const voice of voices){
    reset();g.hp=g.maxhp;c.room=7;g.ue_offer_topic=0;
    box={writer:{ue_chat_person:voice.key},ue_chat_target:target,ue_chat_room:c.room};
    c.scr_ue_chat_menu(voice.key,0);
    check(cleanWords(g.msg.slice(0,-2).join(" ").replace(/\//g,"")).includes(voice.hello),"first greeting "+voice.key);
    pickChat(9301,1);
    check(contains(voice.ask)&&contains(voice.reminder),"two authored questions "+voice.key);
    pickChat(9303,0);ackAll();pickChat(9305,0);pickChat(9301,1);pickChat(9303,0);
    check(cleanWords(c.mystring.join(" ").replace(/\//g,"")).includes(voice.followup),"follow-up "+voice.key);
    pickChat(9305,0);pickChat(9301,1);pickChat(9303,1);
    check(cleanWords(c.mystring.join(" ").replace(/\//g,"")).includes(voice.information),"reusable information "+voice.key);
    pickChat(9305,1);check(!box.ue_chat_resume,"goodbye has no side effect "+voice.key);
    c.scr_ue_chat_menu(voice.key,0);
    check(cleanWords(g.msg.slice(0,-2).join(" ").replace(/\//g,"")).includes(voice.again),"return greeting "+voice.key);
    allKeys.add("chat.met."+voice.key);allKeys.add("chat.asked."+voice.key);
}
for(const k of allKeys) g.ue_run.set(k,1);
g.ue_run.set("pap.sent_report",1);
const transcriptSave={lines:[""],index:0};c.scr_ue_save(transcriptSave);c.scr_ue_start();c.scr_ue_load(transcriptSave);
check([...allKeys].every(has)&&has("pap.sent_report"),"full cast and historical keys survive one long save");
c.object_index=c.obj_smallfrog;c.room=21;c.x=460;check(c.scr_ue_chat_profile()==="frog_color","color frog");
c.x=340;check(c.scr_ue_chat_profile()==="frog_screen","same object, different frog");
c.object_index=c.obj_temnpc;for(const [x,who] of [[145,"tem_one"],[180,"tem_neighbor"],[213,"tem_two"],[246,"bob"],[393,"tem_fan"],[450,"tem_parent"]]){
    c.x=x;check(c.scr_ue_chat_profile()===who,"Tem village physical identity "+x);
}
c.object_index=c.obj_chairiel;c.chair=1;check(c.scr_ue_chat_profile()==="","empty chair never speaks");
c.object_index=c.obj_readable_room1;c.room=71;c.degree=8;check(c.scr_ue_chat_profile()==="","inn decoy stays silent");
c.object_index=c.obj_npc_room;c.room=89;c.sprite_index=-7;check(c.scr_ue_chat_profile()==="","shared bench stays a bench");
g.ue_run.set("dog.saw_wife_die",1);check(cleanWords(c.scr_ue_chat_line("dogamy",2)).includes("that side"),"grief overrides casual return greeting");
check(cleanWords(c.scr_ue_chat_line("dogaressa",2)).includes("where you stood"),"other dog's knowledge stays separate");
g.language="ja";g.interact=0;c.object_index=c.obj_townnpc_icewolf;check(!c.scr_ue_chat_open(),"native localization fallback");
if (typeof print === "function") print("PASS "+voices.length+" conversation profiles; "+count+" combined assertions"); else console.log("PASS "+voices.length+" conversation profiles; "+count+" combined assertions");
