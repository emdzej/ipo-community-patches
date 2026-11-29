#!/usr/bin/env bash
# build.sh <car> [IPO...]: EN + PL patches for the car's scripts (all, or the ones named), each applied and verified.
# Output: $WORK/out/<IPO>.<lang>.emdzej.patch.yaml and the patched IPOs (never commit those).
set -euo pipefail
source "$(dirname "$0")/env.sh"
car=$1; shift
want=" $* "
fail=0
while IFS='|' read -r b d; do
  [ $# -eq 0 ] || [[ "$want" == *" $b "* ]] || continue
  src=$(src_ipo "$b"); O="$WORK/out"
  [ -f "$WORK/init/$b.json" ] || { echo "$b: no init, run init.sh $car" >&2; fail=1; continue; }
  for L in en pl; do
    python3 -I -B "$TOOL/scripts/gen.py" "$WORK/init/$b.json" "$MEM" $L "$O/$b.$L.json" | sed "s/^/$b /"
    python3 -I -B "$TOOL/scripts/menufix.py" "$O/$b.$L.json" $L "$TOOL/menu_short.txt"
    python3 -I -B "$TOOL/scripts/desc.py" "$O/$b.$L.json" $L "$d" "$REPO/patches/inpa/sgdat/$b.$L.emdzej.patch.yaml"
    node "$TOOL/scripts/yaml2json.cjs" "$YAML" "$O/$b.$L.json" "$O/$b.$L.emdzej.patch.yaml"
    node "$CLI" patch apply "$src" "$O/$b.$L.emdzej.patch.yaml" --dry-run >/dev/null
    node "$CLI" patch apply "$src" "$O/$b.$L.emdzej.patch.yaml" -o "$O/$b.$L.IPO" >/dev/null
    r=$(node "$TOOL/scripts/verify.mjs" "$PARSER" "$src" "$O/$b.$L.IPO" "$WORK/init/$b.json")
    echo "$b $L $r"
    [[ "$r" == *"code identical: true"*"non-ui changed: 0"* ]] || { echo "$b $L: VERIFY FAILED" >&2; fail=1; }
  done
done < "$TOOL/cars/$car.txt"
exit $fail
