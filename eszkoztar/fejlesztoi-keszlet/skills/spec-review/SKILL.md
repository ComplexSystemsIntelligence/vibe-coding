---
name: spec-review
description: Egy SPEC.md független átnézése friss kontextusú alágenssel – teljesség, ellenőrizhetőség, kitalált üzleti szabályok. Használd, ha egy specifikáció vázlata elkészült, és jóváhagyás előtt áll.
argument-hint: "[a SPEC.md útvonala]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob
---

# A specifikáció független átnézése

Indítsd el a `spec-reviewer` alágenst a következő feladattal, és csak az alágens eredményét add vissza, saját kiegészítés nélkül:

> Nézd át a(z) $ARGUMENTS fájlt. Csak ezt a fájlt és a projekt `docs/templates/SPEC.md` sablonját olvasd el (ha nincs, a plugin `templates/SPEC.md` fájlját). Ne nézd a beszélgetés előzményeit és a kódot.

Az eredmény után kérd meg a felhasználót, hogy minden jelzésről döntsön: elfogadja, elveti, vagy nyitott kérdésként rögzíti. A fájlt ne módosítsd, amíg a felhasználó nem kéri.
