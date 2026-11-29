#!/usr/bin/env bash
# init.sh <car> [IPO...]: ui-only + headers patch init for the car's scripts (all, or the ones named), into $WORK/init/<IPO>.json.
set -euo pipefail
source "$(dirname "$0")/env.sh"
car=$1; shift
want=" $* "
cut -d'|' -f1 "$TOOL/cars/$car.txt" | while read -r b; do
  [ $# -eq 0 ] || [[ "$want" == *" $b "* ]] || continue
  src=$(src_ipo "$b")
  node "$CLI" patch init "$src" --ui-only --headers --location inpa -o "$WORK/init/$b.yaml" >/dev/null
  node "$TOOL/scripts/yaml2json.cjs" "$YAML" "$WORK/init/$b.yaml" "$WORK/init/$b.json" tojson
  echo "$b"
done
