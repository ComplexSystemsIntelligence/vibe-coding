#!/usr/bin/env python3
"""A könyv gépi ellenőrzései (a szerzői stílusútmutató és a fogalmi sorrend).

Használat a tároló gyökeréből:
    python3 _shared/scripts/ellenor.py            # minden ellenőrzés
    python3 _shared/scripts/ellenor.py stilus     # csak a stílus
    python3 _shared/scripts/ellenor.py sorrend    # csak a fogalmi sorrend

Kilépési kód: 1, ha HIBA szintű eltérés van (tiltott kifejezés, ikon, időkeret a gyakorlatban,
fogalom a bevezetése előtt); a FIGYELMEZTETÉS nem állítja meg a fordítást.
"""
import re
import sys
from pathlib import Path

GY = Path(__file__).resolve().parents[2]

TILTOTT = ["döntési mátrix", "döntési kapu", "rubrika", "csővezeték", "90 napos"]
IKON = re.compile("[✅❌✔✖✓✗\U0001F300-\U0001FAFF⭐⚠]")

# a jelölések és szakszavak bevezető fejezete (a KOZOS2.md szerinti rend)
BEVEZETES = [
    (r"\bREQ-\d", 7, "REQ-azonosító"),
    (r"\bK-\d{1,2}\b", 7, "nyitott kérdés (K-)"),
    (r"\bR[012]\b", 5, "kockázati osztály (R0–R2)"),
    (r"\bF[0-7]\b", 5, "fázis (F0–F7)"),
    (r"\bJ[1-5]\b", 5, "jóváhagyási pont (J1–J5)"),
    (r"\bADR\b", 8, "ADR"),
    (r"\bPLAN\.md\b", 8, "PLAN.md"),
    (r"\bTASKS\.md\b", 8, "TASKS.md"),
    (r"\bSPEC\.md\b", 7, "SPEC.md"),
    (r"\bhook", 4, "hook"),
    (r"\balágens", 4, "alágens"),
    (r"\bplugin", 4, "plugin"),
    (r"\bCLAUDE\.md\b", 3, "CLAUDE.md"),
    (r"\bworktree", 6, "worktree"),
    (r"\bplan mód", 3, "plan mód"),
    (r"\bEARS\b", 7, "EARS"),
]


def fajlok():
    for kotet in ("kezikonyv/fejezetek", "gyakorlat/laborok"):
        for f in sorted((GY / kotet).glob("[0-9][0-9]-*.qmd")):
            yield f
    for f in [GY / "kezikonyv" / "index.qmd", GY / "gyakorlat" / "index.qmd"]:
        if f.exists():
            yield f


def szoveg_sorok(f: Path):
    """A sorok a kódblokkok, a HTML-megjegyzések és a YAML-fej nélkül."""
    kod = False
    for n, sor in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if sor.lstrip().startswith("```"):
            kod = not kod
            continue
        if kod or sor.lstrip().startswith("<!--"):
            continue
        yield n, sor


def stilus():
    hiba = figy = 0
    for f in fajlok():
        rel = f.relative_to(GY)
        kezikonyv = "kezikonyv" in rel.parts
        gyakorlat = "gyakorlat" in rel.parts
        for n, sor in szoveg_sorok(f):
            kis = sor.lower()
            for t in TILTOTT:
                if t in kis:
                    print(f"HIBA {rel}:{n}: tiltott kifejezés: „{t}”"); hiba += 1
            if IKON.search(sor):
                print(f"HIBA {rel}:{n}: ikon vagy emoji"); hiba += 1
            if gyakorlat and re.search(r"\b\d+\s*(perc|órás|óra alatt|percben|perces)\b", kis):
                print(f"HIBA {rel}:{n}: időkeret a gyakorlatban"); hiba += 1
            tiszta = re.sub(r"`[^`]*`", "", sor)
            tiszta = re.sub(r"\{[^}]*\}", "", tiszta)
            tiszta = re.sub(r"\]\([^)]*\)", "]", tiszta)
            if not tiszta.lstrip().startswith(("|", ":::", "!", "<")) and re.search(r'(^|\s)"[^"\n]{2,}"', tiszta):
                print(f"FIGYELMEZTETÉS {rel}:{n}: egyenes idézőjel a szövegben (helyesen: „…”)"); figy += 1
            if re.search(r"\w - \w", tiszta) and not tiszta.lstrip().startswith(("|", "-", "*")):
                print(f"FIGYELMEZTETÉS {rel}:{n}: kötőjel gondolatjel helyett (helyesen: –)"); figy += 1
            if kezikonyv and re.search(r"\b\d+\.\s*modul", kis):
                print(f"FIGYELMEZTETÉS {rel}:{n}: „modul” a kézikönyvben (helyesen: fejezet)"); figy += 1
    print(f"stílus: {hiba} hiba, {figy} figyelmeztetés")
    return hiba


def sorrend():
    hiba = 0
    for f in fajlok():
        m = re.match(r"^(\d\d)-", f.name)
        if not m:
            continue
        fej = int(m.group(1))
        rel = f.relative_to(GY)
        for n, sor in szoveg_sorok(f):
            for minta, bev, nev in BEVEZETES:
                if fej < bev and re.search(minta, sor):
                    # köznyelvi előreutalás („az 5. fejezetben …”) megengedett
                    if re.search(r"\b\d+\.\s*fejezet", sor) or "[-@sec-" in sor:
                        continue
                    print(f"HIBA {rel}:{n}: {nev} a bevezetése ({bev}. fejezet) előtt")
                    hiba += 1
    print(f"fogalmi sorrend: {hiba} eltérés")
    return hiba


def main(argv):
    mit = argv[0] if argv else "mind"
    h = 0
    if mit in ("mind", "stilus"):
        h += stilus()
    if mit in ("mind", "sorrend"):
        h += sorrend()
    return 1 if h else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
