#!/bin/bash
# History-only clones (no file contents, no checkout) of the sample repos.
# Usage: explore/clone_sample.sh data/interim/sample_252.txt
set -u
DEST=data/raw/clones
mkdir -p "$DEST"
clone() {
  local name="$1" dir="$DEST/${1/\//__}.git"
  [ -d "$dir" ] && return 0
  if ! GIT_TERMINAL_PROMPT=0 git clone -q --bare --filter=blob:none \
       "https://github.com/$name.git" "$dir" 2>/dev/null; then
    echo "FAILED $name"; rm -rf "$dir"
  fi
}
export -f clone; export DEST
xargs -P 6 -I{} bash -c 'clone "$@"' _ {} < "$1"
