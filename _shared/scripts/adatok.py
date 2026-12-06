#!/usr/bin/env python3
"""A szűrők adatállománya: kérdésbankok és modulleírók egyetlen JSON-fájlban.

Kimenet: _shared/_gen/adatok.json
  {"kerdesek": {"sec-…": [kérdés, …], …},      # szakaszonként, a bankbeli sorrendben
   "fejezet_szakaszai": {"08": ["sec-…", …]},   # a fejezet szakaszai a bank sorrendjében
   "modulok": {"08": {…modulleíró…}},
   "szakaszcimek": {"sec-…": {"fejezet": "08", "cim": "…", "fajl": "08-backend", "sorszam": 1}}}

Futtatás: a prepare.py hívja (Quarto pre-render), de kézzel is indítható.
"""
import json
import re
import sys
from pathlib import Path

GYOKER = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(GYOKER / "oktatas" / "generator"))
from oktatas.kerdesek import beolvas  # noqa: E402


def szakaszcimek():
    eredmeny = {}
    for f in sorted((GYOKER / "kezikonyv" / "fejezetek").glob("*.qmd")):
        nn = f.name[:2]
        sorszam = 0
        for sor in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^##\s+(.+?)\s*\{#(sec-[^\s}]+)[^}]*\}\s*$", sor)
            if m:
                sorszam += 1
                eredmeny[m.group(2)] = {"fejezet": nn, "cim": m.group(1).strip(),
                                        "fajl": f.stem, "sorszam": sorszam}
    return eredmeny


def main():
    kerdesek, fejezet_szakaszai = {}, {}
    for f in sorted((GYOKER / "oktatas" / "kerdesek").glob("*.txt")):
        nn = f.stem
        try:
            bank = beolvas(f, nn)
        except ValueError as e:
            print(f"adatok: {e}", file=sys.stderr)
            continue
        sorrend = []
        for q in bank["kerdesek"]:
            sz = q.get("szakasz")
            if not sz:
                continue
            kerdesek.setdefault(sz, []).append(q)
            if sz not in sorrend:
                sorrend.append(sz)
        fejezet_szakaszai[nn] = sorrend
    modulok = {}
    try:
        import yaml
        for f in sorted((GYOKER / "oktatas" / "modulok").glob("*.yml")):
            try:
                modulok[f.stem] = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as e:
                print(f"adatok: {f.name}: {e}", file=sys.stderr)
    except ImportError:
        print("adatok: nincs PyYAML, a modulleírók kimaradnak", file=sys.stderr)
    # a fogalomtár szakszavai a tárgymutatóhoz: a táblázat első oszlopa („szó, másik alak (megjegyzés)”)
    fogalmak = []
    szt = GYOKER / "kezikonyv" / "fuggelek" / "e-szoszedet.qmd"
    if szt.exists():
        for sor in szt.read_text(encoding="utf-8").splitlines():
            if not sor.startswith("|") or sor.startswith("|:") or sor.startswith("| Magyar") or sor.startswith("|--"):
                continue
            cella = sor.strip("|").split("|")[0]
            cella = re.sub(r"\(.*?\)", "", cella)
            for szo in cella.split(","):
                szo = re.sub(r"[*_`]", "", szo).strip()
                if 1 < len(szo) < 60:
                    fogalmak.append(szo)
    ki = GYOKER / "_shared" / "_gen"
    ki.mkdir(parents=True, exist_ok=True)
    (ki / "adatok.json").write_text(json.dumps(
        {"kerdesek": kerdesek, "fejezet_szakaszai": fejezet_szakaszai,
         "modulok": modulok, "szakaszcimek": szakaszcimek(), "fogalmak": fogalmak},
        ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
