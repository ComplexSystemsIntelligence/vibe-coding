# Szerzői útmutató

Ez az útmutató azoknak szól, akik a könyvet bővítik vagy javítják, akár emberként, akár MI-ágenssel. A könyv saját elveit követjük: a szabályok egy része gépi ellenőrzéssel is érvényesül (`python3 _shared/scripts/ellenor.py`).

## A fejezetek felépítése: mikrotanulási egységek

Minden fejezet ugyanazt a rendet követi.

1. **Egy eset a gyakorlatból** (`.nyito`): két rövid bekezdés, előismeret nélkül érthető történet, amely a fejezet kérdését felveti.
2. Egy-két bekezdés arról, miről szól a fejezet, és miért fontos.
3. **Tanulási eredmények** (`.cel`): szakaszonként egy, a szakasz hivatkozásával.
4. **Mit tudsz már?** (`.mittudsz`, üres doboz): a fejezet belépő kérdései a kérdésbankból.
5. Roadmap-bekezdés.
6. Szakaszonként egy mikroegység:
   - **Egységcél** (`.egysegcel`): egy mondat, a tanulási eredmény megfelelő eleme;
   - általános tartalom: elv → miért → hogyan; fogalom-, példa-, prompt- és buktatódobozok;
   - a mintaprojekt csak ezután, rövid **futó eset** (`.eset`) dobozban;
   - **Ellenőrizd magad** (`.ellenorizd szakasz="…"`, üres doboz);
   - **Próbáld ki** (`.probald feladat="n"`): az n. szakaszhoz a gyakorlati útmutató n. feladata tartozik.
7. Összefoglalás, **Ismétlés** (`.ismetles szakaszok="…"`, korábbi fejezetek szakaszai), önellenőrzés, továbbolvasás, gyakorlat.

A gyakorlat (labor) felépítése: **Tanulói útvonal** (`.utvonal`), tanulási eredmények, háttér és kiindulás, szakaszonként egy feladat (`{#sec-labor-NN-n}`, `.feladatfej`, alapfeladat „Ezt kell látnod:” ellenőrzéssel, `.bovito`), **Találd meg a hibát** (`.hibakereso`), összegző feladat, **Tanulási napló** (`.naplo`), ellenőrző szempontok, önellenőrzés.

Az üres dobozokat a `_shared/filters/tanulas.lua` tölti ki a kérdésbankból (`oktatas/kerdesek/NN.txt`) és a modulleíróból (`oktatas/modulok/NN.yml`). A modulleíróból készül az óravázlat is (`python3 oktatas/generator/keszit.py oravazlat`).

## A kérdésbank

Szakaszonként legalább négy kérdés. A csoport első kérdése a belépő („Mit tudsz már?”), a második és a harmadik az „Ellenőrizd magad”, a többi csak a fejezettesztbe kerül. A kérdések az elvre kérdezzenek, ne a mintaprojekt részleteire, és mindegyiknek legyen magyarázata.

## Elv előbb, példa utána – és a fogalmak sorrendje

- Minden szakasz az általános elvvel kezdődik; a példa megerősít, nem vezet.
- Egy fejezet csak a korábban bevezetett fogalmakra épít. Előre mutatni csak köznyelven, fejezetutalással szabad. A kódjelölések (REQ-, R0–R2, F0–F7, J1–J5, K-, ADR) csak a bevezetésük után jelennek meg (a rend: `_shared/scripts/ellenor.py`, `BEVEZETES`).
- A kézikönyvben „fejezet”, a gyakorlati útmutatóban és az órai anyagokban „modul”.

## Nyelv és tipográfia

- Anyanyelvi igényességű magyar szöveg; nem tükörfordítás, nem „MI-szleng”.
- Tiltott kifejezések: „döntési mátrix”, „döntési kapu”, „rubrika”, „csővezeték”. Nincs „90 napos” terv, és a gyakorlatokban nincs időkeret.
- Nincs ikon, emoji, pipa; táblázatban is szöveg („igen”, „nem”).
- Idézőjel „…”, belső »…«; gondolatjel – szóközzel; tól–ig nagykötőjel szóköz nélkül (2–4).
- Szakszó: magyar alak, első előfordulásnál **félkövéren** (így kerül a tárgymutatóba) és dőlt angol megfelelővel; meghonosodott angol szavak: prompt, commit, pull request, skill, hook, plugin, token.
- Kódnév, fájlnév, parancs `kódként`. A magyarázat többes szám első személyű, a gyakorlat tegező.
- Ahol a bash és a PowerShell eltér, mindkét változat szerepel.

## Tények és frissesség

- Minden jelenre vonatkozó állítás ellenőrzött forrásra épül, hivatkozással (`[@kulcs]`, `_shared/references.bib`).
- A gyorsan változó tények (változat, parancs, ár, csomag, jogszabályi határidő) mellett: `[Állapot: 2026. december]{.allapot}`.
- A könyv a Claude Code 2.1.337-es változatával készült (`\peccverzio` a `_shared/latex/preamble.tex`-ben). Frissítéskor ezt, a jelöléseket és a `CHANGELOG.md`-t együtt kell módosítani.

## Ellenőrzés kiadás előtt

```bash
python3 _shared/scripts/ellenor.py          # stílus és fogalmi sorrend
python3 oktatas/generator/keszit.py teszt    # kérdésbankok, tesztoldalak
python3 oktatas/generator/keszit.py oravazlat
./build.sh                                   # teljes fordítás, feloldatlan hivatkozások
```
