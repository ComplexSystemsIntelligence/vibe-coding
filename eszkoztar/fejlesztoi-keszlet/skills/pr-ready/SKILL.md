---
name: pr-ready
description: Ellenőrzés pull request előtt – tesztek, kódelemző, követelmény-lefedettség, hatókör, titkok – és a PR-leírás elkészítése. Használd, mielőtt pull requestet nyitsz.
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(git status)
---

# PR előtti ellenőrzés

1. Állapítsd meg a változtatás hatókörét: `git diff --stat origin/main...HEAD`. Keresd meg a kapcsolódó `specs/*/SPEC.md`-t.
2. Futtasd a CLAUDE.md-ben megadott kódelemző és teszt parancsokat. Mutasd a kimenet utolsó sorait; ha valami bukik, állj meg.
3. Készíts követelmény–teszt táblázatot: minden REQ-azonosítóhoz melyik teszt tartozik. Jelöld, ha egy követelménynek nincs tesztje.
4. Ellenőrizd, van-e hatókörön kívüli változtatás (a SPEC Nem cél szakasza és a TASKS.md alapján), és van-e a diffben titok, jelszó, token vagy személyes adat.
5. Javasold a független átnézést: „Egy alágenssel nézesd át a változtatást a SPEC.md ellen, csak a helyességet érintő hiányokat jelezze, a stílust ne.”
6. Írd meg a PR-leírást a `docs/templates/PR.md` (vagy a kézikönyv A. függeléke) szerint: mit és miért, követelmény–teszt táblázat, ellenőrzés, MI-közreműködés. A pull requestet ne nyisd meg magadtól.
