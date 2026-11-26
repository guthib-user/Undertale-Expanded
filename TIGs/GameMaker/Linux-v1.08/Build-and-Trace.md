# Reproduce the Linux Steam v1.08 native trace

The reference target is the installed Linux Steam archive `assets/game.unx` with SHA-256 `cd6dfa453ce9f1122cbd764921f9baa7f4289470717998a852b8f6ca8d6bb334`. The tool used for the trace and round trip is the Ubuntu x64 CLI from [UndertaleModTool 0.9.2.0](https://github.com/UnderminersTeam/UndertaleModTool/releases/tag/0.9.2.0). Other builds need their own fingerprint, symbol mapping and control runs.

From the repository root, adjust the CLI path for your unpacked copy. The verifier needs Python 3.11 or newer.

```sh
UTCLI="$PWD/tools-local/utmt/UndertaleModCli"
UTROOT="$HOME/.local/share/Steam/steamapps/common/Undertale"
UTDATA="$UTROOT/assets/game.unx"
sha256sum "$UTDATA"
python3 undertale_reaction_lab.py --check
python3 -m unittest discover -s tests -v
python3 tests/verify_floor_patch.py "$UTCLI" "$UTDATA"
```

The verifier creates a temporary output, dumps the original and patched home Step and the companion music/visual event used as a control, checks both unique anchors, and checks the clean input digest again. A missing anchor means the patch needs inspection against this build. Look for a text mismatch, a changed decompiler version or a second occurrence. A CLI exit code alone cannot prove the intended branch was compiled.

## Inspect and build a private launch copy

```sh
mkdir -p private/trace build
"$UTCLI" dump "$UTDATA" -o private/trace \
  -c gml_Object_obj_papyrusboss_Step_0 \
  -c gml_Object_obj_papyrus_houseoutside_Alarm_0 \
  -c gml_Object_obj_papyrus_houseoutside_Step_1
python3 tests/verify_floor_patch.py "$UTCLI" "$UTDATA" --output build/floor.unx
"$UTCLI" info build/floor.unx
```

For additional traces substitute the exact code entry names given in each cast guide. Keep the private dump out of Git. To perform an on-screen test, copy the **whole game directory** into a fresh ignored private folder, replace only that private copy’s `assets/game.unx` with `build/floor.unx`, and launch its supplied runner from that copy with a disposable save profile. Check the target path and input hash before replacing any archive. Confirm the working directory, display, native runner dependencies and profile path with a clean launch first. Keep one control copy on the pristine archive.

Capture the moment of divergence, the next room, and a return visit. Success at reopening/decompiling proves the bytecode was produced. A playable test additionally needs working input, correct line breaks, ordinary cleanup, good audio, and an eligible save. If a scene cannot be reached, verify the baseline route and actor’s Create guards before changing the adapter.

## For another platform or game build

Inventory the platform archive, file hash and toolchain. Dump the same logical handlers and compare semantics before porting anchors. Give its own verifier the baseline hash and an unaffected control event. Distribute patch sources and original additions only. A player’s installation supplies the original assets. The replay lab runs offline with Python’s standard library; shipping a native content branch adds no service login or model runtime.
