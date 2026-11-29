# desc.py <patch.json> <en|pl> <what> [published patch]: the patch description, placed after target_encoding.
# With a published patch, its created_at is kept, so a rebuild of an unchanged patch is byte-identical.
import json, os, re, sys
f, lang, what = sys.argv[1:4]
d = json.load(open(f, encoding='utf-8'))
if len(sys.argv) > 4 and os.path.exists(sys.argv[4]):
    m = re.search(r'^created_at: (.+)$', open(sys.argv[4], encoding='utf-8').read(), re.M)
    if m: d['created_at'] = m.group(1).strip().strip('"\'')
ipo = d['original']['name']
if lang == 'en':
    head = f"English translation of {ipo}, the INPA script for the {what}: menus, key labels, screen lines, values and messages."
else:
    head = (f"Polish translation of {ipo}, the INPA script for the {what}: menus, key labels, screen lines, values and messages.\n"
            "Written without Polish diacritics (cp1252 has none of them; stock INPA reads IPOs as cp1252).")
body = ("Only strings that reach nothing but on-screen text are changed (inpax patch init --ui-only: EDIABAS job, result and SGBD names, "
        "compared values and paths keep their bytes); the key labels and LINE names are in headers. Labels are kept short for the function keys.\n\n"
        "Needs inpax with header patches (CHANGELOG: Unreleased, 2026-11-29).\n"
        "Checked: applies to the checksum below; the patched IPO's code is identical and every non-UI constant unchanged.")
o = {}
for k, v in d.items():
    o[k] = v
    if k == 'target_encoding': o['description'] = head + "\n\n" + body
json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
