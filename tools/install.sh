#!/usr/bin/env bash
set -euo pipefail

MARKER=".openclaw-india"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
DEST="$HOME/.openclaw/skills"
AREAS=()
LIST=0
DRY_RUN=0
SRC_DIRS=()
INSTALLED=0
REPLACED=0
SKIPPED=0

usage() {
  cat <<'EOF'
Usage: tools/install.sh [--dest DIR] [--area AREA ...] [--list] [--dry-run]

Copies the India skills into OpenClaw's shared skills folder.

  --dest DIR    target folder (default: $HOME/.openclaw/skills)
  --area AREA   install only this area; repeat for more areas
  --list        print each area with its skill count, then exit
  --dry-run     print what would change, change nothing
EOF
}

die() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dest)
      [[ $# -ge 2 ]] || die "--dest needs a folder"
      DEST="$2"
      shift 2
      ;;
    --area)
      [[ $# -ge 2 ]] || die "--area needs a name"
      AREAS+=("$2")
      shift 2
      ;;
    --list)
      LIST=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h | --help)
      usage
      exit 0
      ;;
    *)
      usage >&2
      die "unknown option: $1"
      ;;
  esac
done

collect_skills() {
  local skill
  for skill in "$1"/*/; do
    skill="${skill%/}"
    if [[ -f "$skill/SKILL.md" ]]; then
      SRC_DIRS+=("$skill")
    fi
  done
}

skill_count() {
  local n=0 skill
  for skill in "$1"/*/; do
    if [[ -f "$skill/SKILL.md" ]]; then
      n=$((n + 1))
    fi
  done
  printf '%s\n' "$n"
}

if [[ $LIST -eq 1 ]]; then
  for area in "$SKILLS_DIR"/*/; do
    area="${area%/}"
    if [[ -d "$area" ]]; then
      printf '%-24s %s\n' "$(basename "$area")" "$(skill_count "$area")"
    fi
  done
  exit 0
fi

if [[ ${#AREAS[@]} -eq 0 ]]; then
  for area in "$SKILLS_DIR"/*/; do
    area="${area%/}"
    if [[ -d "$area" ]]; then
      collect_skills "$area"
    fi
  done
else
  for area in "${AREAS[@]}"; do
    [[ -d "$SKILLS_DIR/$area" ]] || die "unknown area: $area (see --list)"
    collect_skills "$SKILLS_DIR/$area"
  done
fi

[[ ${#SRC_DIRS[@]} -gt 0 ]] || die "no skills found under $SKILLS_DIR"

install_skill() {
  local src="$1" name target action
  name="$(basename "$src")"
  target="$DEST/$name"

  if [[ -e "$target" ]]; then
    if [[ ! -f "$target/$MARKER" ]]; then
      printf 'warning: skip %s: %s exists and is not from this repo\n' "$name" "$target" >&2
      SKIPPED=$((SKIPPED + 1))
      return
    fi
    action="replace"
  else
    action="install"
  fi

  if [[ $DRY_RUN -eq 1 ]]; then
    printf 'would %s %s -> %s\n' "$action" "$name" "$target"
  else
    mkdir -p "$DEST"
    if [[ "$action" == "replace" ]]; then
      rm -rf "$target"
    fi
    cp -R "$src" "$target"
    printf 'Installed by tools/install.sh from openclaw-india.\n' > "$target/$MARKER"
    if [[ "$action" == "replace" ]]; then
      printf 'replaced %s\n' "$name"
    else
      printf 'installed %s\n' "$name"
    fi
  fi

  if [[ "$action" == "replace" ]]; then
    REPLACED=$((REPLACED + 1))
  else
    INSTALLED=$((INSTALLED + 1))
  fi
}

for src in "${SRC_DIRS[@]}"; do
  install_skill "$src"
done

if [[ $DRY_RUN -eq 1 ]]; then
  printf 'Dry run: %d to install, %d to replace, %d to skip, into %s\n' \
    "$INSTALLED" "$REPLACED" "$SKIPPED" "$DEST"
else
  printf 'Done: %d installed, %d replaced, %d skipped, into %s\n' \
    "$INSTALLED" "$REPLACED" "$SKIPPED" "$DEST"
  if [[ ${#SRC_DIRS[@]} -gt 200 ]]; then
    printf 'OpenClaw loads at most 200 skills per folder by default. To load all of them, run:\n'
    printf '  openclaw config set skills.limits.maxCandidatesPerRoot 5000\n'
    printf '  openclaw config set skills.limits.maxSkillsLoadedPerSource 5000\n'
  fi
  printf 'Start a new OpenClaw session, or run: openclaw gateway restart\n'
fi
