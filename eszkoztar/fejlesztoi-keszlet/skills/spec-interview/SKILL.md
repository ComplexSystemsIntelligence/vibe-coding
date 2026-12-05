---
name: spec-interview
description: Specifikációs interjú egy új funkcióhoz, amelynek eredménye a specs/<azonosító>/SPEC.md. Használd új funkció vagy user story elején, mielőtt kód születne, vagy ha a felhasználó azt kéri, hogy az ágens kérdezze ki a követelményekről.
argument-hint: "[azonosító] [rövid leírás]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(gh issue view *), Bash(git log *), Bash(git status)
---

# Specifikációs interjú

Feladat: specifikáció készítése a következőhöz: $ARGUMENTS

## Lépések

1. **Bemenet.** Ha az argumentumban jegyszám (#123) szerepel, olvasd be: `gh issue view 123`. Ha a projektben van `docs/mintaprojekt.md`, `docs/alapelvek.md` vagy `CLAUDE.md`, olvasd el.
2. **Felderítés, csak olvasva.** Térképezd fel a kapcsolódó kódot és dokumentációt. Ne módosíts semmilyen fájlt, amíg az interjú tart.
3. **Interjú.** Kérdezz az AskUserQuestion eszközzel, egyszerre legfeljebb négy kérdést, körönként egy-egy területre összpontosítva:
   - felhasználók és szerepkörök, jogosultságok;
   - állapotok és munkafolyamat (jóváhagyás, visszavonás, lemondás);
   - szélső esetek és hibakezelés (egyidejű módosítás, hiányzó adat, időtúllépés);
   - adatok és adatvédelem (személyes adat, láthatóság, megőrzés);
   - minőségi elvárások számszerűen (teljesítmény, hozzáférhetőség, rendelkezésre állás);
   - integrációk (honlap, értesítés, külső rendszerek);
   - hatókör: mi nem cél ebben a körben.
   Jó kérdés választás elé állít, és a válasznak következménye van a tervre. A nyilvánvaló kérdéseket hagyd ki. Ha egy válasz új kérdést vet fel, tedd fel a következő körben.
4. **Kockázati osztály.** Javasolj kockázati osztályt (R0 felfedező, R1 standard, R2 kritikus) egy mondatos indoklással; a döntés a felhasználóé.
5. **SPEC.md.** Ha a területek le vannak fedve, írd meg a `specs/<azonosító>-<rövid-név>/SPEC.md` fájlt. Sablon: a projekt `docs/templates/SPEC.md` fájlja, ha van, különben [a plugin sablonja](../../templates/SPEC.md). Szabályok:
   - minden funkcionális követelmény azonosítóval (REQ-001 …), MoSCoW-prioritással ([M], [S], [C]) és EARS-mintával (A rendszer … / Amikor …, a rendszer … / Amíg …, a rendszer … / Ha …, akkor a rendszer … / Ahol …, a rendszer …);
   - minden követelmény egyetlen, ellenőrizhető állítás;
   - elfogadási kritériumok Given–When–Then formában, REQ-hivatkozással;
   - a nem funkcionális követelmények számszerűek (NFR-01 …);
   - a Nem cél szakasz kitöltött;
   - **ne találj ki üzleti szabályt**: minden szám, határidő, jogosultsági szabály és kivétel, amelyet nem a felhasználótól kaptál, a Nyitott kérdések közé kerül (K-01 …), felelőssel;
   - a végén végponttól végpontig tartó ellenőrzési lépések.
6. **Zárás.** Ne írj kódot. Írd ki röviden: a fájl helyét, a követelmények számát, a nyitott kérdéseket és felelőseiket, és hogy a SPEC.md a termékgazda jóváhagyására vár (J1). Javasold a `/fejlesztoi-keszlet:spec-review` futtatását, és azt, hogy a tervezés új munkamenetben induljon.
