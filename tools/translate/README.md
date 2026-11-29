# Translating INPA scripts (English and Polish)

This folder holds the pipeline behind the `<IPO>.en.emdzej` and `<IPO>.pl.emdzej` patches in `patches/inpa/sgdat/`. It covers:
- the shared translation memory (`memory/e46.tm.py`);
- the review fixes;
- the scripts that turn the memory into patch files, apply them and verify them.

It never ships BMW files. IPOs, patched IPOs and init dumps stay in the work folder, which is gitignored. Only patch YAML files (our translations, plus the original strings in the notes) are committed.

## Setup

You need Python 3, Node and inpax with header patches. Either check inpax out next to this repo and build it (`cd inpax/apps/cli && npx tsc -p .`), or install its CLI globally. You also need your own INPA install.

Set these in the environment if the defaults don't fit:

| Variable | Default | What |
|---|---|---|
| `INPA_DIR` | `~/Downloads/inpa` | INPA install; scripts are read from `EC-APPS/INPA/SGDAT` |
| `INPAX_DIR` | `inpax` next to this repo | inpax checkout; falls back to a global `inpax` CLI |
| `WORK` | `tools/translate/work` | init dumps, chunks, built patches, patched IPOs (gitignored) |
| `MEM` | `memory/e46.tm.py` | the translation memory to read and grow |

The yaml library and the IPO parser are resolved from the inpax CLI's own package.

## Files

- `cars/<car>.txt`: one line per script, `IPO|description`. The description becomes "the INPA script for the …" in each patch. E46 names come from `CFGDAT/E46.ENG`.
- `memory/e46.tm.py`: the translation memory. `S` holds on-screen strings, `H` holds key labels and LINE names. Each line is `German|English|Polish`, keyed on the German with surrounding spaces stripped.
- `menu_short.txt`: shorter text for function-key labels only (kind `menu_item`), tab-separated. Use it when a German word is a LINE name in one script and a key label in another.
- `BRIEF.md`: the instructions for whoever (or whatever) translates a chunk.
- `scripts/`:
  - `init.sh`, `prep.sh`, `merge.sh`, `build.sh`: the steps below; `env.sh` holds the shared settings.
  - `gen.py`: memory to patch JSON. It keeps each string's leading and trailing spaces, drops unchanged entries, fails on anything missing, and refuses non-ASCII in Polish.
  - `menufix.py`, `desc.py`, `yaml2json.cjs`: the build steps.
  - `check.py`: checks translated chunks.
  - `fixup.py`: the review rules.
  - `merge.py`: folds chunks into the memory.
  - `verify.mjs`: compares original and patched.
  - `index.py`: prints INDEX.md rows.

## Steps

```sh
cd tools/translate
scripts/init.sh e46                  # 1. ui-only + headers init for every script: work/init/<IPO>.json
scripts/prep.sh e46 g1 450           # 2. what the memory lacks, deduplicated: work/chunks/g1-NN.txt
#                                      3. translate each chunk per BRIEF.md into <chunk>.S.tm / <chunk>.H.tm
python3 -I scripts/check.py work/chunks/g1-*.txt
scripts/merge.sh                     # 4. fixup.py on chunks and memory, then add the chunks to the memory
scripts/build.sh e46 [IPO...]        # 5. EN + PL patch per script: gen, short keys, description, apply, verify
python3 -I scripts/index.py cars/e46.txt work/out   # 6. INDEX.md rows
```

Then copy `work/out/<IPO>.{en,pl}.emdzej.patch.yaml` to `patches/inpa/sgdat/`, and add the INDEX rows in the same PR.

`build.sh` keeps the `created_at` of a patch that's already published. A rebuild of an unchanged patch is therefore byte-identical, and a diff shows only real changes.

## Rules

- **Scope:** only strings from `patch init --ui-only` and the `headers` (key labels, LINE names). Never touch api, fixed or none strings: those are job and result names, compared values and paths.
- **Polish:** cp1252 with **no diacritics at all**, not even ó. Stock INPA reads IPOs as cp1252, which has no Polish letters. English and Polish are plain ASCII plus °.
- **Key labels:** at most `max(10, length of the original + 2)` characters; a key button is 76 px wide. Keep `< F1 >` prefixes, `<Shift>`, units and names such as VANOS, DISA, EWS, MIL, ASC, DSC, EGS and CAN.
- **Terms:** one memory per car family, so a term reads the same in every script. Where the German is unclear, use the usage note and the decompiled script (`inpax decompile <IPO> --no-color --no-raw`).
- **Never hand-edit the memory.** `merge.py` rewrites it. A wording fix goes in `scripts/fixup.py` as a rule that's safe to run twice. A key label that's too long goes in `menu_short.txt`. Then run `merge.sh` and `build.sh`.

## Checks

- `check.py` must report 0 problems for every chunk.
- `build.sh` must print `code identical: true | … | non-ui changed: 0` for every script and language, and exit 0. It runs `patch apply --dry-run`, then applies, then `verify.mjs`. verify confirms the patched IPO has the same code everywhere and that every constant outside the ui-only list is unchanged.
- Before publishing, open a few patched scripts in INPAX and check that the screens and key labels fit.

## Adding a car

1. Write `cars/<car>.txt` from the car's `CFGDAT/<car>.ENG` menu: script name and a short description.
2. Decide on the memory. Start from the E46 one, since most terms are shared (`cp memory/e46.tm.py memory/<car>.tm.py`, then `MEM=memory/<car>.tm.py`). Or grow `e46.tm.py` if the scripts are the same family.
3. Run the steps above with the new car name. `prep.sh` lists only what the memory doesn't have yet.
4. Commit the car file, the memory, any new `fixup.py` and `menu_short.txt` rules, and the patches with their INDEX rows. Never commit IPOs or the work folder.
