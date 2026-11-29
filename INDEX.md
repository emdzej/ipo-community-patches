# Patch Index

Hand-maintained list of every patch in this repository. When you
submit a new patch, please add a row to the appropriate section
**in the same PR** — keeps this file honest without a separate
"who updates the index" step.

Last reviewed: 2026-11-29

> If you spot an entry that's drifted (file renamed, removed,
> description outdated), open a quick PR — index hygiene is welcome.

---

## INPA — diagnostics

### `patches/inpa/sgdat/` — per-ECU diagnostic scripts

| Patch | Target IPO | Language | Encoding | Description |
|---|---|---|---|---|
| [RADIO.en.example](patches/inpa/sgdat/RADIO.en.example.patch.yaml) | `RADIO.IPO` | English | cp1252 | Example template; 4 menu labels (Hauptmenü, Ident, Fehler, Steuern → English) |
| [MS430.en.emdzej](patches/inpa/sgdat/MS430.en.emdzej.patch.yaml) | `MS430.IPO` | English | cp1252 | MS43 DME (E46 M54): 507 UI strings + 141 key labels / LINE names |
| [MS430.pl.emdzej](patches/inpa/sgdat/MS430.pl.emdzej.patch.yaml) | `MS430.IPO` | Polish (no diacritics) | cp1252 | MS43 DME (E46 M54): 528 UI strings + 166 key labels / LINE names |
| [MS420.en.emdzej](patches/inpa/sgdat/MS420.en.emdzej.patch.yaml) | `MS420.IPO` | English | cp1252 | Siemens MS42 DME (E46 M52TU engines): 477 UI strings + 126 key labels / LINE names |
| [MS420.pl.emdzej](patches/inpa/sgdat/MS420.pl.emdzej.patch.yaml) | `MS420.IPO` | Polish (no diacritics) | cp1252 | Siemens MS42 DME (E46 M52TU engines): 496 UI strings + 145 key labels / LINE names |
| [ME9_4N.en.emdzej](patches/inpa/sgdat/ME9_4N.en.emdzej.patch.yaml) | `ME9_4N.IPO` | English | cp1252 | Bosch ME9.2 DME (E46 N42 / N45 engines): 495 UI strings + 65 key labels / LINE names |
| [ME9_4N.pl.emdzej](patches/inpa/sgdat/ME9_4N.pl.emdzej.patch.yaml) | `ME9_4N.IPO` | Polish (no diacritics) | cp1252 | Bosch ME9.2 DME (E46 N42 / N45 engines): 525 UI strings + 85 key labels / LINE names |
| [ME9NG4TU.en.emdzej](patches/inpa/sgdat/ME9NG4TU.en.emdzej.patch.yaml) | `ME9NG4TU.IPO` | English | cp1252 | Bosch ME9.2 / MEV9 DME (E46 N46 engines): 960 UI strings + 163 key labels / LINE names |
| [ME9NG4TU.pl.emdzej](patches/inpa/sgdat/ME9NG4TU.pl.emdzej.patch.yaml) | `ME9NG4TU.IPO` | Polish (no diacritics) | cp1252 | Bosch ME9.2 / MEV9 DME (E46 N46 engines): 992 UI strings + 186 key labels / LINE names |
| [DDE22.en.emdzej](patches/inpa/sgdat/DDE22.en.emdzej.patch.yaml) | `DDE22.IPO` | English | cp1252 | Bosch DDE 2.2 diesel ECU (M51 engines; E46 menu entry): 199 UI strings + 48 key labels / LINE names |
| [DDE22.pl.emdzej](patches/inpa/sgdat/DDE22.pl.emdzej.patch.yaml) | `DDE22.IPO` | Polish (no diacritics) | cp1252 | Bosch DDE 2.2 diesel ECU (M51 engines; E46 menu entry): 213 UI strings + 59 key labels / LINE names |
| [DDE30.en.emdzej](patches/inpa/sgdat/DDE30.en.emdzej.patch.yaml) | `DDE30.IPO` | English | cp1252 | Bosch DDE 3.0 diesel ECU (E46 M47 engines): 184 UI strings + 50 key labels / LINE names |
| [DDE30.pl.emdzej](patches/inpa/sgdat/DDE30.pl.emdzej.patch.yaml) | `DDE30.IPO` | Polish (no diacritics) | cp1252 | Bosch DDE 3.0 diesel ECU (E46 M47 engines): 198 UI strings + 62 key labels / LINE names |
| [DDE40.en.emdzej](patches/inpa/sgdat/DDE40.en.emdzej.patch.yaml) | `DDE40.IPO` | English | cp1252 | Bosch DDE 4.0 diesel ECU (E46 M57 engines): 352 UI strings + 107 key labels / LINE names |
| [DDE40.pl.emdzej](patches/inpa/sgdat/DDE40.pl.emdzej.patch.yaml) | `DDE40.IPO` | Polish (no diacritics) | cp1252 | Bosch DDE 4.0 diesel ECU (E46 M57 engines): 379 UI strings + 122 key labels / LINE names |
| [D50M47.en.emdzej](patches/inpa/sgdat/D50M47.en.emdzej.patch.yaml) | `D50M47.IPO` | English | cp1252 | Bosch DDE 5.0 diesel ECU (E46 M47TU engines): 400 UI strings + 42 key labels / LINE names |
| [D50M47.pl.emdzej](patches/inpa/sgdat/D50M47.pl.emdzej.patch.yaml) | `D50M47.IPO` | Polish (no diacritics) | cp1252 | Bosch DDE 5.0 diesel ECU (E46 M47TU engines): 430 UI strings + 54 key labels / LINE names |
| [D50M57.en.emdzej](patches/inpa/sgdat/D50M57.en.emdzej.patch.yaml) | `D50M57.IPO` | English | cp1252 | Bosch DDE 5.0 diesel ECU (E46 M57TU engines): 495 UI strings + 42 key labels / LINE names |
| [D50M57.pl.emdzej](patches/inpa/sgdat/D50M57.pl.emdzej.patch.yaml) | `D50M57.IPO` | Polish (no diacritics) | cp1252 | Bosch DDE 5.0 diesel ECU (E46 M57TU engines): 530 UI strings + 54 key labels / LINE names |
| [ASCDSC46.en.emdzej](patches/inpa/sgdat/ASCDSC46.en.emdzej.patch.yaml) | `ASCDSC46.IPO` | English | cp1252 | ASC / DSC brake control module (E46): 213 UI strings + 83 key labels / LINE names |
| [ASCDSC46.pl.emdzej](patches/inpa/sgdat/ASCDSC46.pl.emdzej.patch.yaml) | `ASCDSC46.IPO` | Polish (no diacritics) | cp1252 | ASC / DSC brake control module (E46): 226 UI strings + 88 key labels / LINE names |
| [DSCMK60.en.emdzej](patches/inpa/sgdat/DSCMK60.en.emdzej.patch.yaml) | `DSCMK60.IPO` | English | cp1252 | Teves DSC MK60 brake control module (E46): 1005 UI strings + 150 key labels / LINE names |
| [DSCMK60.pl.emdzej](patches/inpa/sgdat/DSCMK60.pl.emdzej.patch.yaml) | `DSCMK60.IPO` | Polish (no diacritics) | cp1252 | Teves DSC MK60 brake control module (E46): 1033 UI strings + 161 key labels / LINE names |
| [ABSASC5.en.emdzej](patches/inpa/sgdat/ABSASC5.en.emdzej.patch.yaml) | `ABSASC5.IPO` | English | cp1252 | Bosch DSC 5.7 brake control module (E46): 311 UI strings + 106 key labels / LINE names |
| [ABSASC5.pl.emdzej](patches/inpa/sgdat/ABSASC5.pl.emdzej.patch.yaml) | `ABSASC5.IPO` | Polish (no diacritics) | cp1252 | Bosch DSC 5.7 brake control module (E46): 329 UI strings + 114 key labels / LINE names |
| [KOMBI.en.emdzej](patches/inpa/sgdat/KOMBI.en.emdzej.patch.yaml) | `KOMBI.IPO` | English | cp1252 | E46 instrument cluster (KOMBI): 1204 UI strings + 531 key labels / LINE names |
| [KOMBI.pl.emdzej](patches/inpa/sgdat/KOMBI.pl.emdzej.patch.yaml) | `KOMBI.IPO` | Polish (no diacritics) | cp1252 | E46 instrument cluster (KOMBI): 1250 UI strings + 612 key labels / LINE names |
| [LSZ.en.emdzej](patches/inpa/sgdat/LSZ.en.emdzej.patch.yaml) | `LSZ.IPO` | English | cp1252 | E46 light switch centre (LSZ): 781 UI strings + 139 key labels / LINE names |
| [LSZ.pl.emdzej](patches/inpa/sgdat/LSZ.pl.emdzej.patch.yaml) | `LSZ.IPO` | Polish (no diacritics) | cp1252 | E46 light switch centre (LSZ): 794 UI strings + 151 key labels / LINE names |
| [ZKE5.en.emdzej](patches/inpa/sgdat/ZKE5.en.emdzej.patch.yaml) | `ZKE5.IPO` | English | cp1252 | E46 central body electronics (ZKE5 / general module): 354 UI strings + 300 key labels / LINE names |
| [ZKE5.pl.emdzej](patches/inpa/sgdat/ZKE5.pl.emdzej.patch.yaml) | `ZKE5.IPO` | Polish (no diacritics) | cp1252 | E46 central body electronics (ZKE5 / general module): 382 UI strings + 310 key labels / LINE names |
| [IHKA46.en.emdzej](patches/inpa/sgdat/IHKA46.en.emdzej.patch.yaml) | `IHKA46.IPO` | English | cp1252 | E46 automatic climate control (IHKA, later version): 251 UI strings + 89 key labels / LINE names |
| [IHKA46.pl.emdzej](patches/inpa/sgdat/IHKA46.pl.emdzej.patch.yaml) | `IHKA46.IPO` | Polish (no diacritics) | cp1252 | E46 automatic climate control (IHKA, later version): 275 UI strings + 98 key labels / LINE names |
| [KLIMA_5B.en.emdzej](patches/inpa/sgdat/KLIMA_5B.en.emdzej.patch.yaml) | `KLIMA_5B.IPO` | English | cp1252 | E46 automatic climate control (IHKA): 1593 UI strings + 576 key labels / LINE names |
| [KLIMA_5B.pl.emdzej](patches/inpa/sgdat/KLIMA_5B.pl.emdzej.patch.yaml) | `KLIMA_5B.IPO` | Polish (no diacritics) | cp1252 | E46 automatic climate control (IHKA): 1678 UI strings + 612 key labels / LINE names |
| [EWS.en.emdzej](patches/inpa/sgdat/EWS.en.emdzej.patch.yaml) | `EWS.IPO` | English | cp1252 | EWS 3 immobiliser (E46): 218 UI strings + 71 key labels / LINE names |
| [EWS.pl.emdzej](patches/inpa/sgdat/EWS.pl.emdzej.patch.yaml) | `EWS.IPO` | Polish (no diacritics) | cp1252 | EWS 3 immobiliser (E46): 231 UI strings + 104 key labels / LINE names |
| [AIRBAG.en.emdzej](patches/inpa/sgdat/AIRBAG.en.emdzej.patch.yaml) | `AIRBAG.IPO` | English | cp1252 | E46 airbag control module (MRS): 893 UI strings + 70 key labels / LINE names |
| [AIRBAG.pl.emdzej](patches/inpa/sgdat/AIRBAG.pl.emdzej.patch.yaml) | `AIRBAG.IPO` | Polish (no diacritics) | cp1252 | E46 airbag control module (MRS): 913 UI strings + 72 key labels / LINE names |

### `patches/inpa/cfgdat/` — INPA config-driven IPOs

*(no patches yet — be the first)*

---

## NFS — flashing

### `patches/nfs/sgdat/`

*(no patches yet)*

### `patches/nfs/cfgdat/`

*(no patches yet)*

---

## NCS Expert — coding

### `patches/ncsexpert/sgdat/`

*(no patches yet)*

### `patches/ncsexpert/cfgdat/`

*(no patches yet)*

---

## How rows are filled

| Column | What goes here |
|---|---|
| **Patch** | Markdown link to the patch file, with the basename (drop `.patch.yaml`) as the link text |
| **Target IPO** | The IPO basename **with** extension, in `inline code`. Matches `original.name` in the patch YAML. |
| **Language** | Full English name for translations (English, Polish, Cyrillic / Russian, …) or `—` for non-translation patches. |
| **Encoding** | Whatever the patch's `target_encoding` says — usually `cp1252`. Non-cp1252 entries get a 🚧 prefix in the description. |
| **Description** | One sentence. Keep it under ~100 characters. Reference the original-language labels if useful. |

Multiple patches for the same IPO get separate rows, listed in
filename-alphabetical order so diffs are predictable.
