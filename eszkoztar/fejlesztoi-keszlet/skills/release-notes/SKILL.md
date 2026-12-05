---
name: release-notes
description: Kiadási jegyzet a legutóbbi címke óta készült commitokból, technikai és felhasználói változatban. Használd kiadás előtt.
argument-hint: "[előző címke, alapértelmezés: a legutóbbi]"
disable-model-invocation: true
allowed-tools: Bash(git log *), Bash(git describe *), Bash(git tag *), Read
---

# Kiadási jegyzet

1. Határozd meg a tartományt: $ARGUMENTS, vagy `git describe --tags --abbrev=0` óta.
2. Gyűjtsd ki a commitokat (`git log --pretty=format:'%h %s'`), és csoportosítsd a Conventional Commits típusai szerint (feat, fix, docs, refactor, test, chore). A REQ-azonosítókat tartsd meg.
3. Írj két változatot: (a) technikai, a fejlesztőknek; (b) felhasználói, közérthetően, a látható változásokról. Ne állíts olyat, ami a commitokból nem következik.
4. Javasolj szemantikus verziószámot (MAJOR.MINOR.PATCH) indoklással.
