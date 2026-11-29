#!/usr/bin/env bash
# prep.sh <car> <tag> [chunk size] [IPO...]: unique strings/labels the memory lacks, as $WORK/chunks/<tag>-NN.txt.
set -euo pipefail
source "$(dirname "$0")/env.sh"
car=$1; tag=$2; n=${3:-450}; shift 2; [ $# -gt 0 ] && shift
ipos=("$@"); [ ${#ipos[@]} -gt 0 ] || ipos=($(cut -d"|" -f1 "$TOOL/cars/$car.txt"))
python3 -I -B "$TOOL/scripts/prep.py" "$MEM" "$WORK/init" "$WORK/chunks/$tag-" "$n" "${ipos[@]}"
