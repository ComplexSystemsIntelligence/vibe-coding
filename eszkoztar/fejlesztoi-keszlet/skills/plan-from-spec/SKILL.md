---
name: plan-from-spec
description: Jóváhagyott SPEC.md-ből PLAN.md és TASKS.md készítése plan módban, a kód felderítése után. Használd, ha a specifikáció jóváhagyva (J1), és a megvalósítás tervezése következik.
argument-hint: "[a SPEC.md útvonala]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(git log *)
---

# Terv a specifikációból

1. Olvasd el a(z) $ARGUMENTS fájlt. Ha az állapota nem „jóváhagyva”, állj meg, és jelezd.
2. Derítsd fel a kapcsolódó kódot (alágenssel, ha nagy a kódbázis). Ne módosíts semmit.
3. Vázolj két-három megközelítést: érintett fájlok, kockázat, visszafordíthatóság, összhang a meglévő mintákkal. Ne válassz a felhasználó helyett; mondd meg, milyen információ döntené el.
4. A választott megközelítésből írd meg a `PLAN.md`-t és a `TASKS.md`-t a SPEC.md mellé (sablon: `docs/templates/PLAN.md`, ha van). Minden lépés legfeljebb kb. egyórás, önállóan tesztelhető, és REQ-azonosítókra hivatkozik. Minden REQ-hez tartozzon legalább egy lépés és egy teszt.
5. Ha a terv architekturális döntést tartalmaz, javasold a `/fejlesztoi-keszlet:adr-new` futtatását.
6. Zárásként: a terv a vezető fejlesztő jóváhagyására vár (J2); a megvalósítás új munkamenetben induljon.
