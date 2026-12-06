#!/usr/bin/env python3
"""A 13. modul diasora: Kódminőség, kódátnézés és biztonság."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 13. modul")

d.cimdia("Kódminőség, kódátnézés és biztonság", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 13. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/13-minoseg-biztonsag.html\nGyakorlat: {WEB}/gyakorlat/laborok/13-minoseg-biztonsag.html\nMintamegoldás: rendezvenynaptar, m13-start → m13-kesz; 9. pull request; SPEC 006, ADR-0010.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár egy valódi biztonsági hibát javít, és rétegzett kontrollokat kap.")
for i, (a, b) in enumerate([("01", "Kódátnézés ágenssel és emberrel"), ("02", "Statikus ellenőrzés"), ("03", "Webes biztonság"), ("04", "MI-specifikus kockázatok"), ("05", "Titkok és függőségek")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["független átnézést szervez", "támadói tesztet ír", "statikus ellenőrzést kikényszerít", "beépített védelmet ad", "kezeli az MI-specifikus kockázatokat"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A fordított perjel", """A bejelentkezés visszatérési címe két ellenőrzésen ment át: perjellel kezdődjön, és ne kettővel. A „/\\tamado.example” mindkettőn átment – a böngésző viszont a fordított perjelet perjelnek veszi, így idegen gépre vitt volna. Ágens írta, ágens tesztelte, két ember átnézte; két kiadáson át megmaradt.""",
               lead="A teszt a szándékot igazolta, a támadást nem.")
d.nagyszamok(s, [("45%", "biztonsági hibás eset", "Veracode 2025: 80 feladat, 100+ modell"), ("19,7%", "nem létező csomagnév", "Spracklen et al., USENIX Security 2025"), ("13", "típushiba az első mypy-futáson", "a rendezvénynaptárban")], y=2.3, h=2.7)
d.kulcs(s, "Egy ellenőrzés helyett több, különböző elven működő réteg.", y=5.3)

d.szakasz("01", "Kódátnézés ágenssel és emberrel", "Ki mit nézzen át, és mihez mérje a változást?",
          ["Független, friss kontextusú átnézést szervez", "Az ember szerepét kijelöli", "Biztonsági átnézést futtat a fenyegetésmodellhez mérve"], "Szakasznyitó.")

s = d.tartalom("01 · Átnézés", "Független szem, két erősség", """A kódot író munkamenet a saját hibáit nehezen látja: az átnéző friss kontextusú alágens vagy külön munkamenet, csak a változással, a SPEC-kel és a szabályokkal. Az ágens: minden sor, SPEC-összevetés, gyanús minták. Az ember: érthetőség, felelősség, illeszkedés. Biztonsági változásnál: /security-review a docs/biztonsag.md fenyegetésmodelljéhez mérve.""")
d.kartyak(s, [("Ágens (friss kontextus)", ["minden sort végigolvas", "SPEC elfogadási kritériumai", "gyanús minták, bizonyítékkal"]), ("Ember", ["érthető-e másnak is?", "ki felel érte?", "illik-e a rendszerbe?"]), ("/security-review", ["az ág változásain", "fenyegetésmodellhez mérve", "**támadói teszt a talált hibára**"])], y=2.65, h=2.7, szin=[KEK, ZOLD, NARANCS], meret=12.5)

s = d.tartalom("01 · Futó eset", "A javítás és a két teszt", """A fenyegetésmodell írásakor az ágensnek bizonyítékot kellett keresnie minden kontrollra; a meglévő teszt egyetlen szabályos esetet nézett. Az ismert trükkök – teljes cím, két perjel, fordított perjel, vezérlőkarakter, javascript: séma – közül a fordított perjel átment. Javítás: csak gépnév és séma nélküli útvonal; paraméteres és tulajdonságalapú teszt.""")
d.kod(s, "api/app/oidc.py (részlet)", ["def biztonsagos_vissza(cel: str) -> str:", '    if (not cel.startswith("/") or cel.startswith("//")', '            or "\\\\" in cel or vezérlőkarakter(cel)', "            or urlsplit(cel).scheme or urlsplit(cel).netloc):", '        return "/"', "    return cel"], y=2.55, h=2.8, meret=12.5)
d.oldalkartya(s, "Hypothesis-teszt", ["tetszőleges szövegre:", "perjellel kezdődik", "nem két perjellel", "nincs gépnév – soha"], y=2.55, h=2.8)

d.szakasz("02", "Statikus ellenőrzés", "Hogyan lesz az elemzés megkerülhetetlen?",
          ["Négy réteget állít be", "Hookban és CI-ben is futtatja", "A talált hibákat kategorizálja"], "Szakasznyitó.")

s = d.tartalom("02 · Rétegek", "Futtatás nélkül, megkerülhetetlenül", """Formázó és kódelemző (ruff S-szabályokkal, oxlint); típusellenőrzés (TypeScript, mypy); adatfolyam-elemzés (CodeQL); titokkeresés (gitleaks). Minden a „kész” hook gyors körében és a CI-kapuban is: a hook olcsón jelez, a CI akkor is fog, ha a hookot kikerülték.""")
d.tablazat(s, ["Réteg", "Eszköz", "Hol fut"], [["formázó, kódelemző", "ruff (S), oxlint", "hook + CI"], ["típusellenőrzés", "mypy, TypeScript", "hook + CI"], ["adatfolyam-elemzés", "CodeQL", "CI + hetente"], ["titokkeresés", "titokvédelmi hook, gitleaks", "írásonként + CI"]], y=2.65, oszlop=[3.6, 4.2, 3.65], meret=13, sormag=0.52)
d.kulcs(s, "A mypy 13 hibája: egyik sem okozott hibás működést – mind ki nem mondott feltevés volt.", y=5.3)

d.szakasz("03", "Webes biztonság", "Hol tart a rendezvénynaptár az OWASP Top 10:2025 szerint?",
          ["Kategóriánként kontrollt rendel", "Biztonsági fejléceket ad", "A fejléceket tesztben is érvényesíti"], "Szakasznyitó.")

s = d.tartalom("03 · OWASP", "Top 10:2025 – gondolkodási keret, nem ellenőrzőlista", """A nyolcadik kiadás: első a hozzáférés-szabályozás (benne a kéréshamisítás), új az ellátási lánc (A03) és a kivételes helyzetek kezelése (A10). A rendezvénynaptár docs/biztonsag.md-je kategóriánként a saját kontrollt írja le, bizonyítékkal.""")
d.tablazat(s, ["Kategória", "Kontroll"], [["A01 hozzáférés", "backend-ellenőrzés, 401-teszt, saját útvonalra átirányítás"], ["A02 beállítás", "fejlesztői bejelentkezés élesben tilos, fejlécek"], ["A03 ellátási lánc", "zárolás, Dependabot, audit, SBOM"], ["A05 injektálás", "paraméterezett lekérdezés, szöveges megjelenítés"], ["A10 kivételes helyzet", "RFC 9457, belső részlet nélkül"]], y=2.55, oszlop=[3.4, 8.05], meret=12.5, sormag=0.48)

s = d.tartalom("03 · Fejlécek", "CSP egy helyen – a tesztek is ezzel futnak", """Szkript, stílus, kép, kapcsolat csak saját eredetről; bővítmény nincs; beágyazás tiltva; unsafe-inline nincs. Mellette HSTS, nosniff, hivatkozói és engedélyszabály. Egy fájl (web/biztonsag.conf): az nginx és a Playwright előnézeti szervere is ebből dolgozik; a CI a kész képen több címen ellenőriz.""",
               lead="Buktató: a location blokk saját add_headerje elnyeli a szerverszintű fejléceket.")
d.kod(s, "web/biztonsag.conf (részlet)", ["add_header Content-Security-Policy", '  "default-src \'self\'; script-src \'self\';', "   object-src 'none'; frame-ancestors 'none'; …\" always;", 'add_header X-Content-Type-Options "nosniff" always;', "…", "location /assets/ {", "  include /etc/nginx/biztonsag.conf;   # különben elveszne", "  …"], y=2.55, h=3.0, meret=12)
d.oldalkartya(s, "CI-ellenőrzés", ["/, /manifest.webmanifest, /sw.js", "CSP és nosniff mindenhol", "a Playwright-tesztek a CSP-vel futnak"], y=2.55, h=3.0)

d.szakasz("04", "MI-specifikus kockázatok", "Mi változik, ha a kódot ágens írja?",
          ["Kezeli a promptinjektálást", "Ellenőrzi az új csomagneveket", "Skillt, plugint, MCP-szervert átnéz"], "Szakasznyitó.")

s = d.tartalom("04 · Kockázatok", "Az olvasott szöveg adat", """Promptinjektálás: az OWASP LLM-lista első helye; issue, PR, napló, rendezvényleírás – mind bemenet. Nem létező csomagnév: 19,7% a vizsgált javaslatokban, ismétlődő nevekkel – előre regisztrálható. Skill, plugin, MCP: ellátási lánc; az Anthropic az MCP-szervereket nem auditálja.""")
d.kep(s, str(KEP / "biztonsagi-retegek.png"), y=2.2, h=3.0)
d.kulcs(s, "Az MCP-szerver kimondja: a cím és a leírás adat, nem utasítás – a kliensoldali ágensnek is.", y=5.45)

d.szakasz("05", "Titkok és függőségek", "Hogyan marad titok a titok, és tiszta a függőség?",
          ["Titkot hookkal és előzmény-vizsgálattal véd", "Függőséget hetente vizsgál", "Szoftverjegyzéket készít"], "Szakasznyitó.")

s = d.tartalom("05 · Titkok, függőségek", "Megelőzés, mert törölni nem lehet", """A tárolóba került titkot a verziótörténet megőrzi: cserélni kell. Három védelem: a .env olvasása tiltva; titokvédelmi hook (fajtát mond, értéket nem); gitleaks a teljes előzményen. Függőségek: zárolás, Dependabot (Expo együtt frissül), heti pip-audit, pnpm audit, npm audit – nem kapu; SBOM kiadásonként.""")
d.kartyak(s, [("Titokvédelmi hook", ["privát kulcs, API-kulcs, token", "valódi .env fájl", "**megtagad, de nem idéz**"]), ("Előzmény", ["gitleaks a CI-ban", "amit ember írt be", "**teljes történet**"]), ("Függőségek", ["Dependabot hetente", "audit hetente – nem kapu", "**SBOM minden kiadáshoz**"])], y=2.75, h=2.6, szin=[KEK, NARANCS, ZOLD], meret=12.5)

s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Független átnézés", "ágens + ember"), ("2 Támadói teszt", "paraméteres, tulajdonságalapú"), ("3 Statikus ellenőrzés", "hook + CI"),
       ("4 Beépített védelem", "fejlécek egy helyen"), ("5 A szöveg adat", "nincs éles jog"), ("6 Titok, függőség", "hook, audit, SBOM")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[3:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A hiba ott akadjon el, ahol a legolcsóbb javítani – és ha ott átjut, a következő rétegen.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A szerző kontextusa vakfoltot ad. 2. Szándékot igazolt, támadást nem. 3. Ki nem mondott feltevéseket. 4. A beinjektált szkript se fusson. 5. add_header öröklés. 6. Előre regisztrálható kártékony csomag. 7. A titok ne kerüljön naplóba. 8. Az új sebezhetőség nem a PR hibája.""")
d.oldalkartya(s, "Gondold végig", ["Miért friss kontextus?", "Miért nem fogta meg a teszt?", "Mit ad a mypy hiba nélkül is?", "Miért nincs unsafe-inline?", "Hová tűnik a fejléc?", "Miért veszélyes a kitalált csomagnév?", "Miért nem idéz a hook?", "Miért nem kapu az audit?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/13.html", y=5.8)

s = d.tartalom("Zárás", "A 13. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/13-minoseg-biztonsag.html · Kiindulás: m13-start · Minta: m13-kesz", lead="A kiinduló állapotban egy valódi hiba van – keresd meg.")
d.kartyak(s, [("1 Fenyegetésmodell", ["bizonyíték minden kontrollra"]), ("2 mypy", ["hibák kategorizálva"]), ("3 Titokvédelem", ["hook és gitleaks"]), ("4 Fejlécek", ["CSP, E2E-vel"]), ("5 CI", ["CodeQL, audit, SBOM"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: a hiba javítása támadói tesztekkel, zöld CI az új ellenőrzésekkel.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Veracode: 2025 GenAI Code Security Report", "Spracklen et al.: We Have a Package for You! (USENIX Security 2025)",
     "OWASP Top 10:2025 · OWASP Top 10 for LLM Applications 2025", "Claude Code Docs: Security; Hooks (2026)",
     "Mintaprojekt: specs/006-biztonsag, docs/adr/0010, docs/biztonsag.md, .claude/hooks/titokvedelem.py, web/biztonsag.conf (m13-kesz)"], meret=13, ter=5)

d.ment(KI / "13-minoseg-biztonsag.pptx")
print("kész:", len(d.prs.slides), "dia")
