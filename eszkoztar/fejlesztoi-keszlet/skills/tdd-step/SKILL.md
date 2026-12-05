---
name: tdd-step
description: A TASKS.md egy lépésének végrehajtása piros–zöld–átszervezés ciklusban, megállással a bukó teszt után. Használd a megvalósítás során, lépésenként.
argument-hint: "[a TASKS.md útvonala] [lépés sorszáma, ha nem a következő]"
disable-model-invocation: true
---

# Egy lépés tesztvezérelten

1. Olvasd el a TASKS.md-t ($ARGUMENTS) és a hozzá tartozó SPEC.md-t. Válaszd ki a megadott vagy a következő nyitott lépést; idézd a REQ-azonosítóit.
2. **Piros.** Írd meg a lépés bukó tesztjét (vagy tesztjeit). A teszt neve vagy dokumentációja tartalmazza a REQ-azonosítót. Futtasd, és mutasd a kimenet lényegét: a tesztnek a várt okból kell buknia.
3. **Állj meg**, és kérd a felhasználó jóváhagyását a tesztre. Ne folytasd jóváhagyás nélkül.
4. **Zöld.** Írd meg a legkisebb kódot, amely a tesztet zöldre váltja. A tesztet a kódhoz igazítani tilos; ha a teszt hibás, állj meg, és mondd el, miért.
5. **Átszervezés.** Javíts a kód szerkezetén a viselkedés megváltoztatása nélkül; futtasd a teljes tesztkészletet és a kódelemzőt (a parancsok a CLAUDE.md-ben).
6. Pipáld ki a lépést a TASKS.md-ben, és javasolj commitüzenetet: `feat(REQ-xxx): …`. A commitot a felhasználó hagyja jóvá (J3).
7. Ha kiderül, hogy a specifikáció vagy a terv nem tartható, **ne dönts csendben**: írd le az eltérést, és javasold a SPEC.md vagy a PLAN.md módosítását.
