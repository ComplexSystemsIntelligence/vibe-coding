#!/usr/bin/env python3
"""A 10. modul diasora: Middleware és integráció."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 10. modul")

d.cimdia("Middleware és integráció", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 10. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/10-middleware.html\nGyakorlat: {WEB}/gyakorlat/laborok/10-middleware.html\nMintamegoldás: rendezvenynaptar, m10-kesz és m10-kozos-karbantartas; SPEC 002, SPEC 003, ADR-0005, ADR-0006.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Hat szakasz; a futó esetben a rendezvénynaptár összekapcsolódik a külvilággal: levelezés, SSO, naptárprogramok, kari honlapok, MI-ágensek.")
for i, (a, b) in enumerate([("01", "Middleware és SPEC 002"), ("02", "Háttérfolyamat, kimenő sor"), ("03", "Kapcsolódás a külvilághoz"), ("04", "A nyilvános felület védelme"), ("05", "Az ágens és a rendszer: MCP"), ("06", "Változáskérés: közös karbantartás")]):
    y = 1.4 + i * 0.7
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["szétválasztja a kérést és a hátteret", "kimenő sorral megbízható értesítést épít", "OIDC-t, iCalt, widgetet köt be", "sebességkorlátot tesz a nyilvános API-ra", "csak olvasó MCP-szervert ír", "változáskérést vezet végig"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Levél egy meg nem történt eseményről", """Az első éles napon két bejelentés: egy jóváhagyó olyan rendezvényről kapott levelet, amely nem is beküldött; a beküldés „néha fél percig gondolkodik”. Közös ok: a kód a kérés közben, közvetlenül küldte a levelet.
A rendszer határán a hibák nem a mi kódunkból, hanem a környezetből érkeznek – és az ágens a boldog útra optimalizál.""",
               lead="A belső logika determinisztikus és tesztelhető – a levelezőszerver, az SSO és a böngészők nem.")
d.kartyak(s, [("Lassú SMTP", ["a felhasználó vár a levélküldésre", "", "**A kérés útjában bizonytalan lépés.**"]), ("Visszagörgetés", ["a levél már elment, az állapotváltás nem történt meg", "", "**Az értesítés és az állapot szétvált.**"])],
          y=1.95, h=3.0, szin=[NARANCS, PIROS], meret=14.5)
d.kulcs(s, "Megoldás: kimenő sor – az értesítés a tranzakcióban jön létre, egy háttérfolyamat küldi.", y=5.25)

d.szakasz("01", "Middleware és SPEC 002", "Mi tartozik a rendszer határára, és hogyan lesz belőle specifikáció?",
          ["Megkülönbözteti a kétféle middleware-t", "Az integrációkra önálló SPEC-et ír", "A nyitott kérdéseket beállításként kezeli"], "Szakasznyitó.")

s = d.tartalom("01 · Áttekintés", "A rendezvénynaptár kapcsolatai", """Middleware szűkebben: a kérés útjába illesztett réteg (korlát, CORS); tágabban: ami a környezettel köt össze (sor, munkás, SSO, levelezés). SPEC 002: REQ-090…122, AC-ekkel. Nyitott kérdések előbb beállításként, üzleti alapérték nélkül; a döntés után: K-03 = 3 munkanap, K-08 = bárhonnan beágyazható (egység- és típusszűrés), K-09 = távoli MCP is.""",
               lead="Minden kifelé mutató csatorna csak a nyilvános adatot látja (NFR-03).")
d.kep(s, str(KEP / "integraciok.png"), y=1.9, h=3.75)
d.kulcs(s, "Döntés után a sorrend: SPEC → szerződés (0.4.0) → kód és tesztek – egyetlen, körülhatárolt PR.", y=5.75)

d.szakasz("02", "Háttérfolyamat és kimenő sor", "Mi kerüljön a kérés útjába, és hogyan lesz megbízható az értesítés?",
          ["Kimenő sort épít a tranzakcióban", "Zárolással és újrapróbálkozással küld", "Időfüggő viselkedést várakozás nélkül tesztel"], "Szakasznyitó.")

s = d.tartalom("02 · Kimenő sor", "Transactional outbox", """Az értesítés a kérés tranzakciójában a kimeno_ertesites táblába kerül; a munkás (python -m app.munkas) a véglegesítés után küldi. FOR UPDATE SKIP LOCKED: több munkás sem küld kétszer. Hiba: 1, 2, 4, 8, 16 perc, legfeljebb 6 próbálkozás; a hiba oka címzett nélkül.""",
               lead="ADR-0005: legalább egyszeri kézbesítés – a ritka kettőzés e-mailnél elfogadható.")
d.kep(s, str(KEP / "kimeno-sor.png"), y=1.9, h=3.0)
d.kulcs(s, "Helyben a levelek a Mailpitbe mennek (http://localhost:8025) – megnézhető, mit kapott volna a jóváhagyó.", y=5.1)

s = d.tartalom("02 · Tesztek", "Idő a tesztben: paraméter, nem várakozás", """Az ágens szívesen ír sleep-et vagy a valódi órára bízza a határidőt – lassú, véletlenszerűen bukó teszt. A mintaprojektben minden időfüggő függvény paraméterként kapja a „mostot”. Emlékeztető (REQ-026): egyedi kulcsú tábla biztosítja, hogy beküldésenként csak egy menjen.""")
d.kod(s, "tests/test_emlekezteto.py (részlet)", ["HETFO = datetime(2027, 5, 3, 10, 0,", "                 tzinfo=BUDAPEST)", "…", "assert _futtat(3, 6) == 0  # csütörtök: 3 munkanap",
      "assert _futtat(3, 7) == 1  # péntek: 4", "assert _futtat(3, 8) == 0  # szombat: nem újra"], h=3.2, meret=12.5)
d.oldalkartya(s, "AC-090a/b", ["visszagörgetés → nincs sor", "egy hiba → 2 perc múlva elmegy", "kétszer nem megy el", "6 próbálkozás után feladja", "a naplóban nincs címzett"], h=3.2)

d.szakasz("03", "Kapcsolódás a külvilághoz", "Hogyan kötjük be az SSO-t, a naptárprogramokat és a kari honlapokat?",
          ["OIDC-t bevált könyvtárral köt be", "RFC 5545 szerinti iCalt ad", "Egyedi HTML-elemet ágyaz be CORS-szal"], "Szakasznyitó.")

s = d.tartalom("03 · OIDC", "Egyetemi bejelentkezés", """Átirányítás state-tel, nonce-szal, PKCE-vel → kódcsere → az azonosító token ellenőrzése (Authlib) → felhasználó az e-mail alapján → saját, rövid munkamenet HttpOnly sütiben. A protokollt bevált könyvtár kezeli – a biztonsági protokollok kézi megvalósítása az a terület, ahol az ágens magabiztos, de hibás kódot írhat.""")
d.kartyak(s, [("Ellenőrzött e-mail", ["email_verified: false → 401 (AC-050b)"]), ("Nincs nyitott átirányítás", ["?vissza=//tamado.pelda → „/”"]),
              ("Előzetes felhasználó", ["az első belépéskor megkapja a valódi nevét (REQ-051)"])], y=1.5, h=2.8, szin=[KEK, PIROS, TURKIZ], meret=13.5)
d.kulcs(s, "A szolgáltatót a tesztekben helyettesítjük; a valódi SSO-val végzett próba kézi ellenőrzés telepítéskor.", y=4.6)

s = d.tartalom("03 · iCal", "Előfizethető naptár (RFC 5545)", """GET /api/public/events.ics?egyseg=… – a nyilvános lista adataival, személyes adat nélkül. Kis, kézzel írt generátor: minden szabály látható és tesztelhető.
Futó eset: egy "\\;" a kódban – a Python eltűrte, a tesztek zöldek voltak, csak egy figyelmeztetés jelezte. Azóta a tesztek -W error::SyntaxWarning kapcsolóval futnak.""")
d.tablazat(s, ["Szabály", "Miért"], [["≤ 75 oktettes sor, szóközös folytatás", "naptárprogramok sorkezelése; UTF-8-at nem vág ketté"], ["állandó UID", "a módosítás frissítés, nem új esemény (REQ-102)"],
    ["STATUS:CANCELLED", "lemondott rendezvény (REQ-103)"], ["\\, \\; \\\\ \\n jelölés", "egyértelmű mezőhatárok"], ["UTC-időpontok (Z)", "időzóna-független"]], y=2.6, oszlop=[4.6, 6.85], meret=12.5, sormag=0.5)
d.kulcs(s, "A figyelmeztetést ugyanúgy olvasni kell, mint a hibát – és ami lehet, legyen hiba.", y=5.75)

s = d.tartalom("03 · Widget", "Beágyazható naptár bármely honlapra", """Egyedi HTML-elem: egy szkript és egy elem bármely honlapon (K-08). Saját árnyék-DOM: a befogadó stílusa nem rontja el, és fordítva. A cím szövegként kerül be – rosszindulatú cím sem futtat kódot. Szűrés egységre, témára és campusra (SPEC 003). CORS: *, de csak GET, süti nélkül.""")
d.kod(s, "A kari honlap HTML-je", ['<script type="module"', '  src="https://rendezvenynaptar.uni-pannon.hu', '       /widget/rn-naptar.js"></script>', "", '<rn-naptar', '  api="https://rendezvenynaptar.uni-pannon.hu"', '  egyseg="2" tema="3,5" campus="1">', "</rn-naptar>"], h=3.4, meret=12.5)
d.oldalkartya(s, "Miért biztonságos a *?", ["csak GET, süti nélkül", "a nyilvános API ezt bejelentkezés nélkül is adja", "a terhelés ellen a sebességkorlát véd", "szűkíthető felsorolt eredetekre"], h=3.4)

d.szakasz("04", "A nyilvános felület védelme", "Hogyan védjük a bejelentkezés nélkül elérhető API-t a túlterheléstől?",
          ["Tokenvödröt ír tiszta függvényként", "429-et ad Retry-Afterrel", "Dokumentálja a megoldás határait"], "Szakasznyitó.")

s = d.tartalom("04 · Korlát", "Tokenvödör kliensenként", """Percenként 120 token kliensenként (technikai alapérték, PLAN 002); minden kérés elvesz egyet, a tokenek folyamatosan töltődnek. Üres vödör: 429 Too Many Requests (RFC 6585), RFC 9457 hiba, Retry-After. Middleware csak a /api/public/ útvonalakra – a bejelentkezett végpontokat nem érinti (teszt).""")
d.kartyak(s, [("Tiszta függvény", ["enged(kulcs, most) → várakozás másodpercben", "", "**A teszt egy másodpercet sem vár.**"]),
              ("Tudatos határ", ["memóriában, egy példányra", "több példány: proxy vagy közös tár", "", "**A 15. modul döntése, dokumentálva.**"])], y=1.5, h=3.3, szin=[ZOLD, NARANCS], meret=14)
d.kulcs(s, "Próba: 130 kérés egymás után – hányadiknál jön a 429?", y=5.1)

d.szakasz("05", "Az ágens és a rendszer: MCP", "Hogyan adhat a saját rendszerünk eszközt egy MI-ágensnek – biztonságosan?",
          ["Csak olvasó MCP-szervert ír", "Projekt hatókörben regisztrálja", "Integrációs teszttel a valódi indítási módot ellenőrzi"], "Szakasznyitó.")

s = d.tartalom("05 · MCP", "Csak olvasó MCP-szerver", """Model Context Protocol (stabil változat: 2025-11-25): gazda (Claude Code) ↔ szerverek eszközökkel, erőforrásokkal, promptokkal, JSON-RPC-vel. Három eszköz: rendezvenyek_keresese (egység, téma, campus), cimkek, rendezveny_reszletei – csak olvasó annotációval, a nyilvános API szolgáltatásfüggvényével. K-09: helyben stdio, távolról POST /mcp.""")
d.kod(s, ".mcp.json (a tároló gyökerében)", ["{", '  "mcpServers": {', '    "rendezvenynaptar": {', '      "command": "uv",', '      "args": ["run", "--directory", "api",', '               "python", "-m", "app.mcp_szerver"]', "    }", "  }", "}"], h=3.6, meret=12.5)
d.oldalkartya(s, "Két kérdés", ["Mit láthat az ágens? Csak a nyilvános adatot; írási eszköz nincs", "Hol fut? Helyben stdio; távolról POST /mcp, sebességkorláttal", "projekt hatókör: a klónozók az első indításkor jóváhagyják"], h=3.6, meret=13)

s = d.tartalom("05 · Futó eset", "Amit csak az integrációs teszt talált meg", """Az eszközök egységtesztjei zöldek voltak – a tesztkörnyezetben minden modell be volt töltve. Külön folyamatként, stdio-n indítva (ahogy a Claude Code indítja) az első kérdésnél hiba: önálló indításkor nem töltődött be minden modell. Javítás: egy import. Tanulság: egy teszt, amely valódi alfolyamatként indítja és MCP-kliensként kérdez.""",
               lead="A valódi indítási mód olyan hibát is felszínre hoz, amely csak ott jelentkezik.")
d.kod(s, "Mintaprompt a Claude Code-ban", ["A rendezvénynaptár MCP-szerverével nézd meg,", "milyen nyilvános rendezvények lesznek a", "következő 30 napban a Gazdaságtudományi Karon.",
      "Csoportosítsd hetek szerint, a lemondottakat", "külön jelöld. Ha hiányzik a leírás, ne találj", "ki helyette semmit."], y=1.95, h=3.1, meret=12.5)
d.oldalkartya(s, "Ugyanez érintette volna", ["a háttérfolyamatot (python -m app.munkas)", "→ ott is explicit modellbetöltés"], y=1.95, h=3.1)

d.szakasz("06", "Változáskérés: közös karbantartás", "Mi történik, ha a döntés nem egy beállítást, hanem a folyamatot írja át?",
          ["Külön SPEC-ben jelöli a felváltott követelményeket", "Adatmigrációval viszi át a meglévő adatokat", "A felületet képernyőképpel is ellenőrzi"], "Szakasznyitó.")

s = d.tartalom("06 · Döntés", "Jóváhagyás helyett közös karbantartás", """A K-10 válasza nem típuslista lett: a honlap öt témája és a campusok, tetszőleges kombinációban. Közben a jogosultsági modell is megfordult: bármely munkatárs felvehet, szerkeszthet, közzétehet, lemondhat, kérhet sajtót, feltölthet háttérdokumentumot – jóváhagyás nincs. K-03b: az emlékeztetőnél csak a munkanap számít. Ez változáskérés: megvalósított, tesztelt követelményeket vált fel (SPEC 003, ADR-0006, R2).""",
               lead="A sorrend ugyanaz, mint egy új funkciónál – új a felváltott követelmények jelölése és az adatok átvitele.")
d.kep(s, str(KEP / "valtozaskeres.png"), y=2.0, h=3.3)
d.kulcs(s, "A fordító hibalistája a szerződésváltás után: pontos munkalista, nem kellemetlenség.", y=5.6)

s = d.tartalom("06 · Futó eset", "Amit a képernyőkép talált meg", """Minden teszt zöld volt. A böngészős végigjátszásban egy másik egység munkatársa csak a helyszínt módosította – a napló mégis tíz mezőt sorolt fel. Ok: az űrlap a teljes rendezvényt küldi, a szolgáltatás minden elküldött mezőt naplózott. A tesztek egy-egy mezőt küldtek, ezért nem vették észre. Javítás előtt új teszt: teljes űrlap, a naplóban csak a valódi változás.""",
               lead="Ha bárki szerkeszthet, a felelősséget a napló adja – annak pontosnak kell lennie.")
d.kep(s, str(KEP / "rn-kozos-naplo.png"), y=2.05, h=1.6)
d.kartyak(s, [("Adatok", ["jóváhagyott → közzétett", "beküldött, visszaküldött → piszkozat", "visszafelé nem veszteségmentes"]),
              ("Dokumentumok", ["típus a tartalom elejéből", "20 MB, véletlen tárkulcs", "letöltés mellékletként, nosniff"]),
              ("Nyitva marad", ["K-11 az emlékeztető tárgya", "K-12 a 2027. évi munkarend", "K-14 lezárva: mindkét láthatóság marad"])], y=3.85, h=1.75, szin=[KEK, ZOLD, NARANCS], meret=12, cimmeret=13.5)

s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 SPEC az integrációra", "nyitott kérdés = beállítás"), ("2 Kérés vagy háttér", "bizonytalan lépés a háttérbe"), ("3 Kimenő sor", "tranzakció, zár, újrapróbálás"), ("4 Szabvány + könyvtár", "OIDC, RFC 5545, custom element, CORS"),
       ("5 Védett nyilvános API", "429 + Retry-After, határok leírva"), ("6 Szűk MCP", "csak olvas; helyben és távolról"), ("7 Valódi indítás is", "helyettesítés + integrációs teszt"), ("8 Változáskérés", "SPEC, ADR, migráció, képernyőkép")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "A rendszer határán a környezet hibázik – a mi dolgunk, hogy ez ne legyen a felhasználó baja.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Várakozás és meg nem történt eseményről szóló levél. 2. Párhuzamos munkások kettőzés nélkül. 3. Különben a módosításból új esemény lesz. 4. Idegen oldal a böngészőn át nem olvashat; szervert nem korlátoz. 5. Az ágens mindent elér, amit a szerver. 6. Önálló indításkor hiányzó modellbetöltés. 7. Adatmigráció a meglévő adatokra; a felelősséget a napló adja.""")
d.oldalkartya(s, "Gondold végig", ["Milyen két hibát okoz a kérés közbeni levélküldés?", "Mit biztosít a FOR UPDATE SKIP LOCKED?", "Miért állandó az iCal UID-ja?", "Mit véd ki és mit nem a CORS?", "Miért csak olvasó az MCP-szerver?", "Mit talált a stdio-s integrációs teszt?", "Mi kell a közös karbantartáshoz a sémán túl?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/10.html", y=5.8)

s = d.tartalom("Zárás", "A 10. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/10-middleware.html · Kiindulás: m10-start · Minta: m10-kesz, m10-kozos-karbantartas", lead="Hét feladat a specifikációtól az MCP-szerverig és egy változáskérésig.")
d.kartyak(s, [("1 SPEC 002", ["interjú, ADR-0005"]), ("2 Kimenő sor", ["munkás, Mailpit, leállítás"]), ("3 Emlékeztető", ["munkanapok, AC-026a"]), ("4 iCal + widget", ["előfizetés, beágyazás, CORS"]),
              ("5 Korlát", ["tokenvödör, 429"]), ("6 MCP", [".mcp.json, kérdés a Claude Code-ból"]), ("7 Változás", ["SPEC 003, migráció, képernyőkép"])], y=1.95, h=2.6, meret=11.5, cimmeret=12.5)
d.kulcs(s, "Leadandó: zöld make ellenorzes, szerződés új változata, SPEC 002 és ADR a pull requestben.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Richardson, C.: Pattern: Transactional outbox (microservices.io) · PostgreSQL: Explicit Locking", "OpenID Connect Core 1.0 · RFC 7636 (PKCE) · RFC 9700 (OAuth 2.0 Security BCP)",
     "RFC 5545 (2009): iCalendar · WHATWG HTML: Custom elements · WHATWG Fetch: CORS protocol", "RFC 6585 (2012): 429 Too Many Requests · RFC 9457: Problem Details",
     "Model Context Protocol Specification 2025-11-25 · Anthropic: Connect Claude Code to tools via MCP", "OWASP: File Upload Cheat Sheet · Mt. 102. § · 2026. évi LXXII. törvény · 10/2025. NGM rendelet", "Mintaprojekt: specs/002-integraciok, docs/adr/0005-kimeno-sor.md, api/app/munkas.py, mcp_szerver.py (m10-kesz); specs/003-kozos-karbantartas, docs/adr/0006 (m10-kozos-karbantartas)"], meret=12, ter=4)

d.ment(KI / "10-middleware.pptx")
print("kész:", len(d.prs.slides), "dia")
