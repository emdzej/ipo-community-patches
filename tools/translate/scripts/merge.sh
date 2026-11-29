#!/usr/bin/env bash
# merge.sh: apply fixup.py to the chunks and the memory, then fold the chunks into the memory.
set -euo pipefail; shopt -s nullglob
source "$(dirname "$0")/env.sh"
python3 -I -B "$TOOL/scripts/fixup.py" "$MEM" "$WORK"/chunks/*.tm
python3 -I -B "$TOOL/scripts/merge.py" "$MEM" "$WORK"/chunks/*.tm
