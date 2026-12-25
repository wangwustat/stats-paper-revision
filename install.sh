#!/usr/bin/env bash
set -euo pipefail

# install.sh — install the skills in this repository into an agent skills directory.
#
# Usage:
#   ./install.sh link                 # symlink skills into the detected skills dir
#   ./install.sh copy                 # copy skills into the detected skills dir
#   ./install.sh link --dest PATH     # override the destination
#   ./install.sh link --source PATH   # override the source (default ./skills)
#
# Expected repo layout:
#   ./skills/<skill-name>/SKILL.md
#
# The destination is detected in this order, and the first that exists wins:
#   $AGENT_SKILLS_DIR, $CODEX_HOME/skills, ~/.codex/skills, ~/.agents/skills,
#   ~/.workbuddy/skills
# Use --dest to override.

MODE="${1:-}"
shift || true

if [[ "$MODE" != "link" && "$MODE" != "copy" ]]; then
  echo "Usage: $0 <link|copy> [--dest PATH] [--source PATH]"
  exit 2
fi

DEST=""
SOURCE="$(pwd)/skills"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dest)   DEST="$2"; shift 2 ;;
    --source) SOURCE="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: $0 <link|copy> [--dest PATH] [--source PATH]"
      exit 0
      ;;
    *) echo "Unknown argument: $1" >&2; exit 2 ;;
  esac
done

detect_skills_dir() {
  if [[ -n "${AGENT_SKILLS_DIR:-}" ]]; then
    echo "${AGENT_SKILLS_DIR%/}"; return
  fi
  if [[ -n "${CODEX_HOME:-}" && -d "${CODEX_HOME%/}/skills" ]]; then
    echo "${CODEX_HOME%/}/skills"; return
  fi
  for d in "$HOME/.codex/skills" "$HOME/.agents/skills" "$HOME/.workbuddy/skills"; do
    if [[ -d "$d" ]]; then echo "$d"; return; fi
  done
  echo "$HOME/.codex/skills"
}

if [[ -z "$DEST" ]]; then
  DEST="$(detect_skills_dir)"
fi

if [[ ! -d "$SOURCE" ]]; then
  echo "Error: source skills directory not found: $SOURCE" >&2
  exit 1
fi

mkdir -p "$DEST"

echo "Installing skills from: $SOURCE"
echo "Into:                   $DEST"
echo "Mode:                   $MODE"

shopt -s nullglob
found_any=false
for d in "$SOURCE"/*; do
  [[ -d "$d" ]] || continue
  [[ -f "$d/SKILL.md" ]] || continue
  found_any=true
  name="$(basename "$d")"
  target="$DEST/$name"

  if [[ -e "$target" || -L "$target" ]]; then
    rm -rf "$target"
  fi

  if [[ "$MODE" == "link" ]]; then
    ln -s "$d" "$target"
    echo "LINKED: $name"
  else
    cp -R "$d" "$target"
    echo "COPIED: $name"
  fi
done

if ! $found_any; then
  echo "Warning: no skills found in $SOURCE (expected subdirs containing SKILL.md)" >&2
  exit 1
fi

cat <<EOF

Done. Restart the agent so the skills are reloaded.
EOF
