# Sourced by the shell scripts: resolves every path from the tool folder and env.
#   INPA_DIR   INPA install (default ~/Downloads/inpa); scripts are read from $INPA_DIR/EC-APPS/INPA/SGDAT
#   INPAX_DIR  inpax checkout (default: inpax next to this repo); falls back to a global `inpax` CLI
#   WORK       work folder (default tools/translate/work, gitignored)
#   MEM        translation memory (default memory/e46.tm.py)
TOOL="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPO="$(cd "$TOOL/../.." && pwd)"
INPA_DIR="${INPA_DIR:-$HOME/Downloads/inpa}"
SGDAT="$INPA_DIR/EC-APPS/INPA/SGDAT"
WORK="${WORK:-$TOOL/work}"
MEM="${MEM:-$TOOL/memory/e46.tm.py}"
INPAX_DIR="${INPAX_DIR:-$REPO/../inpax}"
if [ -f "$INPAX_DIR/apps/cli/dist/index.js" ]; then CLI="$INPAX_DIR/apps/cli/dist/index.js"
elif command -v inpax >/dev/null; then CLI="$(node -e 'console.log(require("fs").realpathSync(process.argv[1]))' "$(command -v inpax)")"
else echo "inpax not found: set INPAX_DIR or install the inpax CLI" >&2; exit 1; fi
# The yaml package and the IPO parser, resolved from the CLI's own package.
read -r YAML PARSER < <(node "$TOOL/scripts/resolve.cjs" "$CLI")
# src_ipo NAME: the script's path in SGDAT, any case.
src_ipo() { local f; f=$(ls "$SGDAT" | grep -i "^$1\.ipo$" | head -1); [ -n "$f" ] || { echo "$1: not in $SGDAT" >&2; return 1; }; echo "$SGDAT/$f"; }
mkdir -p "$WORK/init" "$WORK/chunks" "$WORK/out"
