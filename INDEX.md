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
| [e46.en.emdzej](patches/inpa/sgdat/e46.en.emdzej.patch.yaml) | `e46.ipo` | English | cp1252 | E46 test and ident start script (functional jobs): 101 UI strings + 14 key labels / LINE names |
| [e46.pl.emdzej](patches/inpa/sgdat/e46.pl.emdzej.patch.yaml) | `e46.ipo` | Polish (no diacritics) | cp1252 | E46 test and ident start script (functional jobs): 113 UI strings + 17 key labels / LINE names |
| [BMS46.en.emdzej](patches/inpa/sgdat/BMS46.en.emdzej.patch.yaml) | `BMS46.IPO` | English | cp1252 | Siemens BMS46 DME (E46 M43 engines): 218 UI strings + 57 key labels / LINE names |
| [BMS46.pl.emdzej](patches/inpa/sgdat/BMS46.pl.emdzej.patch.yaml) | `BMS46.IPO` | Polish (no diacritics) | cp1252 | Siemens BMS46 DME (E46 M43 engines): 232 UI strings + 71 key labels / LINE names |
| [MS450.en.emdzej](patches/inpa/sgdat/MS450.en.emdzej.patch.yaml) | `MS450.IPO` | English | cp1252 | Siemens MS45.0 DME (E46 M56 engines): 994 UI strings + 357 key labels / LINE names |
| [MS450.pl.emdzej](patches/inpa/sgdat/MS450.pl.emdzej.patch.yaml) | `MS450.IPO` | Polish (no diacritics) | cp1252 | Siemens MS45.0 DME (E46 M56 engines): 1003 UI strings + 367 key labels / LINE names |
| [MSS54M3.en.emdzej](patches/inpa/sgdat/MSS54M3.en.emdzej.patch.yaml) | `MSS54M3.IPO` | English | cp1252 | Siemens MSS54 DME (E46 M3 S54 engine): 311 UI strings + 77 key labels / LINE names |
| [MSS54M3.pl.emdzej](patches/inpa/sgdat/MSS54M3.pl.emdzej.patch.yaml) | `MSS54M3.IPO` | Polish (no diacritics) | cp1252 | Siemens MSS54 DME (E46 M3 S54 engine): 326 UI strings + 96 key labels / LINE names |
| [EKP_DS2.en.emdzej](patches/inpa/sgdat/EKP_DS2.en.emdzej.patch.yaml) | `EKP_DS2.IPO` | English | cp1252 | E46 fuel pump control module (EKP): 145 UI strings + 36 key labels / LINE names |
| [EKP_DS2.pl.emdzej](patches/inpa/sgdat/EKP_DS2.pl.emdzej.patch.yaml) | `EKP_DS2.IPO` | Polish (no diacritics) | cp1252 | E46 fuel pump control module (EKP): 171 UI strings + 42 key labels / LINE names |
| [GSDS2.en.emdzej](patches/inpa/sgdat/GSDS2.en.emdzej.patch.yaml) | `GSDS2.IPO` | English | cp1252 | E46 automatic transmission control (GS 8.xx / GS 20): 494 UI strings + 125 key labels / LINE names |
| [GSDS2.pl.emdzej](patches/inpa/sgdat/GSDS2.pl.emdzej.patch.yaml) | `GSDS2.IPO` | Polish (no diacritics) | cp1252 | E46 automatic transmission control (GS 8.xx / GS 20): 548 UI strings + 150 key labels / LINE names |
| [GS30.en.emdzej](patches/inpa/sgdat/GS30.en.emdzej.patch.yaml) | `GS30.IPO` | English | cp1252 | E46 sequential gearbox control (SSG): 524 UI strings + 51 key labels / LINE names |
| [GS30.pl.emdzej](patches/inpa/sgdat/GS30.pl.emdzej.patch.yaml) | `GS30.IPO` | Polish (no diacritics) | cp1252 | E46 sequential gearbox control (SSG): 555 UI strings + 81 key labels / LINE names |
| [SMG2.en.emdzej](patches/inpa/sgdat/SMG2.en.emdzej.patch.yaml) | `SMG2.IPO` | English | cp1252 | E46 M3 sequential M gearbox control (SMG II): 519 UI strings + 79 key labels / LINE names |
| [SMG2.pl.emdzej](patches/inpa/sgdat/SMG2.pl.emdzej.patch.yaml) | `SMG2.IPO` | Polish (no diacritics) | cp1252 | E46 M3 sequential M gearbox control (SMG II): 554 UI strings + 102 key labels / LINE names |
| [LWS5.en.emdzej](patches/inpa/sgdat/LWS5.en.emdzej.patch.yaml) | `LWS5.IPO` | English | cp1252 | E46 steering angle sensor (LWS5): 726 UI strings + 173 key labels / LINE names |
| [LWS5.pl.emdzej](patches/inpa/sgdat/LWS5.pl.emdzej.patch.yaml) | `LWS5.IPO` | Polish (no diacritics) | cp1252 | E46 steering angle sensor (LWS5): 764 UI strings + 214 key labels / LINE names |
| [RDC.en.emdzej](patches/inpa/sgdat/RDC.en.emdzej.patch.yaml) | `RDC.IPO` | English | cp1252 | E46 tyre pressure control (RDC): 369 UI strings + 44 key labels / LINE names |
| [RDC.pl.emdzej](patches/inpa/sgdat/RDC.pl.emdzej.patch.yaml) | `RDC.IPO` | Polish (no diacritics) | cp1252 | E46 tyre pressure control (RDC): 387 UI strings + 54 key labels / LINE names |
| [DWS.en.emdzej](patches/inpa/sgdat/DWS.en.emdzej.patch.yaml) | `DWS.IPO` | English | cp1252 | E46 deflation warning system (DWS): 145 UI strings + 18 key labels / LINE names |
| [DWS.pl.emdzej](patches/inpa/sgdat/DWS.pl.emdzej.patch.yaml) | `DWS.IPO` | Polish (no diacritics) | cp1252 | E46 deflation warning system (DWS): 158 UI strings + 23 key labels / LINE names |
| [CVM_II.en.emdzej](patches/inpa/sgdat/CVM_II.en.emdzej.patch.yaml) | `CVM_II.IPO` | English | cp1252 | E46 convertible soft-top module (CVM II): 200 UI strings + 43 key labels / LINE names |
| [CVM_II.pl.emdzej](patches/inpa/sgdat/CVM_II.pl.emdzej.patch.yaml) | `CVM_II.IPO` | Polish (no diacritics) | cp1252 | E46 convertible soft-top module (CVM II): 216 UI strings + 48 key labels / LINE names |
| [ALC_DS2.en.emdzej](patches/inpa/sgdat/ALC_DS2.en.emdzej.patch.yaml) | `ALC_DS2.IPO` | English | cp1252 | E46 adaptive light control (ALC): 517 UI strings + 40 key labels / LINE names |
| [ALC_DS2.pl.emdzej](patches/inpa/sgdat/ALC_DS2.pl.emdzej.patch.yaml) | `ALC_DS2.IPO` | Polish (no diacritics) | cp1252 | E46 adaptive light control (ALC): 545 UI strings + 49 key labels / LINE names |
| [MFL.en.emdzej](patches/inpa/sgdat/MFL.en.emdzej.patch.yaml) | `MFL.IPO` | English | cp1252 | E46 multifunction steering wheel (MFL): 184 UI strings + 20 key labels / LINE names |
| [MFL.pl.emdzej](patches/inpa/sgdat/MFL.pl.emdzej.patch.yaml) | `MFL.IPO` | Polish (no diacritics) | cp1252 | E46 multifunction steering wheel (MFL): 198 UI strings + 23 key labels / LINE names |
| [PDC.en.emdzej](patches/inpa/sgdat/PDC.en.emdzej.patch.yaml) | `PDC.IPO` | English | cp1252 | E46 park distance control (PDC): 163 UI strings + 40 key labels / LINE names |
| [PDC.pl.emdzej](patches/inpa/sgdat/PDC.pl.emdzej.patch.yaml) | `PDC.IPO` | Polish (no diacritics) | cp1252 | E46 park distance control (PDC): 178 UI strings + 46 key labels / LINE names |
| [AIC.en.emdzej](patches/inpa/sgdat/AIC.en.emdzej.patch.yaml) | `AIC.IPO` | English | cp1252 | E46 rain sensor (AIC): 76 UI strings + 14 key labels / LINE names |
| [AIC.pl.emdzej](patches/inpa/sgdat/AIC.pl.emdzej.patch.yaml) | `AIC.IPO` | Polish (no diacritics) | cp1252 | E46 rain sensor (AIC): 84 UI strings + 17 key labels / LINE names |
| [RLS_DS2.en.emdzej](patches/inpa/sgdat/RLS_DS2.en.emdzej.patch.yaml) | `RLS_DS2.IPO` | English | cp1252 | E46 rain and light sensor (RLS): 100 UI strings + 20 key labels / LINE names |
| [RLS_DS2.pl.emdzej](patches/inpa/sgdat/RLS_DS2.pl.emdzej.patch.yaml) | `RLS_DS2.IPO` | Polish (no diacritics) | cp1252 | E46 rain and light sensor (RLS): 108 UI strings + 23 key labels / LINE names |
| [SZM.en.emdzej](patches/inpa/sgdat/SZM.en.emdzej.patch.yaml) | `SZM.IPO` | English | cp1252 | E46 centre console switch centre (SZM): 223 UI strings + 72 key labels / LINE names |
| [SZM.pl.emdzej](patches/inpa/sgdat/SZM.pl.emdzej.patch.yaml) | `SZM.IPO` | Polish (no diacritics) | cp1252 | E46 centre console switch centre (SZM): 235 UI strings + 76 key labels / LINE names |
| [SHD46.en.emdzej](patches/inpa/sgdat/SHD46.en.emdzej.patch.yaml) | `SHD46.IPO` | English | cp1252 | E46 sunroof module (SHD): 135 UI strings + 27 key labels / LINE names |
| [SHD46.pl.emdzej](patches/inpa/sgdat/SHD46.pl.emdzej.patch.yaml) | `SHD46.IPO` | Polish (no diacritics) | cp1252 | E46 sunroof module (SHD): 151 UI strings + 30 key labels / LINE names |
| [SM46.en.emdzej](patches/inpa/sgdat/SM46.en.emdzej.patch.yaml) | `SM46.IPO` | English | cp1252 | E46 driver's seat memory module: 354 UI strings + 53 key labels / LINE names |
| [SM46.pl.emdzej](patches/inpa/sgdat/SM46.pl.emdzej.patch.yaml) | `SM46.IPO` | Polish (no diacritics) | cp1252 | E46 driver's seat memory module: 386 UI strings + 63 key labels / LINE names |
| [B_SM46.en.emdzej](patches/inpa/sgdat/B_SM46.en.emdzej.patch.yaml) | `B_SM46.IPO` | English | cp1252 | E46 passenger's seat memory module: 283 UI strings + 48 key labels / LINE names |
| [B_SM46.pl.emdzej](patches/inpa/sgdat/B_SM46.pl.emdzej.patch.yaml) | `B_SM46.IPO` | Polish (no diacritics) | cp1252 | E46 passenger's seat memory module: 312 UI strings + 58 key labels / LINE names |
| [SPMFT.en.emdzej](patches/inpa/sgdat/SPMFT.en.emdzej.patch.yaml) | `SPMFT.IPO` | English | cp1252 | E46 driver's mirror memory module: 164 UI strings + 42 key labels / LINE names |
| [SPMFT.pl.emdzej](patches/inpa/sgdat/SPMFT.pl.emdzej.patch.yaml) | `SPMFT.IPO` | Polish (no diacritics) | cp1252 | E46 driver's mirror memory module: 174 UI strings + 45 key labels / LINE names |
| [SPMBT.en.emdzej](patches/inpa/sgdat/SPMBT.en.emdzej.patch.yaml) | `SPMBT.IPO` | English | cp1252 | E46 passenger's mirror memory module: 164 UI strings + 42 key labels / LINE names |
| [SPMBT.pl.emdzej](patches/inpa/sgdat/SPMBT.pl.emdzej.patch.yaml) | `SPMBT.IPO` | Polish (no diacritics) | cp1252 | E46 passenger's mirror memory module: 174 UI strings + 45 key labels / LINE names |
| [GR2.en.emdzej](patches/inpa/sgdat/GR2.en.emdzej.patch.yaml) | `GR2.IPO` | English | cp1252 | E46 cruise control (GR2): 184 UI strings + 20 key labels / LINE names |
| [GR2.pl.emdzej](patches/inpa/sgdat/GR2.pl.emdzej.patch.yaml) | `GR2.IPO` | Polish (no diacritics) | cp1252 | E46 cruise control (GR2): 200 UI strings + 23 key labels / LINE names |
| [UEB2.en.emdzej](patches/inpa/sgdat/UEB2.en.emdzej.patch.yaml) | `UEB2.IPO` | English | cp1252 | E46 convertible roll-over sensor: 210 UI strings + 37 key labels / LINE names |
| [UEB2.pl.emdzej](patches/inpa/sgdat/UEB2.pl.emdzej.patch.yaml) | `UEB2.IPO` | Polish (no diacritics) | cp1252 | E46 convertible roll-over sensor: 230 UI strings + 42 key labels / LINE names |
| [XENON_L.en.emdzej](patches/inpa/sgdat/XENON_L.en.emdzej.patch.yaml) | `XENON_L.IPO` | English | cp1252 | E46 xenon headlight control, left: 91 UI strings + 18 key labels / LINE names |
| [XENON_L.pl.emdzej](patches/inpa/sgdat/XENON_L.pl.emdzej.patch.yaml) | `XENON_L.IPO` | Polish (no diacritics) | cp1252 | E46 xenon headlight control, left: 108 UI strings + 21 key labels / LINE names |
| [XENON_R.en.emdzej](patches/inpa/sgdat/XENON_R.en.emdzej.patch.yaml) | `XENON_R.IPO` | English | cp1252 | E46 xenon headlight control, right: 91 UI strings + 18 key labels / LINE names |
| [XENON_R.pl.emdzej](patches/inpa/sgdat/XENON_R.pl.emdzej.patch.yaml) | `XENON_R.IPO` | Polish (no diacritics) | cp1252 | E46 xenon headlight control, right: 108 UI strings + 21 key labels / LINE names |
| [ZUHEIZER.en.emdzej](patches/inpa/sgdat/ZUHEIZER.en.emdzej.patch.yaml) | `ZUHEIZER.IPO` | English | cp1252 | E46 diesel auxiliary heater: 111 UI strings + 31 key labels / LINE names |
| [ZUHEIZER.pl.emdzej](patches/inpa/sgdat/ZUHEIZER.pl.emdzej.patch.yaml) | `ZUHEIZER.IPO` | Polish (no diacritics) | cp1252 | E46 diesel auxiliary heater: 127 UI strings + 35 key labels / LINE names |
| [BMBT46TN.en.emdzej](patches/inpa/sgdat/BMBT46TN.en.emdzej.patch.yaml) | `BMBT46TN.IPO` | English | cp1252 | E46 on-board monitor, top navigation version (BMBT): 163 UI strings + 29 key labels / LINE names |
| [BMBT46TN.pl.emdzej](patches/inpa/sgdat/BMBT46TN.pl.emdzej.patch.yaml) | `BMBT46TN.IPO` | Polish (no diacritics) | cp1252 | E46 on-board monitor, top navigation version (BMBT): 181 UI strings + 40 key labels / LINE names |
| [BMBT46RN.en.emdzej](patches/inpa/sgdat/BMBT46RN.en.emdzej.patch.yaml) | `BMBT46RN.IPO` | English | cp1252 | E46 on-board monitor, radio navigation version (BMBT): 151 UI strings + 28 key labels / LINE names |
| [BMBT46RN.pl.emdzej](patches/inpa/sgdat/BMBT46RN.pl.emdzej.patch.yaml) | `BMBT46RN.IPO` | Polish (no diacritics) | cp1252 | E46 on-board monitor, radio navigation version (BMBT): 175 UI strings + 38 key labels / LINE names |
| [BMBT_MIR.en.emdzej](patches/inpa/sgdat/BMBT_MIR.en.emdzej.patch.yaml) | `BMBT_MIR.IPO` | English | cp1252 | E46 control panel (MIR): 145 UI strings + 26 key labels / LINE names |
| [BMBT_MIR.pl.emdzej](patches/inpa/sgdat/BMBT_MIR.pl.emdzej.patch.yaml) | `BMBT_MIR.IPO` | Polish (no diacritics) | cp1252 | E46 control panel (MIR): 169 UI strings + 35 key labels / LINE names |
| [BM_WIDE.en.emdzej](patches/inpa/sgdat/BM_WIDE.en.emdzej.patch.yaml) | `BM_WIDE.IPO` | English | cp1252 | E46 wide-screen on-board monitor: 143 UI strings + 26 key labels / LINE names |
| [BM_WIDE.pl.emdzej](patches/inpa/sgdat/BM_WIDE.pl.emdzej.patch.yaml) | `BM_WIDE.IPO` | Polish (no diacritics) | cp1252 | E46 wide-screen on-board monitor: 163 UI strings + 35 key labels / LINE names |
| [CDC.en.emdzej](patches/inpa/sgdat/CDC.en.emdzej.patch.yaml) | `CDC.IPO` | English | cp1252 | E46 CD changer: 76 UI strings + 17 key labels / LINE names |
| [CDC.pl.emdzej](patches/inpa/sgdat/CDC.pl.emdzej.patch.yaml) | `CDC.IPO` | Polish (no diacritics) | cp1252 | E46 CD changer: 89 UI strings + 18 key labels / LINE names |
| [NAVI.en.emdzej](patches/inpa/sgdat/NAVI.en.emdzej.patch.yaml) | `NAVI.IPO` | English | cp1252 | E46 navigation computer: 184 UI strings + 63 key labels / LINE names |
| [NAVI.pl.emdzej](patches/inpa/sgdat/NAVI.pl.emdzej.patch.yaml) | `NAVI.IPO` | Polish (no diacritics) | cp1252 | E46 navigation computer: 200 UI strings + 73 key labels / LINE names |
| [NAV_JAP.en.emdzej](patches/inpa/sgdat/NAV_JAP.en.emdzej.patch.yaml) | `NAV_JAP.IPO` | English | cp1252 | E46 navigation computer, Japan version: 289 UI strings + 15 key labels / LINE names |
| [NAV_JAP.pl.emdzej](patches/inpa/sgdat/NAV_JAP.pl.emdzej.patch.yaml) | `NAV_JAP.IPO` | Polish (no diacritics) | cp1252 | E46 navigation computer, Japan version: 308 UI strings + 21 key labels / LINE names |
| [RADIO.en.emdzej](patches/inpa/sgdat/RADIO.en.emdzej.patch.yaml) | `RADIO.IPO` | English | cp1252 | E46 radio: 204 UI strings + 43 key labels / LINE names |
| [RADIO.pl.emdzej](patches/inpa/sgdat/RADIO.pl.emdzej.patch.yaml) | `RADIO.IPO` | Polish (no diacritics) | cp1252 | E46 radio: 215 UI strings + 50 key labels / LINE names |
| [SES.en.emdzej](patches/inpa/sgdat/SES.en.emdzej.patch.yaml) | `SES.IPO` | English | cp1252 | E46 speech input system (SES): 59 UI strings + 10 key labels / LINE names |
| [SES.pl.emdzej](patches/inpa/sgdat/SES.pl.emdzej.patch.yaml) | `SES.IPO` | Polish (no diacritics) | cp1252 | E46 speech input system (SES): 67 UI strings + 12 key labels / LINE names |
| [TELEFON.en.emdzej](patches/inpa/sgdat/TELEFON.en.emdzej.patch.yaml) | `TELEFON.IPO` | English | cp1252 | E46 telephone module: 276 UI strings + 71 key labels / LINE names |
| [TELEFON.pl.emdzej](patches/inpa/sgdat/TELEFON.pl.emdzej.patch.yaml) | `TELEFON.IPO` | Polish (no diacritics) | cp1252 | E46 telephone module: 312 UI strings + 83 key labels / LINE names |
| [VIDEOMOD.en.emdzej](patches/inpa/sgdat/VIDEOMOD.en.emdzej.patch.yaml) | `VIDEOMOD.IPO` | English | cp1252 | E46 video module: 90 UI strings + 15 key labels / LINE names |
| [VIDEOMOD.pl.emdzej](patches/inpa/sgdat/VIDEOMOD.pl.emdzej.patch.yaml) | `VIDEOMOD.IPO` | Polish (no diacritics) | cp1252 | E46 video module: 98 UI strings + 20 key labels / LINE names |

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
