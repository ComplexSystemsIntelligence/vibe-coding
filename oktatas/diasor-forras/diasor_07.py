#!/usr/bin/env python3
"""A 7. modul diasora: Tervezés és architektúra."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 7. modul")

d.cimdia("Tervezés és architektúra", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 7. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/07-architektura.html\nGyakorlat: {WEB}/gyakorlat/laborok/07-architektura.html")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Hat szakasz a kézikönyv fejezete szerint; a futó esetben a rendezvénynaptár architektúrája, szerződése és terve készül el.")
for i, (a, b) in enumerate([("01", "Mi az architektúra?"), ("02", "Rétegek és stílusok"), ("03", "Szerződés és állapotgép"), ("04", "Adatmodell"), ("05", "C4 és döntésnapló"), ("06", "Terv ágenssel")]):
    y = 1.5 + i * 0.66
    d.doboz(s, 0.87, y, 6.37, 0.52, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.52, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.52, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["korlátokból vezeti le az architektúrát", "OpenAPI-szerződést és állapotgépet készít", "a SPEC-ből adatmodellt vezet le", "C4-diagramot és ADR-t ír", "átnézi és jóváhagyja az ágens tervét"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Hét mikroszolgáltatás három embernek", """„Tervezd meg az architektúrát.” – a válasz: hét mikroszolgáltatás, üzenetközvetítő, eseményforrás, Kubernetes, mindegyik meggyőzően indokolva. Minden pontja védhető, és mégis rossz: egy 3–4 fős csapat soha nem tudná üzemeltetni.
A második kérdés a korlátokkal már más választ ad. Tanulság: az ágens a „jó gyakorlatot” követi, nem a mi helyzetünket.""",
               lead="„Mi a legegyszerűbb architektúra, amely minden követelményt teljesít, és amelyet három ember fenn tud tartani?”")
d.kartyak(s, [("Korlátok nélkül", ["7 szolgáltatás, üzenetsor, eseményforrás, Kubernetes", "", "**Meggyőző, de üzemeltethetetlen.**"]),
              ("Korlátokkal", ["1 API, 1 adatbázis, háttérfeladatok ugyanabból a kódból", "", "**Egyszerű, tesztelhető, fenntartható.**"])], y=1.95, h=3.2, szin=[PIROS, ZOLD], meret=15)
d.kulcs(s, "A meggyőző indoklás nem a jó döntés jele – a korlátok kimondása az.", y=5.4)

d.szakasz("01", "Mi az architektúra?", "Mely döntések architekturálisak, és hogyan oszlik meg a munka az ember és az ágens között?",
          ["Felismeri az architekturális döntést", "Megnevezi, miben segít és miben nem az ágens", "Korlátokat fogalmaz meg a tervezési kéréshez"], "Szakasznyitó.")

s = d.tartalom("01 · Architektúra", "Architekturális az, amit drága megváltoztatni", """ISO/IEC/IEEE 42010: az architektúra a rendszer alapvető fogalmai és tulajdonságai a környezetében, elemeiben, kapcsolataiban, tervezési és fejlődési elveiben. Gyakorlati mérce: amit később drága megváltoztatni.
Az ágens jó segítő (felderítés, alternatívák, ADR-tervezet), de nem ismeri a csapat korlátait, és nem viseli a következményeket.""")
d.kartyak(s, [("Architekturális döntések", ["rendszer felbontása", "adatbázis", "hitelesítés", "kliensszerződés (API)", "telepítési modell"]),
              ("Az ágens erőssége", ["gyors felderítés", "alternatívák, előnyök, hátrányok", "ADR- és PLAN-tervezet", "követelmény–végpont leképezés"]),
              ("Az ember felelőssége", ["korlátok kimondása", "választás és jóváhagyás (J2)", "a következmények vállalása", "a döntés rögzítése (ADR)"])], y=1.5, h=3.7, szin=[KEK, TURKIZ, NARANCS])
d.kulcs(s, "Az ágens javasol, az ember dönt – és a döntés indoklása a tárolóba kerül.", y=5.45)

d.szakasz("02", "Rétegek és stílusok", "Milyen rétegekből áll egy webes alkalmazás, és melyik architektúrastílus illik hozzánk?",
          ["Leírja a rétegeket és a köztük lévő szerződéseket", "Összeveti a fő architektúrastílusokat", "Indokolja a moduláris monolit választását"], "Szakasznyitó.")

s = d.tartalom("02 · Stílusok", "A webes alkalmazás négy rétege", """Kliens → API-réteg → szolgáltatásréteg (üzleti logika) → adatelérés. A rétegek között szerződések.
Ágenses munkában a rétegek határa különösen fontos: ha az üzleti szabály az útvonalba vagy a lekérdezésbe csúszik, nehezen tesztelhető, és az ágens megkettőzi. Mintaprojekt-szabály a CLAUDE.md-ben: útvonalban nincs üzleti logika.""")
d.folyam(s, [("Kliens", "böngészős SPA, mobil, beágyazott widget"), ("API-réteg", "hitelesítés, bemenet ellenőrzése, válaszformátum"),
             ("Szolgáltatásréteg", "üzleti szabályok: ki mit tehet, mely átmenet megengedett"), ("Adatelérés", "adatbázis, külső szolgáltatások")],
         szinek=[KEK, KEK, NARANCS, KEK], h_test=2.0)
d.kulcs(s, "Az üzleti szabály helye a szolgáltatásréteg – itt tesztelhető, és itt nem kettőződik meg.", y=5.1)

s = d.tartalom("02 · Stílusok", "Négy architektúrastílus", """Fowler (MonolithFirst, 2015): a sikeres mikroszolgáltatás-rendszerek többsége monolitként indult; a jó szolgáltatáshatárokat akkor lehet meghúzni, amikor a terület már ismert.""")
d.tablazat(s, ["Stílus", "Lényege", "Előnye", "Ára"], [
    ["Monolit", "egy telepítési egység", "egyszerű fejlesztés, teszt, telepítés", "nagy méretnél összefonódó kód"],
    ["Moduláris monolit", "egy egység, szigorú modulhatárok", "egyszerűség + tiszta felelősségek", "a határokat őrizni kell"],
    ["Mikroszolgáltatások", "önálló szolgáltatások saját adattal", "független skálázás és kiadás", "elosztott tranzakció, üzemeltetési teher"],
    ["Szerver nélküli", "eseményre induló függvények", "nincs szerverüzemeltetés", "kötöttség, nehezebb helyi teszt"]],
    y=1.5, oszlop=[2.3, 3.0, 3.1, 3.05], meret=12.5, sormag=0.78)
d.kulcs(s, "Kis csapat, ismeretlen terület: moduláris monolit – a szétbontás akkor jöhet, amikor a probléma jelentkezik.", y=5.6)

s = d.tartalom("02 · Futó eset", "Rendezvénynaptár: a konténerek", """C4-konténerdiagram: három kliens (web, mobil, honlapi widget) egy API-t használ; háttérfeladatok ugyanabból a kódbázisból; PostgreSQL; egyetemi SSO; e-mail-szolgáltatás. ADR-0001 rögzíti, a mikroszolgáltatásokat és a BaaS-t indoklással elvetette.""", lead="Három kliens, egy API, egy adatbázis – ADR-0001: moduláris monolit.")
d.kep(s, str(KEP / "c4-kontener.png"), y=1.9, h=3.65)
d.kulcs(s, "Öt belső modul: rendezvenyek · igenyek · jovahagyas · kozzetetel · jogosultsag.", y=5.65)

d.szakasz("03", "Szerződés és állapotgép", "Hogyan képezzük le a követelményeket végpontokra és állapotokra?",
          ["Alkalmazza a HTTP szemantikáját és az RFC 9457 hibaformátumot", "OpenAPI-szerződést készít követelmény–végpont táblázattal", "Állapotgéppel írja le a munkafolyamatot"], "Szakasznyitó.")

s = d.tartalom("03 · Szerződés", "REST és HTTP röviden", """REST: Fielding (2000) architektúrastílusa – erőforrások, egységes interfész, állapotmentesség. HTTP szemantika: RFC 9110. Egységes hibaformátum: RFC 9457 Problem Details (application/problem+json).""")
d.tablazat(s, ["Elem", "Jelentés a rendezvénynaptárban"], [
    ["GET", "olvasás: lista, részletek, napló"], ["POST", "létrehozás vagy művelet (beküldés, jóváhagyás, lemondás)"], ["PATCH", "részleges módosítás"],
    ["201 / 401 / 403", "létrehozva / nincs bejelentkezve / nincs jogosultság"], ["409", "ütközés az állapottal (pl. beküldött rendezvény módosítása)"], ["422", "érvénytelen adat, mezőnkénti hibákkal (RFC 9457)"]],
    y=1.45, oszlop=[2.6, 8.85], meret=13, sormag=0.62)
d.kulcs(s, "Szabványos jelentés = kevesebb félreértés a kliens, az ágens és a tesztek között.", y=5.9)

s = d.tartalom("03 · Szerződés", "Szerződés előbb: OpenAPI", """OpenAPI: a HTTP API-k gépileg olvasható leírása; legfrissebb változat a 3.2.0 (2025. szeptember). Kód előbb: a keretrendszer generálja; szerződés előbb: kézzel szerkesztett, jóváhagyott leírás, a megvalósítás igazodik hozzá (ADR-0004).
Mintaprojekt: docs/api/openapi.yaml – 16 útvonal, RFC 9457 hibák, REQ-hivatkozás minden műveletnél; szerződésteszt a CI-ben.""")
d.kartyak(s, [("Kód előbb", ["A FastAPI a kódból generálja a leírást.", "", "Kevesebb kézi munka – de a szerződés a kód mellékterméke."]),
              ("Szerződés előbb", ["Kézzel szerkesztett, jóváhagyott leírás.", "", "**Kliensek mock szerverrel; az ágens nem alakíthatja át csendben.**"])], y=1.5, h=3.3, szin=[TURKIZ, NARANCS], meret=14.5)
d.kulcs(s, "Az eltérés a szerződéstől bukó tesztként jelenik meg – nem a felhasználónál.", y=5.1)

s = d.tartalom("03 · Szerződés", "Követelményekből végpontok", """Ez a táblázat a terv átnézésének egyik legjobb eszköze: ha egy követelménynek nincs végpontja, vagy egy végpontnak nincs követelménye, valami hiányzik vagy fölösleges. REQ-026 (emlékeztető) háttérfeladat, REQ-028 nyitott kérdésre vár – ezek indokoltan nem végpontok.""")
d.tablazat(s, ["Végpont", "Követelmények"], [
    ["POST /api/rendezvenyek", "REQ-001…005"], ["PATCH /api/rendezvenyek/{id}", "REQ-022"], ["POST …/bekuldes, …/visszavonas", "REQ-020…022"],
    ["POST …/jovahagyas, …/visszakuldes", "REQ-023…025"], ["POST …/lemondas", "REQ-027"], ["POST …/igenyek, …/mediaigenyek", "REQ-010, REQ-011"],
    ["GET /api/mediaigenyek, POST …/{művelet}", "REQ-030, REQ-031"], ["GET /api/public/events", "REQ-040…043, NFR-03"], ["POST /api/egysegek/{id}/szerepkorok", "REQ-051"]],
    y=1.42, oszlop=[6.2, 5.25], meret=12, sormag=0.44)
d.kulcs(s, "Minden követelménynek végpont vagy indok – minden végpontnak követelmény.", y=6.0)

s = d.tartalom("03 · Állapotgép", "A rendezvény állapotgépe", """Az állapotgép a REQ-020…027 követelményeket egyetlen ábrába sűríti. Két tervezési döntést kényszerít ki: az átmenetek egy táblázatban élnek, a kód ebből dönt; a tiltott átmenet 409 Conflict, nem csendes hiba. Tesztelés: minden állapot × minden művelet.""", lead="Minden átmenet: tranzakció + naplóbejegyzés; tiltott átmenet: 409.")
d.kep(s, str(KEP / "allapotgep.png"), y=1.9, h=3.6)
d.kulcs(s, "5 állapot × 5 művelet = 25 teszteset – és a folyamat teljesen lefedett.", y=5.6)

d.szakasz("04", "Adatmodell", "Hogyan vezetjük le a specifikációból az adatbázis szerkezetét?",
          ["A SPEC főneveiből és kapcsolataiból ER-modellt készít", "Szerkezetileg biztosítja az adatvédelmi követelményt", "Időzónát és naplót tudatosan tervez"], "Szakasznyitó.")

s = d.tartalom("04 · Adatmodell", "A specifikációból táblák", """Kiindulás: a SPEC főnevei (egység, felhasználó, szerepkör, rendezvény, felelős, igények, napló), kapcsolatok a követelményekből: REQ-001 → legalább egy felelős; REQ-051 → szerepkör = felhasználó × egység; NFR-05 → állapotnapló.
timestamptz (REQ-004); a felelősök külön táblában, amelyet a nyilvános API nem olvas (NFR-03, szerkezeti adatvédelem).""")
d.kep(s, str(KEP / "er-modell.png"), y=1.45, h=3.95)
d.kulcs(s, "Az adatvédelem a szerkezetben a legerősebb: amit a nyilvános API nem olvas, azt nem is adhatja ki.", y=5.6)

d.szakasz("05", "C4 és döntésnapló", "Hogyan ábrázoljuk a rendszert, és hogyan őrizzük meg a döntések indoklását?",
          ["C4-diagramot ír szövegként", "ADR-t ír alternatívákkal és MI-jelöléssel", "Felváltja a régi döntést, ha a feltételek változnak"], "Szakasznyitó.")

s = d.tartalom("05 · Ábrázolás", "A C4-modell négy szintje", """Simon Brown C4-modellje: rendszerkontextus, konténerek, komponensek, kód; kiegészítő diagramok (rendszertáj, dinamikus, telepítési); jelölés- és eszközfüggetlen.
Ágenses munkában szövegként (Mermaid, PlantUML), verziókezelve – a GitHub és a VS Code megjeleníti, az ágens olvassa és frissíti. Mintaprojekt: docs/architektura.md.""")
d.kartyak(s, [("1 Kontextus", ["szereplők és külső rendszerek", "", "kinek szól, mihez kapcsolódik?"]), ("2 Konténer", ["futtatható egységek", "", "API, adatbázis, kliensek"]),
              ("3 Komponens", ["egy konténer belseje", "", "a modulok és felelősségük"]), ("4 Kód", ["osztályok, függvények", "", "ritkán – a kód megmutatja"])], y=1.5, h=3.3)
d.kulcs(s, "Diagram szövegként, a kód mellett – különben elavul, és az ágens sem látja.", y=5.1)

s = d.tartalom("05 · Döntések", "Architekturális döntésnapló (ADR)", """Nygard (2011): rövid, számozott szöveges fájl a kód mellett – kontextus, döntés, állapot, következmények. A könyv sablonja: + megfontolt alternatívák + MI-közreműködés.
A mintaprojekt négy ADR-je: 0001 moduláris monolit · 0002 PostgreSQL · 0003 OIDC + saját szerepkörök · 0004 szerződés előbb.""")
d.kod(s, "docs/adr/0003-hitelesites-oidc.md (részlet)", ["# ADR-0003: Hitelesítés OpenID Connecttel,", "#           szerepkörök a saját adatbázisban", "Állapot: elfogadott", "",
      "## Döntés", "- azonosítás: OIDC (egyetemi SSO)", "- szerepkörök: egységenként, saját táblában", "- AUTH_MODE=fejlesztoi csak fejlesztéshez;", "  élesben nem indítható", "",
      "## Megfontolt alternatívák", "- saját jelszókezelés · SSO-csoportok", "", "## MI-közreműködés", "Tervezet: Claude Code; a fejlesztői mód", "tiltását az átnézés vetette fel."], h=4.5, meret=11.5)
d.oldalkartya(s, "Mikor ér a legtöbbet?", ["hónapokkal később, amikor valaki változtatna", "nem kell kitalálni, miért ilyen", "új feltételek: új ADR, a régi „felváltva”", "az ágens is elolvassa"], h=4.5)

d.szakasz("06", "Terv ágenssel", "Hogyan készíttessünk tervet úgy, hogy a döntés a miénk maradjon?",
          ["Plan módban, korlátokkal kér alternatívákat", "A /plan-from-spec skill-lel PLAN-t és TASKS-ot készíttet", "Öt szempont szerint átnézi a tervet"], "Szakasznyitó.")

s = d.tartalom("06 · Terv", "Mintaprompt: alternatívák a korlátokkal", """Új munkamenet, plan mód, jóváhagyott SPEC. A legfontosabb mondat: ne válasszon helyettünk, hanem mondja meg, milyen információ döntené el a kérdést. A fejlesztői készlet /plan-from-spec skillje ezt a menetet csomagolja.""")
d.kod(s, "Mintaprompt", ["[plan mód] Olvasd el a @specs/001-rendezvenyek/", "SPEC.md fájlt. Vázolj két-három architektúrát.", "", "Korlátok: 3–4 fős csapat, részben oktatási céllal;",
      "egyetemi léptékű terhelés (NFR-01); felhős PaaS,", "felügyelt PostgreSQL; Python és TypeScript.", "", "Mindegyiknél: telepítési egységek, adattárolás,", "hitelesítés, mely REQ-eket könnyít vagy nehezít,",
      "üzemeltetési teher, visszafordíthatóság.", "", "Ne válassz helyettem; mondd meg, milyen", "információ döntené el. Ne módosíts semmit."], h=4.5, meret=11.5)
d.oldalkartya(s, "Miért így?", ["korlátok → nincs túltervezés", "alternatívák → valódi választás", "REQ-hatás → a SPEC a mérce", "visszafordíthatóság → kockázat", "döntés nálunk"], h=4.5)

s = d.tartalom("06 · Terv", "A terv átnézése öt szempont szerint", """A szempontok a specifikáció átnézésének logikáját követik. A mintaprojekt PLAN.md-je: moduláris monolit, táblázatos állapotgép, cserélhető értesítési interfész; TASKS.md: 18 lépés REQ-hivatkozással és tesztfájllal; technikai alapértékek külön jelölve; REQ-028 a K-05 döntéséig kimarad.""")
d.kartyak(s, [("Lefedettség", ["minden REQ-hez lépés és teszt; minden lépés REQ-re hivatkozik"]), ("Lépésméret", ["≤ ~1 óra, önállóan tesztelhető, működő állapot"]),
              ("Kockázat", ["jogosultság, migráció, időzóna – ellenintézkedéssel"]), ("Visszaállítás", ["tudjuk, hogyan lépünk vissza"]), ("Hatókör", ["nincs nem-célt megvalósító lépés"])],
          y=1.5, h=2.9, meret=13, cimmeret=14)
d.kulcs(s, "Jóváhagyás (J2) után a megvalósítás új munkamenetben, a TASKS.md első lépésével indul.", y=4.7)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Korlátok", "csapat, terhelés, üzemeltetés, költség"), ("2 Alternatívák", "plan mód, 2–3 változat, REQ-hatás"), ("3 Stílus", "moduláris monolit kiindulásnak"), ("4 Szerződés", "OpenAPI, állapotgép, RFC 9457"),
       ("5 Adatmodell", "SPEC-főnevekből; időzóna, adatvédelem, napló"), ("6 Ábra és ADR", "C4 szövegként; ADR MI-jelöléssel"), ("7 Terv", "5 szempontú átnézés, J2")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens javasol és dokumentál – az ember választ, és a választás indoklása a tárolóba kerül.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A modell bármely lehetőség mellett meggyőzően érvel, és nem ismeri a korlátokat. 2. Egy telepítési egység szigorú modulhatárokkal; kis csapat, ismeretlen terület. 3. Kliensek mock szerverrel; az eltérés bukó szerződésteszt. 4. 409 Conflict. 5. Kontextus, döntés, állapot, következmények; + alternatívák, MI-közreműködés.""")
d.oldalkartya(s, "Gondold végig", ["Miért nem jele a jó döntésnek, hogy az ágens meggyőzően indokolja?", "Mi a moduláris monolit, és miért jó kiindulópont?", "Mit ad a „szerződés előbb” ágenses munkában?",
              "Milyen állapotkódot kap, aki egy beküldött rendezvény időpontját módosítaná?", "Mit rögzít egy ADR, és mit tesz hozzá a könyv sablonja?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/07.html", y=5.8)

s = d.tartalom("Zárás", "A 7. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/07-architektura.html · Kiindulás: m07-start · Minta: m07-kesz", lead="Öt feladat az alternatíváktól a jóváhagyott tervig.")
d.kartyak(s, [("1 Alternatívák", ["korlátokkal és nélkülük – összevetés"]), ("2 Diagramok", ["C4, állapotgép, ER Mermaiddal"]), ("3 Szerződés", ["openapi.yaml, validátor, REQ–végpont tábla"]),
              ("4 ADR", ["kettő, alternatívákkal, MI-jelöléssel"]), ("5 Terv", ["/plan-from-spec, öt szempont, J2, PR"])], y=1.95, h=2.6, meret=13, cimmeret=14)
d.kulcs(s, "Leadandó: docs/architektura.md, openapi.yaml, két ADR, jóváhagyott PLAN.md és TASKS.md pull requestben.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Brown, S.: The C4 model for visualising software architecture. c4model.com", "Nygard, M. (2011): Documenting Architecture Decisions. Cognitect blog, nov. 15.",
     "Fowler, M. (2015): MonolithFirst. martinfowler.com", "Fielding, R. T. (2000): Architectural Styles and the Design of Network-based Software Architectures. PhD, UC Irvine",
     "RFC 9110 (2022): HTTP Semantics · RFC 9457 (2023): Problem Details for HTTP APIs", "OpenAPI Initiative (2025): OpenAPI Specification v3.2.0",
     "ISO/IEC/IEEE 42010:2022 – Architecture description", "Mintaprojekt: docs/architektura.md, docs/adr/, docs/api/openapi.yaml, specs/001-rendezvenyek/PLAN.md (m07-kesz)"], meret=13, ter=5)

d.ment(KI / "07-architektura.pptx")
print("kész:", len(d.prs.slides), "dia")
