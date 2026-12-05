<p align="center">
  <img src=".github/readme/borito-kezikonyv.png" width="240" alt="A kézikönyv borítója">
  <img src=".github/readme/borito-gyakorlat.png" width="240" alt="A gyakorlati útmutató borítója">
</p>

# Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel

**A tervezéstől az üzemeltetésig, Claude Code-dal** · ifj. Abonyi János, dr. Abonyi János · Pannon Egyetem · *munkaváltozat*

Nyílt hozzáférésű tankönyv arról, hogyan lehet MI-ágensekkel magabiztosan és kontrolláltan szoftvert fejleszteni: a vibe coding felfedező szabadságától a fegyelmezett, specifikáció-vezérelt, tesztekkel és jóváhagyásokkal biztosított munkáig. A könyv végigvezet egy teljes webes alkalmazás – egy egyetemi rendezvénynaptár – fejlesztésén, a követelményektől a backend, frontend, middleware és mobil rétegen, a tesztelésen és a CI/CD-n át a felhőbe telepítésig.

| | Web | Letöltés |
|---|---|---|
| Kézikönyv | [olvasás](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/) | [PDF](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/vibe-coding.pdf) · [EPUB](https://complexsystemsintelligence.github.io/vibe-coding/kezikonyv/vibe-coding.epub) |
| Gyakorlati útmutató | [olvasás](https://complexsystemsintelligence.github.io/vibe-coding/gyakorlat/) | [PDF](https://complexsystemsintelligence.github.io/vibe-coding/gyakorlat/vibe-coding-gyakorlat.pdf) |
| Órai anyagok | [diasorok és tesztek](https://complexsystemsintelligence.github.io/vibe-coding/oktatas/) | |
| Mintaprojekt | [rendezvenynaptar](https://github.com/ComplexSystemsIntelligence/rendezvenynaptar) | címkék: `mNN-start`, `mNN-kesz` |

## Fejlesztői készlet (Claude Code-plugin)

```bash
claude plugin marketplace add ComplexSystemsIntelligence/vibe-coding
claude plugin install fejlesztoi-keszlet@vibe-coding
```

Skillek: `spec-interview`, `spec-review`, `plan-from-spec`, `tdd-step`, `adr-new`, `pr-ready`, `release-notes`; alágensek: `spec-reviewer`, `code-reviewer`, `test-writer`, `security-reviewer`; sablonok: CLAUDE.md, SPEC, PLAN, TASKS, ADR, PR. Részletek: [eszkoztar/fejlesztoi-keszlet](eszkoztar/fejlesztoi-keszlet/README.md).

## Felépítés és állapot

| Rész | Modulok | Állapot |
|---|---|---|
| I. Alapok | 1. Vibe codingtól a fegyelmezett fejlesztésig · 2. Modell, prompt, kontextus · 3. A Claude Code felületei és a környezet | váz |
| II. Módszer és munkarend | 4. Módszertanok · 5. Git · **6. Követelmény és specifikáció** · 7. Architektúra | **6. kidolgozva** (fejezet, gyakorlat, diasor, teszt, alkalmazás) |
| III. Az alkalmazás rétegei | 8. Backend · 9. Frontend · 10. Middleware · 11. Mobil | váz |
| IV. Minőség és szállítás | 12. Tesztelés · 13. Minőség és biztonság · 14. CI/CD · 15. Felhő | váz |
| V. Csapat és szervezet | 16. Haladó Claude Code · 17. Felelős működtetés | váz |

A vázfejezetek tanulási eredményeit, szakaszait és gyakorlatát a `_shared/scripts/vaz_fejezetek.py` rögzíti; kidolgozáskor a fejezet a `KESZ` halmazba kerül.

## Tárolószerkezet

```
kezikonyv/        Quarto-könyv: fejezetek, függelékek, TikZ-ábrák
gyakorlat/        gyakorlatok, böngészős alkalmazások (alkalmazasok/src)
eszkoztar/        Claude Code-plugin (fejlesztoi-keszlet); a marketplace: .claude-plugin/
oktatas/          kérdésbankok, tesztgenerátor, diasorok forrása (diasor-forras/)
_shared/          közös stílusok, LaTeX, szűrők, szkriptek, betűk, logók, irodalom
landing/          nyitóoldal
```

## Fordítás

Quarto 1.8+, TeX Live (XeLaTeX), poppler-utils, Python 3.10+, a `_shared/fonts/ttf` betűi telepítve.

```bash
./build.sh                                  # mindkét kötet: HTML, PDF, EPUB → _site/
python3 oktatas/generator/keszit.py teszt   # önellenőrző tesztek
python3 oktatas/diasor-forras/diasor_06.py  # a 6. modul diasora (python-pptx)
```

A `main` ágra feltöltéskor a GitHub Actions lefordítja és a `gh-pages` ágon közzéteszi a webhelyet. A diasorok bináris fájljai az `oktatas-anyagok` ágon vannak.

## Licenc

Szöveg, ábrák, diasorok: [CC BY-NC-SA 4.0](LICENSE) · kód, alkalmazások, plugin: [MIT](LICENSE-CODE).

## Hivatkozás

```bibtex
@book{abonyi2026vibecoding,
  author    = {ifj. Abonyi, János and Abonyi, János},
  title     = {Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel. A tervezéstől az üzemeltetésig, Claude Code-dal},
  publisher = {Pannon Egyetem},
  address   = {Veszprém},
  year      = {2026},
  note      = {Munkaváltozat},
  url       = {https://complexsystemsintelligence.github.io/vibe-coding/}
}
```
