"""Óravázlatok önálló és vezetett tanuláshoz, a modulleírókból (oktatas/modulok/NN.yml).

Kimenet: oktatas/oravazlat/NN.html (egyfájlos oldal). Az óravázlat nyilvános: ugyanazt a
menetet mutatja, mint a gyakorlati útmutató tanulói útvonala, az oktató szemszögéből.
Időkeretet szándékosan nem tartalmaz; csak a lépések sorrendjét és kapcsolatát.
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

from . import kerdesek
from .teszt import CSS, logo_html, oldal, lapozo

ALAP = "https://complexsystemsintelligence.github.io/vibe-coding/"
TAROLO = "https://github.com/ComplexSystemsIntelligence/vibe-coding"
MINTAPROJEKT = "https://github.com/ComplexSystemsIntelligence/rendezvenynaptar"

EXTRA_CSS = """
.vazlat h3{font-family:'Raleway','Segoe UI',sans-serif;font-weight:700;font-size:1.02rem;color:var(--kek);margin:1rem 0 .4rem}
.vazlat ol.menet>li{margin:.55rem 0}
.egyseg{white-space:normal;color:inherit;border:1px solid #dbe2ea;border-radius:5px;padding:10px 14px;margin:10px 0;background:#fbfcfe}
.egyseg h4{margin:.1rem 0 .4rem;font-size:1rem;color:var(--sotet)}
.egyseg dl{display:grid;grid-template-columns:9.5rem minmax(0,1fr);gap:4px 12px;margin:0}
.egyseg dd{min-width:0;overflow-wrap:anywhere}
@media (max-width:600px){.egyseg dl{grid-template-columns:1fr}}
.egyseg dt{font-weight:600;color:var(--szurke);font-size:.9rem}
.egyseg dd{margin:0}
table.lefed{border-collapse:collapse;width:100%;font-size:.92rem}
@media (max-width:600px){table.lefed{display:block;overflow-x:auto}}
table.lefed th,table.lefed td{border-bottom:1px solid #e1e7ee;padding:5px 6px;text-align:left;vertical-align:top}
details.valasz summary{cursor:pointer;color:var(--zold);font-size:.9rem}
.javaslat{font-size:.9rem}
code{background:#eef2f6;padding:0 4px;border-radius:3px}
pre{background:#eef2f6;padding:8px 10px;border-radius:4px;overflow-x:auto}
footer{max-width:860px;margin:0 auto;padding:0 18px 30px;font-size:.85rem;color:var(--szurke)}
"""


def e(s) -> str:
    return html.escape(str(s if s is not None else ""))


def md(s) -> str:
    """Nagyon egyszerű inline markdown: `kód`, *dőlt*, **félkövér**."""
    t = e(s)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    return t


def szakaszcimek(gy: Path) -> dict:
    eredmeny = {}
    for f in sorted((gy / "kezikonyv" / "fejezetek").glob("*.qmd")):
        n = 0
        for sor in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^##\s+(.+?)\s*\{#(sec-[^\s}]+)[^}]*\}\s*$", sor)
            if m:
                n += 1
                eredmeny[m.group(2)] = (f.stem, n, m.group(1).strip())
    return eredmeny


def valasz(q: dict) -> str:
    t = q["tipus"]
    if t == "egy":
        return md(q["valaszok"][q["helyes"]])
    if t == "tobb":
        return "; ".join(md(q["valaszok"][i]) for i in q["helyes"])
    if t == "igaz":
        return "igaz" if q["helyes"] else "hamis"
    if t == "par":
        return "; ".join(f"{md(a)} – {md(b)}" for a, b in q["parok"])
    if t == "szam":
        return e(q.get("valasz")) + " " + e(q.get("egyseg", ""))
    return ""


def kerdes_html(q: dict) -> str:
    szoveg = q.get("kerdes") or ("Igaz vagy hamis? " + q.get("allitas", ""))
    magy = f" {md(q['magyarazat'])}" if q.get("magyarazat") else ""
    return (f"<li>{md(szoveg)}<details class=\"valasz\"><summary>Válasz</summary>"
            f"{valasz(q)}.{magy}</details></li>")


def lista(xs) -> str:
    if not xs:
        return ""
    if isinstance(xs, str):
        return md(xs)
    return "<ul>" + "".join(f"<li>{md(x)}</li>" for x in xs) + "</ul>"


def egy_vazlat(nn: str, m: dict, gy: Path, cimek: dict, bankok: dict, cfg: dict, logo: str) -> str:
    fajl = m.get("fejezet") or ""
    cim = m.get("cim", "")
    modul = int(m.get("modul", int(nn)))
    van_fejezet = (gy / "kezikonyv" / "fejezetek" / f"{fajl}.qmd").exists()
    kurl = f"{ALAP}kezikonyv/fejezetek/{fajl}.html" if van_fejezet else None
    gyfajl = next((p.stem for p in (gy / "gyakorlat" / "laborok").glob(f"{nn}-*.qmd")), fajl)
    gurl = f"{ALAP}gyakorlat/laborok/{gyfajl}.html"
    bank = bankok.get(nn, [])
    per = {}
    for q in bank:
        per.setdefault(q.get("szakasz"), []).append(q)

    r = ['<main class="vazlat">']
    r.append('<section><h2>Az óravázlatról</h2>'
             '<p>Ez a vázlat ugyanazt a menetet mutatja, mint a gyakorlati útmutató <em>tanulói útvonala</em>, '
             'az órát vezető oktató szemszögéből. Nyilvános: a hallgató is használhatja, hogy maga vezesse a saját tanulását. '
             'Időkeretet szándékosan nem adunk meg; a részek sorrendje és kapcsolata a lényeg, a tempót a csoport határozza meg.</p>'
             '<p><strong>Anyagok:</strong> '
             + (f'<a href="{kurl}" target="_blank" rel="noopener">kézikönyv</a> · ' if kurl else '')
             + f'<a href="{gurl}" target="_blank" rel="noopener">gyakorlat</a>'
             + (f' · <a href="../diasorok/{fajl}.pptx">diasor (PPTX)</a> · <a href="../diasorok/{fajl}.pdf">diasor (PDF)</a>' if van_fejezet else '')
             + (f' · <a href="../tesztek/{nn}.html">fejezetteszt</a>' if bank else '')
             + '</p></section>')

    # előfeltételek és kiindulás
    blokk = ['<section><h2>Előkészítés</h2>']
    if m.get("elofeltetelek"):
        blokk.append("<h3>Előfeltételek</h3>" + lista(m["elofeltetelek"]))
    if m.get("kiindulas"):
        blokk.append("<h3>Kiinduló állapot a mintaprojektben</h3>"
                     f"<pre>git clone {MINTAPROJEKT}.git\ncd rendezvenynaptar\n"
                     f"git switch -c sajat-{nn} {e(m['kiindulas'])}</pre>")
        if m.get("mintamegoldas"):
            blokk.append(f"<p>A mintamegoldás: <code>{e(m['mintamegoldas'])}</code> "
                         f"(<code>git diff {e(m['kiindulas'])} {e(m['mintamegoldas'])}</code>).</p>")
    blokk.append("</section>")
    r.append("".join(blokk))

    egysegek = m.get("egysegek") or []
    if egysegek:
        r.append("<section><h2>Tanulási eredmények</h2><ol>"
                 + "".join(f"<li>{md(x.get('eredmeny', ''))}</li>" for x in egysegek) + "</ol></section>")

    # a menet
    r.append("<section><h2>A menet</h2><ol class=\"menet\">")
    if m.get("nyito"):
        r.append(f"<li><strong>Ráhangolás.</strong> {md(m['nyito'])} "
                 + (f'(<a href="{kurl}" target="_blank" rel="noopener">a fejezet nyitó esete</a>)' if kurl else "") + "</li>")
    if bank and van_fejezet:
        r.append("<li><strong>Felidézés.</strong> A fejezet elején álló <em>Mit tudsz már?</em> kérdések: "
                 "aki biztos a válaszában, az adott egységnél gyorsabban haladhat; ahol sok a bizonytalanság, ott több idő jut a magyarázatra.</li>")
    r.append("<li><strong>Egységenként: magyarázat, ellenőrzés, gyakorlás.</strong>")
    for i, x in enumerate(egysegek, 1):
        sz = x.get("szakasz", "")
        cimadat = cimek.get(sz)
        scim = cimadat[2] if cimadat else x.get("cim", "")
        surl = f"{ALAP}kezikonyv/fejezetek/{cimadat[0]}.html#{sz}" if cimadat else None
        k = per.get(sz, [])
        ell = k[1:3] if len(k) >= 3 else k[1:] or k[:1]
        sorok = [f'<div class="egyseg"><h4>{i}. egység: '
                 + (f'<a href="{surl}" target="_blank" rel="noopener">{md(scim)}</a>' if surl else md(scim)) + "</h4><dl>"]
        sorok.append(f"<dt>Cél</dt><dd>{md(x.get('eredmeny', ''))}</dd>")
        if x.get("magyarazat"):
            sorok.append(f"<dt>Magyarázat</dt><dd>{md(x['magyarazat'])}"
                         + (f" (diák: {', '.join(str(d) for d in x['diak'])})" if x.get("diak") else "") + "</dd>")
        if x.get("bemutato"):
            sorok.append(f"<dt>Élő bemutató</dt><dd>{md(x['bemutato'])}</dd>")
        if ell:
            sorok.append("<dt>Ellenőrizd magad</dt><dd><ol>" + "".join(kerdes_html(q) for q in ell) + "</ol></dd>")
        fsz = x.get("feladat", i)
        sorok.append(f'<dt>Gyakorlás</dt><dd><a href="{gurl}#sec-labor-{nn}-{fsz}" target="_blank" rel="noopener">'
                     f"{fsz}. feladat</a> (alapfeladat; a gyorsabban haladóknak a bővítő feladat)</dd>")
        if x.get("elakadasok"):
            sorok.append(f"<dt>Tipikus elakadások</dt><dd>{lista(x['elakadasok'])}</dd>")
        sorok.append("</dl></div>")
        r.append("".join(sorok))
    r.append("</li>")
    if m.get("hibakereso"):
        r.append(f'<li><strong>Találd meg a hibát.</strong> {md(m["hibakereso"])} '
                 f'(<a href="{gurl}#sec-labor-{nn}-hiba" target="_blank" rel="noopener">feladat</a>)</li>')
    if m.get("osszegzo"):
        r.append(f'<li><strong>Összegző feladat.</strong> {md(m["osszegzo"])} '
                 f'(<a href="{gurl}#sec-labor-{nn}-osszegzo" target="_blank" rel="noopener">feladat</a>)</li>')
    r.append("<li><strong>Zárás.</strong> Tanulási napló a gyakorlat végén"
             + (f', a fejezet <em>Ismétlés</em> kérdései és a <a href="../tesztek/{nn}.html">fejezetteszt</a>' if bank else "")
             + ".</li></ol></section>")

    if m.get("tartalek"):
        r.append(f"<section><h2>Ha az élő bemutató elakad</h2><p>{md(m['tartalek'])}</p></section>")
    if m.get("valtozatok"):
        v = m["valtozatok"]
        nevek = {"jelenleti": "Jelenléti óra", "online": "Online óra", "forditott": "Fordított osztályterem"}
        r.append("<section><h2>Változatok</h2><dl>"
                 + "".join(f"<dt><strong>{nevek.get(k, k)}</strong></dt><dd>{md(t)}</dd>" for k, t in v.items())
                 + "</dl></section>")

    # lefedettség
    if egysegek:
        sor = []
        for i, x in enumerate(egysegek, 1):
            sz = x.get("szakasz", "")
            cimadat = cimek.get(sz)
            n_k = len(per.get(sz, []))
            sor.append(f"<tr><td>{i}.</td><td>{md(x.get('eredmeny', ''))}</td>"
                       f"<td>{md(cimadat[2]) if cimadat else e(sz)}</td><td>{n_k}</td><td>{e(x.get('feladat', i))}.</td></tr>")
        r.append("<section><h2>Lefedettség</h2><p>Minden tanulási eredményhez tartozik szakasz, kérdés és gyakorlati feladat.</p>"
                 "<table class=\"lefed\"><thead><tr><th></th><th>Tanulási eredmény</th><th>Szakasz</th>"
                 "<th>Kérdés</th><th>Feladat</th></tr></thead><tbody>" + "".join(sor) + "</tbody></table></section>")
    if m.get("bizonyitekok"):
        r.append("<section><h2>Mi igazolja a tanulási eredményeket?</h2>"
                 "<p>A mikrotanúsítványhoz gyűjthető bizonyítékok:</p>" + lista(m["bizonyitekok"]) + "</section>")

    cimke = urllib.parse.quote(f"Óravázlat, {modul}. modul: javaslat")
    r.append(f'<section class="javaslat"><h2>Javaslat a vázlathoz</h2><p>Kipróbáltad ezt a menetet? Ha valami nem működött, '
             f'vagy van jobb ötleted, <a href="{TAROLO}/issues/new?title={cimke}" target="_blank" rel="noopener">írd meg nekünk</a>. '
             f'Az óravázlatok a visszajelzésekből fejlődnek.</p></section>')
    r.append("</main>")
    r.append(f'<footer><a href="../index.html">Az összes óra anyagai</a> · {e(cfg["konyvcim"])} – {e(cfg["szerzo"])}, Pannon Egyetem</footer>')
    cim_teljes = f"Óravázlat – {modul}. modul: {cim}" if modul else f"Óravázlat – {cim}"
    return oldal(cim_teljes, cfg["konyvcim"], "".join(r), logo, f"<style>{EXTRA_CSS}</style>")


def fo(argv=None):
    import argparse
    import yaml
    ap = argparse.ArgumentParser(description="Óravázlatok a modulleírókból")
    ap.add_argument("--gyoker", default=".")
    a = ap.parse_args(argv)
    gy = Path(a.gyoker).resolve()
    cfg = json.loads((gy / "oktatas" / "konyv.json").read_text(encoding="utf-8"))
    logo = logo_html(gy, cfg)
    cimek = szakaszcimek(gy)
    bankok = {}
    for f in sorted((gy / "oktatas" / "kerdesek").glob("*.txt")):
        try:
            bankok[f.stem] = kerdesek.beolvas(f, f.stem)["kerdesek"]
        except ValueError as ex:
            print("HIBA:", ex, file=sys.stderr)
    ki = gy / "oktatas" / "oravazlat"
    ki.mkdir(parents=True, exist_ok=True)
    db = 0
    fajlok = sorted((gy / "oktatas" / "modulok").glob("*.yml"))
    for i, f in enumerate(fajlok):
        m = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        lap = egy_vazlat(f.stem, m, gy, cimek, bankok, cfg, logo)
        e_ = fajlok[i - 1].stem if i > 0 else None
        k_ = fajlok[i + 1].stem if i + 1 < len(fajlok) else None
        nav = lapozo(f"{e_}.html" if e_ else None, f"{k_}.html" if k_ else None,
                     f"{int(e_)}. modul" if e_ else "", f"{int(k_)}. modul" if k_ else "")
        lap = lap.replace('<footer><a href="../index.html">', nav + '<footer><a href="../index.html">', 1)
        (ki / f"{f.stem}.html").write_text(lap, encoding="utf-8")
        db += 1
    print(f"óravázlatok: {db}")
    return 0
