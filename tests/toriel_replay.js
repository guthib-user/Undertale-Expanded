// The verifier supplies reviewed native insertions. Their syntax is shared by
// GML and JS. Stand-ins model the message array and line-oriented file API.
function check(ok, message) {
    if (!ok) throw new Error(message);
}
function run(role, context) {
    Function(...Object.keys(context), edits[role])(...Object.values(context));
}
const state = {};
run("init", {global: state});
const writer = {};
run("lesson", {iii: writer});
function confirm(instance, page) {
    run("writer", {global: state, id: instance, stringno: page,
        ue_tor_dummy_page: instance.ue_tor_dummy_page,
        variable_instance_exists: (actor, key) => key in actor});
}
confirm({}, 2);
confirm(writer, 1);
check(state.ue_tor_dummy === 0, "wrong owner or unfinished page earned receipt");
confirm(writer, 2);
check(state.ue_tor_dummy === 1, "completed TALK missing");
const vanilla = ["hello/", "injury/", "two/", "three/", "four/", "five/", "come/%%", "%%%"];
for (const language of ["en", "ja"]) {
    for (const hp of [1, 3, 4, 19, 20]) {
        for (const memory of [0, 1]) {
            const msg = vanilla.slice();
            run("home", {global: {msg, language, hp, ue_tor_dummy: memory},
                string_length: s => s.length,
                string_delete: (s, pos, n) => s.slice(0, pos-1) + s.slice(pos-1+n)});
            if (language !== "en" || !memory) {
                check(JSON.stringify(msg) === JSON.stringify(vanilla), "fallback changed");
                continue;
            }
            const urgent = hp < 4;
            const added = urgent ? msg.slice(2, 3) : msg.slice(7, 9);
            const plain = added.join(" ").replace(/\/%%|\/|\*|&/g, " ").replace(/\s+/g, " ").trim();
            check(plain === words[urgent ? "D120" : "D091"], "catalogue mismatch");
            if (urgent) msg.splice(2, 1);
            else { msg.splice(7, 2); msg[6] += "%%"; }
            check(JSON.stringify(msg) === JSON.stringify(vanilla), "original continuation changed");
        }
    }
}
function save(value) {
    let out = "";
    run("save", {global: {ue_tor_dummy: value}, myfileid: 1,
        ossafe_file_text_write_string: (_, s) => { out += s; },
        ossafe_file_text_writeln: () => { out += "\n"; }});
    // The unmodified save prefix ends with time, without a final newline.
    check(out.startsWith("\n"), "trailer joined native time field");
    return out.trim().split("\n");
}
function load(lines) {
    let i = 0;
    run("init", {global: state});
    run("load", {global: state, myfileid: 1,
        ossafe_file_text_eof: () => i >= lines.length,
        ossafe_file_text_read_string: () => lines[i],
        ossafe_file_text_readln: () => { i++; }});
    return state.ue_tor_dummy;
}
const early = save(0), late = save(1);
check(load(late) === 1 && load(early) === 0 && load(late) === 1, "slot rewind leaked");
for (const broken of [[], late.slice(0,-1), ["UE1","1","other=1","END-UE1"], ["UE1","99"]])
    check(load(broken) === 0, "legacy or invalid trailer supplied a memory");
