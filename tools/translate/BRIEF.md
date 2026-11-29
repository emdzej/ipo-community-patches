# Translator brief: INPA UI strings, German to English and Polish

You translate on-screen text from BMW INPA diagnostic scripts: menus, screen line names, help and dialog text, and function-key labels for E46-era ECUs. The results become community translation patches.

## Input
Each line of your chunk file has three tab-separated fields: `TYPE<TAB>German<TAB>context`.
- **TYPE**:
  - S = an on-screen string;
  - H = a header: a function-key label (kind `item`/menu) or a screen LINE name (kind `line`).
- **context**: the IPO (ECU script) plus where the string is used, e.g. `userboxopen#5`, `text#2 in screen s_x line 8`, `setmenutitle`, `ftextout`.

## Output
For each input file `<chunk>.txt`, write two files.
- `<chunk>.S.tm` for the S lines and `<chunk>.H.tm` for the H lines.
- One line per input line, in the same order: `German|English|Polish`.
- The German field must be **exactly** the input's German field, character for character.
- No headers, no comments, no blank lines.

## Rules
- **Polish:** plain ASCII only, with **no diacritics at all** (no a-ogonek, e-ogonek, o-acute, l-stroke, s-acute, z-dot, etc.; write a e o l s z c n). The degree sign ° is allowed.
- **English:** only ASCII and °.
- **Leave unchanged** (copy the German into both columns) anything that isn't language:
  - numbers, units, format strings, codes like `0x`, `%s`, `#`;
  - part numbers, ECU names, pin names, abbreviations: VANOS, DISA, EWS, DME, DDE, MIL, ASC, DSC, ABS, EGS, CAN, K-Bus, LM, HFM, OBD, CO, AGR = EGR (translate AGR as EGR in English and Polish), etc.
- **Keep the shape of the original:**
  - `< F1 >`-style prefixes, `<Shift>`, separators like `:`, `-`, `=`, `...`, `[ ]`;
  - units in brackets (`[Stunden]` = `[hours]` / `[godz.]`, `[Grad C]` = `[deg C]` / `[st. C]`, `[Volt]` = `[V]` / `[V]`);
  - the capitalisation style;
  - inner spacing used for column alignment: keep runs of multiple spaces where they are.
  - Leading and trailing spaces don't matter; the tool restores them.
- **Function-key labels (H, kind item/menu): keep them short.** About 8–10 characters, never much longer than the German; the key button is 76 px wide. Abbreviate the way the original does (`Adapt.`, `Kasuj`, `Wstecz`). LINE names can be longer but stay compact.
- **No line breaks** in any field, and no `|` inside fields.
- **Be accurate for automotive diagnostics:**
  - Steuergerät = ECU / Sterownik;
  - Fehlerspeicher = Fault memory / Pamiec bledow;
  - löschen = Clear / Kasuj (or Kasowanie in titles);
  - Steuern / Ansteuern = Activate / Sterowanie;
  - Stellglied = Actuator / Element wykonawczy;
  - Drosselklappe = Throttle / Przepustnica;
  - Leerlauf = Idle / Bieg jalowy;
  - Klopfregelung = Knock control / Regulacja stuku;
  - Kurbelwelle = Crankshaft / Wal korbowy;
  - Nockenwelle = Camshaft / Wal rozrzadu;
  - Einspritzventil = Injector / Wtryskiwacz;
  - Zündung = Ignition / Zaplon;
  - Klemme 15 = Terminal 15 / Zacisk 15;
  - Kühlmittel = Coolant / Plyn chlodzacy;
  - Ansaugluft = Intake air / Powietrze dolotowe;
  - Luftmasse = Air mass / Masa powietrza;
  - Tankentlüftung = Tank venting / Odpowietrzenie zbiornika;
  - Codierung = Coding / Kodowanie;
  - Ident = Ident / Identyfikacja;
  - bitte warten = please wait / prosze czekac;
  - Ja/Nein = Yes/No / Tak/Nie;
  - ein/aus = on/off / wl./wyl.;
  - Wegfahrsperre = Immobiliser / Immobilizer;
  - Zentralverriegelung = Central locking / Zamek centralny;
  - Schiebedach = Sunroof / Szyberdach.
- **Glossary:** first read the translation memory, `memory/e46.tm.py` or the one you were given (S and H sections in the same `German|English|Polish` format). Reuse its terms and style. Where the German is ambiguous, use the context. You may decompile a script for more context: `inpax decompile <INPA_DIR>/EC-APPS/INPA/SGDAT/<IPO>.IPO --no-color --no-raw` and search it for the string. Read-only; never write anywhere except your output files.
- **Garbled or mixed text:** some strings are already English or are garbled. Translate what's language, keep the rest.

## Check before you finish
Run `python3 -I scripts/check.py <chunk>.txt` for each of your chunks. It reports missing or mismatched German keys, non-ASCII in Polish/English, wrong field counts, and labels much longer than the original. Fix every reported problem, then reply with only: the chunk names, the line counts, and any terms you were unsure of (German → your choice, one line each).

## Known fixes
`scripts/fixup.py` already corrects some choices after merge: rear positions LT/PT, Hebelgeber = Czujnik plywakowy, zadanie rather than job, Bandmode = production-line mode, Wandler = przemiennik. Use those forms from the start.
