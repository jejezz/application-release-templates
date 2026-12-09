#!/usr/bin/env bash
#
# Register this repo's skills with Claude Code for the current user:
# ~/.claude/skills/<name> -> <this repo>/skills/<name> (links, so a `git pull`
# here updates the skills everywhere). On Windows they are directory junctions:
# Git Bash's `ln -s` silently copies the folder instead.
#
#   tools/install_skills.sh            install / refresh links
#   tools/install_skills.sh --remove   remove the links
#
# A copy left by an earlier run is replaced when every file in it is some
# committed version from this repo; a folder with other content is left alone.
#
# Keep this clone somewhere permanent (e.g. ~/FlutterProject/application-release-templates).

set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$dest"

case "$(uname -s)" in MINGW* | MSYS* | CYGWIN*) windows=yes ;; *) windows= ;; esac

# cmd.exe, with Git Bash kept from rewriting /c and /J into paths.
win_cmd() { MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' cmd.exe /c "$@" >/dev/null; }

# Git Bash reports a junction as a symlink (-L) too; rmdir removes only the link.
remove_link() {
  if [ -n "$windows" ]; then win_cmd rmdir "$(cygpath -w "$1")"; else rm "$1"; fi
}

# Is every file in the folder $1 a committed version of skills/$2/<file>?
old_copy() {
  local file rel blob
  while IFS= read -r file; do
    rel="skills/$2/${file#"$1"/}"
    blob=$(git -C "$repo" hash-object --path="$rel" "$file")
    git -C "$repo" log --all --format= --raw --no-abbrev -- "$rel" | awk '{print $4}' | grep -qx "$blob" || return 1
  done < <(find "$1" -type f)
}

for dir in "$repo"/skills/*/; do
  name="$(basename "$dir")"
  link="$dest/$name"
  if [ "${1:-}" = "--remove" ]; then
    if [ -L "$link" ]; then remove_link "$link" && echo "removed $link"; fi
    continue
  fi
  if [ -L "$link" ]; then
    remove_link "$link"
  elif [ -e "$link" ]; then
    if [ -d "$link" ] && old_copy "$link" "$name"; then
      rm -rf "$link"
      echo "replacing the old copy at $link"
    else
      echo "skip $link — a real directory with other content is there, not a link from this repo" >&2
      continue
    fi
  fi
  if [ -n "$windows" ]; then
    win_cmd mklink /J "$(cygpath -w "$link")" "$(cygpath -w "${dir%/}")"
  else
    ln -s "${dir%/}" "$link"
  fi
  echo "linked $link -> ${dir%/}"
done
