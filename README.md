<p align="center">
  <img src=".github/readme/borito-kezikonyv.png" width="240" alt="A kézikönyv borítója">
  <img src=".github/readme/borito-gyakorlat.png" width="240" alt="A gyakorlati útmutató borítója">
</p>

# A vibe codingtól az ágensalapú szoftverfejlesztésig

**A tervezéstől az üzemeltetésig, Claude Code-dal** · ifj. Abonyi János, dr. Abonyi János · Pannon Egyetem · *munkaváltozat*

Nyílt hozzáférésű tankönyv arról, hogyan lehet MI-ágensekkel magabiztosan és kontrolláltan szoftvert fejleszteni: a vibe coding felfedező szabadságától a fegyelmezett, specifikációvezérelt, tesztekkel és jóváhagyásokkal biztosított munkáig. A könyv végigvezet egy teljes webes alkalmazás – egy egyetemi rendezvénynaptár – fejlesztésén, a követelményektől a backend, frontend, middleware és mobil rétegen, a tesztelésen és a CI/CD-n át a felhőbe telepítésig.

| | Web | Letöltés |
|---|---|---|
| Kézikönyv | [olvasás](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/) | [PDF](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/vibe-coding.pdf) · [EPUB](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/vibe-coding.epub) |
| Gyakorlati útmutató | [olvasás](https://complexsystemsintelligence.github.io/vibe-coding/gyakorlat/) | [PDF](https://complexsystemsintelligence.github.io/vibe-coding/gyakorlat/vibe-coding-gyakorlat.pdf) |
| Órai anyagok | [diasorok, óravázlatok és tesztek](https://complexsystemsintelligence.github.io/vibe-coding/oktatas/) | |
| Mintaprojekt | [rendezvenynaptar](https://github.com/ComplexSystemsIntelligence/rendezvenynaptar) | címkék: `mNN-start`, `mNN-kesz` |

## Fejlesztői készlet (Claude Code-plugin)

```bash
claude plugin marketplace add ComplexSystemsIntelligence/vibe-coding
claude plugin install fejlesztoi-keszlet@vibe-coding
```

Skillek: `spec-interview`, `spec-review`, `plan-from-spec`, `tdd-step`, `adr-new`, `pr-ready`, `release-notes`; alágensek: `spec-reviewer`, `code-reviewer`, `test-writer`, `security-reviewer`; sablonok: CLAUDE.md, SPEC, PLAN, TASKS, ADR, PR. Részletek: [eszkoztar/fejlesztoi-keszlet](eszkoztar/fejlesztoi-keszlet/README.md).

## Felépítés

| Rész | Fejezetek |
|---|---|
| I. Alapok | 1. Mi a vibe coding, és mikor nem elég? · 2. A nyelvi modell, a prompt és a kontextus · 3. A Claude Code felületei és a fejlesztői környezet · 4. Rendszerezett munka ágenssel |
| II. Módszer és munkarend | 5. Módszertanok · 6. Git és GitHub · 7. Követelmény és specifikáció · 8. Architektúra |
| III. Az alkalmazás rétegei | 9. Backend · 10. Frontend · 11. Middleware és integráció · 12. Mobil |
| IV. Minőség és szállítás | 13. Tesztelés · 14. Minőség és biztonság · 15. CI/CD · 16. Felhő és üzemeltetés |
| V. Csapat és szervezet | 17. Ágensmunka csapatban · 18. Felelős működtetés |
| Zárás | Zárszó · függelékek (sablonok, mintapromptok, mintaprojekt, tanulási utak, fogalomtár, ellenőrzőlisták) · tárgymutató |

Minden fejezet **mikrotanulási egységekből** áll (egységcél, magyarázat, „Ellenőrizd magad”, „Próbáld ki”), és a gyakorlati útmutató azonos sorszámú feladataihoz kapcsolódik. A gyakorlati útmutató a **0. gyakorlattal** kezdődik (a gép előkészítése Windowson és macOS-en), modulonként tanulói útvonallal, bővítő és hibakereső feladatokkal, tanulási naplóval; függelékei: Promptkatalógus, Ha elakadsz, Parancs- és fájlpuska. Modulonként nyilvános **óravázlat** készül (`oktatas/modulok/*.yml` → `oktatas/oravazlat/`).

A szerzői szabályokat a [SZERZOI-UTMUTATO.md](SZERZOI-UTMUTATO.md), a változásokat a [CHANGELOG.md](CHANGELOG.md) rögzíti.

## Tárolószerkezet

```
kezikonyv/        Quarto-könyv: fejezetek, függelékek, TikZ-ábrák
gyakorlat/        gyakorlatok, böngészős alkalmazások (alkalmazasok/src)
eszkoztar/        Claude Code-plugin (fejlesztoi-keszlet); a marketplace: .claude-plugin/
oktatas/          kérdésbankok, modulleírók, teszt- és óravázlat-generátor, diasorok forrása (diasor-forras/)
_shared/          közös stílusok, LaTeX, szűrők, szkriptek, betűk, logók, irodalom
landing/          nyitóoldal
```

## Fordítás

Quarto 1.8+, TeX Live (XeLaTeX), poppler-utils, Python 3.10+, a `_shared/fonts/ttf` betűi telepítve.

```bash
./build.sh                                  # mindkét kötet: HTML, PDF, EPUB → _site/
python3 oktatas/generator/keszit.py teszt   # önellenőrző tesztek
python3 oktatas/generator/keszit.py oravazlat  # óravázlatok
python3 _shared/scripts/ellenor.py          # stílus és fogalmi sorrend
python3 oktatas/diasor-forras/diasor_07.py  # a 7. modul diasora (python-pptx)
```

A `main` ágra feltöltéskor a GitHub Actions lefordítja és a `gh-pages` ágon közzéteszi a webhelyet. A diasorok bináris fájljai az `oktatas-anyagok` ágon vannak.

## Licenc

Szöveg, ábrák, diasorok: [CC BY-NC-SA 4.0](LICENSE) · kód, alkalmazások, plugin: [MIT](LICENSE-CODE).

## Hivatkozás

```bibtex
@book{abonyi2027vibecoding,
  author    = {ifj. Abonyi, János and Abonyi, János},
  title     = {A vibe codingtól az ágensalapú szoftverfejlesztésig. A tervezéstől az üzemeltetésig, Claude Code-dal},
  publisher = {Pannon Egyetem},
  address   = {Veszprém},
  year      = {2027},
  note      = {Munkaváltozat},
  url       = {https://complexsystemsintelligence.github.io/vibe-coding/}
}
```
