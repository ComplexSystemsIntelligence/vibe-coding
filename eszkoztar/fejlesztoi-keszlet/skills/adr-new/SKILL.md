---
name: adr-new
description: Új architekturális döntésnapló (ADR) a docs/adr/ mappában, sorszámozva, a csapat sablonja szerint. Használd, ha egy tervezési döntést rögzíteni kell (adatbázis, hitelesítés, keretrendszer, integráció).
argument-hint: "[a döntés rövid címe]"
---

# Új ADR

1. Keresd meg a `docs/adr/` legnagyobb sorszámát; az új fájl: `docs/adr/NNNN-<rövid-cím>.md` (négyjegyű sorszám).
2. Sablon: `docs/templates/ADR.md`, ha van; különben: Kontextus, Döntés, Megfontolt alternatívák, Következmények, MI-közreműködés.
3. A kontextusba a kódbázis és a SPEC valós korlátai kerüljenek, fájlhivatkozással. Az alternatívák mindegyikénél legyen előny és hátrány.
4. Állapot: „javasolt”. Az MI-közreműködés mezőbe írd: „A tervezetet Claude Code készítette; átnézte és jóváhagyta: …”.
5. Ne fogadd el a döntést a felhasználó helyett.
