// Native frame state reconstructed from a Snowdin-route save at the Waterfall grass and approach.
Object.assign(c,{room_ruins6:11, room_water_waterfall:106, room_water4:86, room_water7:91, room_water_savepoint1:94, room_water11:95,
    room_water_nicecream:96, room_water_shoe:98});
Object.assign(c, {obj_dialoguer:7101, OBJ_WRITER:7102, snd_phone:7103, snd_play:()=>{},
    ue_call_frames:undefined, ue_call_box:undefined, ue_radio_box:undefined, cutscene:0, uncan:0,
    ue_original:[], ue_topic:undefined, ue_topic_room:0, ue_native_msc:0, ue_native_face:0,
    ue_native_emotion:0, ue_native_typer:0, ue_fear_level:undefined, ue_will_leave:undefined,
    ue_spare_turn:undefined, ue_spare_hp:undefined, obj_chilldrake:7104, obj_whimsun:7105,
    obj_froggit:7106, obj_snowdrake:7107,obj_icecap:7108,obj_lesserdoge:7109,
    SCR_TEXTTYPE:()=>{}, ds_map_delete:(map,k)=>map.delete(k), scr_monstersum:()=>g.monster.reduce((a,b)=>a+b,0)});
function checkpoint(room) {
    reset(); c.room=room; g.plot=room===86?106:108; g.inbattle=0;g.interact=0;
    g.flag[290]=1;g.flag[88]=4;g.flag[203]=16;g.flag[202]=21;
    g.ue_run.set("world.crossed",1);g.ue_run.set("dog.saw_wife_die",1);
    c.ue_call_box=undefined;c.ue_call_frames=undefined;c.ue_radio_box=undefined;
    c.ue_topic=undefined; c.ue_original=[];g.msc=0;c.cutscene=0;
}
function routeChoice(code,selection) {
    g.msc=code;g.choice=selection;
    check(c.scr_ue_topic_choice(),"writer accepts choice "+code);
    copy(g.msg.slice(0,g.msg.indexOf("%%%")));
}
function answerAndReport() {
    routeChoice(9211,0);check(contains("FOG")&&contains("Tell him"),"player can hear his memory and decide");
    ackAll();routeChoice(9213,0);check(!has("pap.told_posts")&&contains("WHICH POSTS"),"unsaid report has no receipt");
    ackAll();check(has("pap.told_posts")&&!has("pap.sent_report"),"tell Papyrus only");
}
for(const location of [86,91]){
    checkpoint(location); for(let i=0;i<23;i++) c.scr_ue_ring();
    check(g.msc===0,"quiet for first 23 frames at "+location);
    c.scr_ue_ring();check(g.msc===9210&&g.interact===1&&g.msg[0].includes("Answer"),"current checkpoint receives phone "+location);
    answerAndReport();routeChoice(9215,1);ackAll();
    check(has("pap.call_finished")&&!has("pap.sent_report"),"keep private");
    c.room=92;c.scr_ue_chase_event();check(c.ue_radio_box===undefined,"private call no radio");
}
checkpoint(91); c.cutscene=1;for(let i=0;i<30;i++) c.scr_ue_ring();
check(c.ue_call_frames===undefined,"forced scene has priority");c.cutscene=0;
g.flag[290]=0; c.scr_ue_ring();check(c.ue_call_frames===undefined,"ordinary mercy does not invent open-arms memory");
g.flag[290]=1;g.flag[67]=1;c.scr_ue_ring();check(c.ue_call_frames===undefined,"Papyrus must live");
g.flag[67]=0;g.flag[88]=1;c.scr_ue_ring();check(c.ue_call_frames===undefined,"no unsolicited call before phone access");
checkpoint(86);routeChoice(9211,1);ackAll();check(has("pap.call_finished")&&!has("pap.told_posts"),"let it ring");
checkpoint(86);routeChoice(9211,0);routeChoice(9213,1);ackAll();check(!has("pap.told_posts"),"stay quiet");
checkpoint(91);answerAndReport();routeChoice(9215,0);check(!has("pap.sent_report"),"unread transmission");
ackAll();check(has("pap.sent_report")&&!has("undyne.heard_report"),"sent voicemail, Undyne has yet to hear it");
c.room=92;c.scr_ue_chase_event();check(c.ue_radio_box!==undefined,"radio box at chase");
copy(g.msg.slice(0,g.msg.indexOf("%%%")));check(contains("posts"),"voiced check order");ackAll();
check(has("undyne.heard_report"),"delivered order");
const durable={lines:[""],index:0};c.scr_ue_save(durable);c.scr_ue_start();c.scr_ue_load(durable);
check(has("pap.sent_report")&&has("undyne.heard_report"),"new receipts survive save/load");
function menu(topic,room) {
    c.room=room;g.msc=0;g.typer=5;g.facechoice=0;g.faceemotion=0;g.ue_offer_topic=topic;
    copy(["native one/","native two/%%"]);
    check(contains(topic===9?"Listen":"Talk") && g.ue_offer_topic===0,"first interaction opens topics "+topic);
}
for(let topic=1;topic<=9;topic++) {
    menu(topic,topic===9?94:68);routeChoice(9201,0);
    check(c.mystring[0]==="native one/"&&c.mystring[1]==="native two/%%"&&g.msc===0,"native conversation restored "+topic);
}
menu(1,91);routeChoice(9201,1);check(contains("The fight"),"post-crossing Papyrus phone");
routeChoice(9203,0);check(contains("SCARED"),"Papyrus remembers being personally threatened");
menu(6,83);routeChoice(9201,1);routeChoice(9203,1);ackAll();check(has("kid.heard_worry"),"Kid heard fear personally");
menu(7,74);routeChoice(9201,1);routeChoice(9203,1);ackAll();check(has("library.note"),"leave local note");
menu(7,74);routeChoice(9201,1);routeChoice(9203,0);check(contains("still here"),"librarian recognizes note");
g.flag[52]=1;menu(2,73);routeChoice(9201,1);routeChoice(9203,1);ackAll();
check(has("posts.told.2")&&!has("posts.told.3"),"patrons cannot read each other's conversations");
menu(8,50);g.hp=4;routeChoice(9201,1);routeChoice(9203,1);ackAll();check(contains("leaning")&&has("sans.asked_help"),"injury matters on first talk");
for(const [selection,keep,drop] of [[0,"echo.wait","echo.ahead"],[1,"echo.ahead","echo.wait"]]){
    menu(9,94);routeChoice(9201,1);routeChoice(9203,selection);ackAll();check(has(keep)&&!has(drop),"flower remembers only last utterance");
}
reset();c.id=811;c.room=306;g.ue_last_room=46;g.battlegroup=32;c.myself=0;
g.monster=[1,0,0];g.monsterinstance=[c.id,0,0];g.monsterhp=[0,0,0];g.monstermaxhp=[20,0,0];g.hurtanim=[2,0,0];
for(let i=0;i<4;i++) c.scr_ue_dust();
check(has("dust.46.1")&&has("dust.46.3")&&!has("dust.46.4"),"dust persists in the box road and saturates");
g.msg=["routine"];c.scr_ue_intro();check(g.msg[0].includes("footprint"),"evidence gets first encounter status");
g.ue_last_room=48;g.msg=["routine"];c.scr_ue_intro();check(g.msg[0]==="routine","next room has clean snow");
g.ue_last_room=46;c.object_index=c.obj_chilldrake;g.monsterhp[0]=20;c.scr_ue_bubble();
check(g.msg[0].includes("hurt me")&&c.ue_will_leave===undefined,"Chilldrake's initial plea");
g.msg[0]="next";c.scr_ue_bubble();check(g.msg[0]==="next","no looping plea");
c.mercymod=0;g.monsterhp[0]=9;c.scr_ue_bubble();check(c.ue_will_leave===1&&c.mercymod===1000,"injury after local evidence opens mercy and exit");
const fleeing={object_index:c.obj_chilldrake,ue_will_leave:1,ue_retreating:0,instance_destroy(){g.monster[0]=0;}};
g.monsterinstance[0]=fleeing;check(c.scr_ue_retreat().includes("backs away")&&fleeing.ue_retreating===1&&c.scr_monstersum()===0,"last opponent leaves");
check(c.scr_ue_retreat()==="","no phantom second exit");
reset();c.room=306;g.ue_last_room=54;g.battlegroup=25;c.object_index=c.obj_womandog;c.myself=1;
g.monster=[1,1,0];g.monsterinstance=[888,c.id,0];g.monsterhp=[30,0,0];g.hurtanim=[0,2,0];c.killed=1;c.scr_ue_pair();
check(has("pair.dead.wife")&&!has("pair.spared.husband"),"dead spouse does not prove partner survived");
g.monster[1]=0;g.monsterhp[0]=30;g.monsterinstance[0]=c.id;c.object_index=c.obj_mandog;c.myself=0;c.killed=0;
g.ue_run.set("dog.saw_wife_die",1);g.turn=3;c.scr_ue_passage();
check(c.ue_spare_turn===3&&c.ue_spare_hp===30,"first Spare opens passage on later turn");
g.mercyuse=0;c.scr_ue_pair();g.flag[53]=1;c.room=73;
check(c.scr_ue_seat("husband")&&!c.scr_ue_seat("wife"),"only spared bereaved spouse returns");
reset();c.room=307;const controller={alarm:[]};c.ue_flowey_controller=controller;c.mystring=[];c.alarm=[];c.textspeed=1;
c.scr_replace_buttons_pc=s=>s;c.ue_flowey_last=-1;c.scr_ue_flowey_pages();
check(c.ue_delivery_count>=2&&c.mystring[c.ue_flowey_last].endsWith("/%%"),"all of Flowey's physical pages loaded");
c.halt=1;c.stringno=0;c.scr_ue_flowey_ack();check(!controller.ue_reply_read,"advancing an intermediate page keeps timer stopped");
c.halt=2;c.stringno=c.ue_flowey_last;c.scr_ue_flowey_ack();check(controller.ue_reply_read===1&&controller.alarm[6]===1,"final confirmation resumes the original attack");
for (const [topic,place,slot,code,choice,receipt] of [[10,11,9,9221,0,"tor.asked_stay"],[10,11,9,9221,1,"tor.ready"],[11,106,3,9223,0,"kid.asked_slow"],[11,106,3,9223,1,"kid.walk_together"]]) {
    reset(); c.room=place;g.ue_offer_topic=topic;g.msc=0;
    const native=Array.from({length:slot+1},(_,i)=>"line "+i+(i===slot?"/%%":"/"));
    copy(native);check(native.slice(0,slot).every((s,i)=>c.mystring[i]===s)&&c.mystring[slot]==="line "+slot+"/","keep native handoff speech");
    routeChoice(code,choice);ackAll();check(has(receipt),"spoken handoff "+receipt);
}
if (typeof print === "function") print("PASS " + count + " chapter and route assertions"); else console.log("PASS " + count + " chapter and route assertions");
