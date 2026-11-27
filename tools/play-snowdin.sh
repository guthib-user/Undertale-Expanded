#!/usr/bin/env bash
# Launch a private Linux copy using a game-specific, writable home directory.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd -P)
profile_dir=${UE_PLAYTEST_PROFILE:-"$here/profile"}
mkdir -p -- "$profile_dir"
profile_dir=$(realpath -- "$profile_dir")
case "$profile_dir" in "$HOME"|/) echo "Choose a dedicated playtest profile." >&2; exit 2;; esac
if [[ -z ${DISPLAY:-} ]]; then echo "Start this launcher in your graphical desktop session." >&2; exit 2; fi
params=(--die-with-parent --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp
        --ro-bind /tmp/.X11-unix /tmp/.X11-unix --ro-bind "$here/game" /tmp/ue-game
        --bind "$profile_dir" "$HOME" --chdir /tmp/ue-game
        --setenv XDG_CONFIG_HOME "$HOME/.config" --setenv XDG_DATA_HOME "$HOME/.local/share"
        --setenv XDG_CACHE_HOME "$HOME/.cache" --setenv LD_LIBRARY_PATH /tmp/ue-game/lib:/tmp/ue-game/compat
        --unsetenv SteamAppId --unsetenv SteamGameId --unsetenv LD_PRELOAD)
auth_file=${XAUTHORITY:-"$HOME/.Xauthority"}
if [[ -r $auth_file ]]; then params+=(--ro-bind "$auth_file" /tmp/ue-game-xauthority --setenv XAUTHORITY /tmp/ue-game-xauthority); fi
for device in /dev/dri /dev/snd /dev/input; do
    if [[ -d $device ]]; then params+=(--dev-bind "$device" "$device"); fi
done
exec bwrap "${params[@]}" /tmp/ue-game/runner
