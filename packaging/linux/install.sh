#!/bin/sh
# Installs The Fuck for the current user.
#
#   ./install.sh            install the bundled binary and enable the hook
#   ./install.sh --uninstall   remove the hook again
#
# No compiler and no Python needed: the binary is in this folder.
set -eu

PREFIX="${PREFIX:-$HOME/.local}"
BIN_DIR="$PREFIX/bin"
MARKER="# >>> thefuck >>>"
END_MARKER="# <<< thefuck <<<"
SOURCE_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
BINARY="$SOURCE_DIR/thefuck"

usage() {
    echo "usage: $0 [--uninstall] [--no-hook]" >&2
    exit 2
}

uninstall=0
add_hook=1
for arg in "$@"; do
    case "$arg" in
        --uninstall) uninstall=1 ;;
        --no-hook) add_hook=0 ;;
        -h|--help) usage ;;
        *) usage ;;
    esac
done

config_files() {
    for candidate in "$HOME/.bashrc" "$HOME/.zshrc"; do
        if [ -f "$candidate" ]; then
            echo "$candidate"
        fi
    done
    fish_config="$HOME/.config/fish/config.fish"
    if [ -f "$fish_config" ]; then
        echo "$fish_config"
    fi
}

hook_line() {
    case "$1" in
        *fish*) echo "thefuck --alias | source" ;;
        *) echo 'eval "$(thefuck --alias)"' ;;
    esac
}

remove_hook() {
    file="$1"
    if ! grep -qF "$MARKER" "$file" 2>/dev/null; then
        return
    fi
    tmp=$(mktemp)
    awk -v begin="$MARKER" -v end="$END_MARKER" '
        $0 == begin { skip = 1; next }
        $0 == end { skip = 0; next }
        !skip { print }
    ' "$file" > "$tmp"
    cat "$tmp" > "$file"
    rm -f "$tmp"
    echo "  - removed the thefuck block from $file"
}

add_hook_to() {
    file="$1"
    if grep -qF "$MARKER" "$file" 2>/dev/null; then
        echo "  - $file already has the thefuck block"
        return
    fi
    {
        echo ""
        echo "$MARKER"
        hook_line "$file"
        echo "$END_MARKER"
    } >> "$file"
    echo "  - added the thefuck block to $file"
}

if [ "$uninstall" -eq 1 ]; then
    for file in $(config_files); do
        remove_hook "$file"
    done
    echo "  - config stays in ${XDG_CONFIG_HOME:-$HOME/.config}/thefuck"
    echo "  - binaries are left in $BIN_DIR (remove them by hand if you want)"
    exit 0
fi

if [ ! -f "$BINARY" ]; then
    echo "thefuck binary not found next to install.sh" >&2
    exit 1
fi

mkdir -p "$BIN_DIR"
install -m 0755 "$BINARY" "$BIN_DIR/thefuck"
echo "  - installed $BIN_DIR/thefuck"

case ":$PATH:" in
    *":$BIN_DIR:"*) ;;
    *) echo "  ! $BIN_DIR is not on your PATH, add it to use thefuck" ;;
esac

if [ "$add_hook" -eq 1 ]; then
    files=$(config_files)
    if [ -z "$files" ]; then
        echo "  ! no ~/.bashrc, ~/.zshrc or fish config found; add this line yourself:"
        echo "      $(hook_line bash)"
    else
        for file in $files; do
            add_hook_to "$file"
        done
    fi
fi

echo ""
echo "The Fuck is installed. Open a new shell and type: fuck"
echo "To remove the hook again: ./install.sh --uninstall"
