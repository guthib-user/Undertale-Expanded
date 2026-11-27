#!/usr/bin/env bash
# Run a tiny 64-bit probe through the real launcher without opening a desktop or game save.
set -eu
project=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
mkdir -p "$stage/game" "$stage/profile"
cp -- "$project/tools/play-snowdin.sh" "$stage/Play.sh"
touch "$stage/profile/test-profile"
cat > "$stage/game/runner" <<'PROBE'
#!/usr/bin/env bash
set -eu
test "$PWD" = /tmp/ue-game
test -e "$HOME/test-profile"
test "$XDG_CONFIG_HOME" = "$HOME/.config"
test -z "${SteamAppId:-}"
test -x ./runner
mkdir -p "$XDG_CONFIG_HOME"
echo private > "$XDG_CONFIG_HOME/launcher-probe"
PROBE
chmod +x "$stage/game/runner"
DISPLAY="${DISPLAY:-:0}" UE_PLAYTEST_PROFILE="$stage/profile" SteamAppId=123 "$stage/Play.sh"
test "$(cat "$stage/profile/.config/launcher-probe")" = private
echo "PASS isolated profile, mounted game, config write and Steam environment"
