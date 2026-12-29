#!/bin/sh
set -eu

BASE="/storage/renpy"

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 /path/to/game"
    exit 1
fi

GAME_DIR="$(realpath "$1")"

if [ ! -d "$GAME_DIR/game" ]; then
    echo "Invalid Ren'Py game directory: $GAME_DIR"
    exit 1
fi

VERSION="${R36S_RUNTIME:-auto}"

if [ "$VERSION" = "auto" ]; then
    VERSION=8

    if [ -d "$GAME_DIR/lib" ]; then
        if find "$GAME_DIR/lib" \
            \( -name 'python27.dll' \
            -o -name 'pythonlib2.7' \
            -o -name 'py2-*' \) \
            -print -quit | grep -q .; then
            VERSION=7
        fi
    fi
fi

case "$VERSION" in
    7)
        RUNTIME="$BASE/runtime/renpy-7.8.7-sdkarm"
        VARIANT="pc"
        ;;
    8)
        RUNTIME="$BASE/runtime/renpy-8.6.2-sdkarm"
        VARIANT="small pc"
        ;;
    *)
        echo "Invalid runtime: $VERSION"
        exit 1
        ;;
esac

if [ ! -x "$RUNTIME/renpy.sh" ]; then
    echo "Runtime not found: $RUNTIME"
    exit 1
fi

GAME_NAME="$(basename "$GAME_DIR")"
SAVE_DIR="/storage/roms/renpy/Saves/$GAME_NAME"

mkdir -p "$SAVE_DIR"

export SDL_VIDEODRIVER=wayland
export SDL_AUDIODRIVER=alsa
export RENPY_RENDERER=gles2
export RENPY_VARIANT="${RENPY_VARIANT:-$VARIANT}"
export R36S_CENTRALIZED_SAVES=1
export R36S_NATIVE_PORT=1

echo "Game: $GAME_NAME"
echo "Runtime: Ren'Py $VERSION"
echo "Variant: $RENPY_VARIANT"
echo "Saves: $SAVE_DIR"

exec "$RUNTIME/renpy.sh" \
    --savedir "$SAVE_DIR" \
    "$GAME_DIR"
