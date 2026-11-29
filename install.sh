#!/usr/bin/env sh
# inkhook installer. Usage: ./install.sh [claude|codex|opencode|all]
set -eu
target="${1:-claude}"
here="$(cd "$(dirname "$0")" && pwd)"

copy_to() {
  mkdir -p "$1"
  cp -r "$here"/skills/* "$1"/
  echo "installed skills to $1"
}

case "$target" in
  claude)   copy_to "$HOME/.claude/skills" ;;
  codex)    copy_to "$HOME/.codex/skills" ;;
  opencode) copy_to "$HOME/.config/opencode/skills" ;;
  all)      copy_to "$HOME/.claude/skills"; copy_to "$HOME/.codex/skills"; copy_to "$HOME/.config/opencode/skills" ;;
  *) echo "unknown target: $target (use claude, codex, opencode or all)" >&2; exit 2 ;;
esac

mkdir -p "$HOME/.inkhook/voice"
[ -f "$HOME/.inkhook/voice.md" ] || cp "$here/templates/voice.md" "$HOME/.inkhook/voice.md"
echo "state folder ready at $HOME/.inkhook (add 4 or more past posts to $HOME/.inkhook/voice/)"
