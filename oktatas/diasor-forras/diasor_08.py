#!/usr/bin/env python3
"""A 8. modul diasora: Tervezés és architektúra.
Szerkezet: címdia → nyitó eset → napirend → egységenként cél, tartalom, ellenőrző kérdés,
„Most gyakorolj” → módszer → ismétlés → összegző feladat → források.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/08-architektura.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 8. modul")


def ellenorzo(rovat, kerdes, opciok, helyes, magyarazat, tevkep):
    s = d.tartalom(rovat, "Ellenőrizd magad", f"""Tedd fel a kérdést, adj fél percet, majd kérj kézfeltartást betűnként.
Helyes válasz: {helyes}. {magyarazat}
Tipikus tévképzet: {tevkep}""", lead=kerdes)
    d.kartyak(s, [(b, [t]) for b, t in opciok], y=2.05, h=2.9, szin=[TURKIZ] * len(opciok), meret=14, cimmeret=20)
    d.kulcs(s, "Válaszolj, mielőtt továbblapozunk – a felidézés többet ér az újraolvasásnál.", y=5.35)


def gyakorolj(n, cim, lead, lepesek, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=lead)
    d.kartyak(s, lepesek, y=2.05, h=2.85, meret=13.5, cimmeret=14.5)
    d.kulcs(s, f"Gyakorlati útmutató, 8. gyakorlat, {n}. feladat", y=5.3)


# Címdia ----------------------------------------------------------------------
d.cimdia("Tervezés és architektúra", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 8. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""Nyitó dia. A modul kérdése: hogyan készíttessünk tervet az ágenssel úgy, hogy a döntés a miénk maradjon? A végére a mintaprojekt architektúrája, szerződése és jóváhagyott terve is elkészül.
Kézikönyv: {WEB}/kezikonyv/fejezetek/08-architektura.html
Gyakorlat: {LAB}""")

# Nyitó eset ------------------------------------------------------------------
s = d.tartalom("Nyitó eset", "Hét szolgáltatás három embernek", """Mesélj: egy háromfős csapat jóváhagyta egy egyetemi alkalmazás követelményeit, és ennyit kér: „Tervezd meg az architektúrát.” A válasz: hét szolgáltatás, üzenetközvetítő, eseményalapú tárolás, konténerfürt – mind meggyőzően indokolva. Védhető, és mégis rossz: ezt a csapat nem tudná üzemeltetni.
A második kérdés a korlátokkal már más választ ad. Kérdezd meg: mi változott? Nem a modell tudása, hanem az, hogy kimondtuk a korlátokat.
Átvezetés: az első egység arról szól, mely döntések architekturálisak, és miért maradnak az ember kezében.""",
               lead="„Mi a legegyszerűbb felépítés, amely minden követelményt teljesít, és amelyet három ember fenn tud tartani?”")
d.kartyak(s, [("Korlátok nélkül", ["7 szolgáltatás, üzenetsor, eseményalapú tárolás, konténerfürt", "", "**Meggyőző, de üzemeltethetetlen.**"]),
              ("Korlátokkal", ["1 API, 1 adatbázis, háttérfeladatok ugyanabból a kódból", "", "**Egyszerű, tesztelhető, fenntartható.**"])], y=1.95, h=3.2, szin=[PIROS, ZOLD], meret=15)
d.kulcs(s, "A meggyőző indoklás nem a jó döntés jele – a korlátok kimondása az.", y=5.4)

# Napirend --------------------------------------------------------------------
s = d.tartalom("Napirend", "Hat egység a korlátoktól a jóváhagyott tervig", """Minden egység: cél, rövid magyarázat, ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata.""")
for i, (a, b) in enumerate([("1", "Mi az architektúra?"), ("2", "Rétegek és stílusok"), ("3", "Szerződés és állapotgép"), ("4", "Adatmodell"), ("5", "C4 és döntésnapló"), ("6", "Terv ágenssel")]):
    y = 1.5 + i * 0.66
    d.doboz(s, 0.87, y, 6.37, 0.52, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.52, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.52, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "A végére képes leszel…", ["korlátokból vezetni le az architektúrát", "a csapathoz illő stílust választani", "OpenAPI-szerződést és állapotgépet készíteni", "a SPEC-ből adatmodellt levezetni", "C4-diagramot és ADR-t írni", "tervet készíttetni és átnézni"], x=7.8, y=1.5, w=4.6, h=4.6, meret=13.5)

# Egység 1 --------------------------------------------------------------------
d.szakasz("1", "Mi az architektúra?", "Mely döntések architekturálisak, és miért maradnak emberi döntések?",
          ["Felismeri az architekturális döntést", "A korlátok kimondásával indokolja, miért emberi döntés"],
          """Céldia. ISO/IEC/IEEE 42010 szerint az architektúra a rendszer alapvető fogalmai és tulajdonságai; gyakorlati mérce: amit később drága megváltoztatni (felbontás, adatbázis, hitelesítés, kliensszerződés, telepítési modell).
Az ágens jó segítő (felderítés, alternatívák, indoklástervezet), de nem ismeri a korlátokat, és nem viseli a következményeket. A terv jóváhagyója a vezető fejlesztő (J2, 5. fejezet).
Kérdezd: melyik döntés lenne a legdrágább később megváltoztatni egy egyetemi alkalmazásban?""")

ellenorzo("1 · Architektúra", "Miért nem jele a jó döntésnek, hogy az ágens meggyőzően indokolja?",
          [("A", "bármely lehetőség mellett meggyőzően érvel, a korlátokat nem ismeri"), ("B", "csak a hibás megoldásokat indokolja meggyőzően"), ("C", "a meggyőző indoklás túltervezést jelez"), ("D", "az indoklást a specifikáció már tartalmazza")],
          "A", "A döntés az emberé; a korlátokat nekünk kell kimondanunk.",
          "sokan a meggyőző, részletes indoklást minőségi jelnek veszik – ez a nyitó eset csapdája.")

gyakorolj(1, "alternatívák a korlátokkal", "Kérj architektúrát korlátok nélkül és korlátokkal, két külön munkamenetben, plan módban.",
          [("Korlát nélkül", ["„Tervezd meg az architektúrát.”"]), ("Korlátokkal", ["csapat, terhelés, üzemeltetés, ismert nyelvek"]),
           ("Hasonlítsd", ["telepítési egységek, infrastruktúra"]), ("Kérdezd", ["milyen információ döntené el?"])],
          "Elvárt eredmény: a korlát nélküli válasz több telepítési egységet és infrastruktúrát javasol. Ha a két válasz hasonló, kérd meg a hallgatót, hogy nézze meg, valóban új munkamenetben kérdezett-e.")

# Egység 2 --------------------------------------------------------------------
d.szakasz("2", "Rétegek és stílusok", "Milyen rétegekből áll egy webes alkalmazás, és melyik stílus illik hozzánk?",
          ["Leírja a rétegeket és a köztük lévő szerződéseket", "Összeveti a stílusokat, és a csapathoz illőt választja"],
          "Céldia. Kliens → API-réteg → szolgáltatásréteg (üzleti logika) → adatelérés. Ha az üzleti szabály az útvonalba vagy a lekérdezésbe csúszik, nehezen tesztelhető, és az ágens megkettőzi – ezért érdemes a CLAUDE.md-be is felvenni.")

s = d.tartalom("2 · Stílusok", "Négy architektúrastílus", """Fowler (MonolithFirst, 2015): a sikeres mikroszolgáltatás-rendszerek többsége monolitként indult; a jó határokat akkor lehet meghúzni, amikor a terület már ismert.
Mintaprojekt (eset): egy FastAPI-alkalmazás öt belső modullal, háttérfeladatokkal és PostgreSQL-lel; a döntést az ADR-0001 indokolja, és elveti a mikroszolgáltatásokat és a BaaS-t.""")
d.tablazat(s, ["Stílus", "Lényege", "Előnye", "Ára"], [
    ["Monolit", "egy telepítési egység", "egyszerű fejlesztés, teszt, telepítés", "nagy méretnél összefonódó kód"],
    ["Moduláris monolit", "egy egység, szigorú modulhatárok", "egyszerűség + tiszta felelősségek", "a határokat őrizni kell"],
    ["Mikroszolgáltatások", "önálló szolgáltatások saját adattal", "független skálázás és kiadás", "elosztott tranzakció, üzemeltetési teher"],
    ["Szerver nélküli", "eseményre induló függvények", "nincs szerverüzemeltetés", "kötöttség, nehezebb helyi teszt"]],
    y=1.5, oszlop=[2.3, 3.0, 3.1, 3.05], meret=12.5, sormag=0.78)
d.kulcs(s, "Kis csapat, új terület: moduláris monolit – a szétbontás akkor jöhet, amikor a probléma jelentkezik.", y=5.6)

ellenorzo("2 · Stílusok", "Hol a helye az üzleti szabálynak egy rétegzett webes alkalmazásban?",
          [("A", "a szolgáltatásrétegben"), ("B", "az útvonalkezelőben"), ("C", "a böngészőben futó kliensben"), ("D", "az adatbázis-lekérdezés szövegében")],
          "A", "Így a szabály egy helyen tesztelhető, és az ágens a következő módosításnál sem kettőzi meg.",
          "a C: a felületen elrejtett gomb nem jogosultság – a háttérrendszernek mindig ellenőriznie kell.")

gyakorolj(2, "rétegek, modulok, stílus", "Dönts a stílusról három mondatban, és rendeltesd a követelményeket modulokhoz.",
          [("Indokolj", ["három mondat, a korlátokra hivatkozva"]), ("Modulok", ["felelősség, REQ-azonosítók, hívott modulok"]),
           ("Ellenőrizd", ["minden REQ pontosan egy modulban"]), ("Szabály", ["rétegszabály a CLAUDE.md-be"])],
          "Elvárt eredmény: táblázat, amelyben minden REQ szerepel, és egy indoklás, amely a korlátokból vezeti le a stílust. Ez lesz az első ADR kontextusa.")

# Egység 3 --------------------------------------------------------------------
d.szakasz("3", "Szerződés és állapotgép", "Hogyan képezzük le a követelményeket végpontokra és állapotokra?",
          ["OpenAPI-szerződést készít követelmény–végpont táblázattal", "Állapotgéppel írja le a munkafolyamatot"],
          "Céldia. REST (Fielding, 2000), HTTP szemantika (RFC 9110), hibák RFC 9457 szerint. Állapotkódok: 201, 401, 403, 404, 409, 422. Kérdezd: mi a különbség a 401 és a 403 között?")

s = d.tartalom("3 · Szerződés", "Szerződés előbb, állapotgép a munkafolyamathoz", """Az API-szerződés a kliensek és a szerver megállapodása; szabványos formája az OpenAPI (3.2: 2025. szept.; legfrissebb javító kiadás 3.2.1, 2026. szept.; a mintaprojekt 3.1.0-t követ).
Szerződés előbb: a kliensek hamis szerverrel is fejleszthetők, és az ágens nem alakíthatja át észrevétlenül a végpontokat – az eltérés bukó szerződésteszt.
A követelmény–végpont táblázat a terv átnézésének eszköze: minden REQ-hez végpont vagy indok (például az emlékeztető háttérfeladat).
Az állapotgép: átmenetek egy táblázatban, a tiltott átmenet 409 Conflict; teszt minden állapot × művelet kombinációra.""", lead="Minden átmenet: tranzakció + naplóbejegyzés; a tiltott átmenet: 409.")
d.kep(s, str(KEP / "allapotgep.png"), y=1.9, h=3.5)
d.kulcs(s, "Minden követelménynek végpont vagy indok – minden végpontnak követelmény.", y=5.6)

ellenorzo("3 · Szerződés", "Milyen állapotkódot kap, aki olyan műveletet kér, amelyet az objektum aktuális állapota nem enged?",
          [("A", "409 Conflict"), ("B", "200 OK"), ("C", "404 Not Found"), ("D", "500 Internal Server Error")],
          "A", "A kérés formailag helyes, de ütközik az erőforrás állapotával.",
          "a 403-at is sokan mondják: az a jogosultság hiánya, nem az állapoté.")

gyakorolj(3, "OpenAPI-szerződés és állapotgép", "Készíttesd el a szerződést REQ-hivatkozásokkal, validáld, és írasd le az állapotgépet.",
          [("Szerződés", ["docs/api/openapi.yaml, RFC 9457 hibák"]), ("Validálás", ["openapi-spec-validator → „rendben”"]),
           ("Táblázat", ["REQ → végpont; hiány indoklással"]), ("Állapotgép", ["Mermaid, minden átmeneten REQ"])],
          "Elvárt eredmény: a validátor kimenete „rendben”, és a táblázatban minden követelmény mellett végpont vagy indoklás áll. Tipikus kérdés: a REQ-026 és a REQ-028 miért nem végpont? (Háttérfeladat, illetve nyitott kérdés.)")

# Egység 4 --------------------------------------------------------------------
d.szakasz("4", "Adatmodell", "Hogyan vezetjük le a specifikációból az adatbázis szerkezetét?",
          ["A specifikáció főneveiből és követelményeiből relációs modellt vezet le"],
          "Céldia. Főnevek → táblák; követelmények → kapcsolatok és számosság; minőségi követelmények → szerkezet (napló, adatvédelem, időzóna).")

s = d.tartalom("4 · Adatmodell", "A specifikációból táblák", """Eset: a SPEC főnevei (egység, felhasználó, szerepkör, rendezvény, felelős, igények, napló). REQ-001 → legalább egy felelős; REQ-051 → szerepkör = felhasználó × egység (kapcsolótábla); NFR-05 → állapotnapló.
timestamptz (REQ-004): az időszámítás-váltás napján is helyes. A felelősök külön táblában, amelyet a nyilvános API nem olvas – az adatvédelem a szerkezetben a legerősebb.""")
d.kep(s, str(KEP / "er-modell.png"), y=1.45, h=3.95)
d.kulcs(s, "Amit a nyilvános végpont nem olvas, azt egy későbbi módosítás sem adhatja ki véletlenül.", y=5.6)

ellenorzo("4 · Adatmodell", "Hogyan akadályozzuk meg, hogy a személyes adat megjelenjen a nyilvános API-ban?",
          [("A", "külön táblában, amelyet a nyilvános végpont nem olvas"), ("B", "az API titkosítva adja ki az e-mail-címeket"), ("C", "a böngésző megjelenítéskor elrejti"), ("D", "a felhasználási feltételekben tiltjuk")],
          "A", "A szerkezeti megoldás többet ér a megjelenítéskor végzett szűrésnél.",
          "a C: ami a válaszban benne van, azt bárki kiolvashatja, akkor is, ha a felület nem mutatja.")

gyakorolj(4, "adatmodell", "Vezettesd le az adatmodellt úgy, hogy minden kapcsolat mellett ott legyen a követelmény.",
          [("Kérd", ["plan módban, Mermaid erDiagram"]), ("Adatvédelem", ["hol teljesül az NFR-03?"]), ("Időzóna", ["milyen típus, miért?"]), ("Napló", ["hol rögzül minden állapotváltás?"])],
          "Elvárt eredmény: megjelenő ER-diagram, és a három kérdésre konkrét táblával vagy típussal felelnek.")

# Egység 5 --------------------------------------------------------------------
d.szakasz("5", "C4 és döntésnapló", "Hogyan ábrázoljuk a rendszert, és hogyan őrizzük meg a döntések indoklását?",
          ["C4-diagramot ír szövegként", "ADR-t ír alternatívákkal és MI-jelöléssel"],
          "Céldia. Kérdés: ki tudja megmondani egy fél éve hozott döntésről, miért született? Ha senki, akkor hiányzik a döntésnapló.")

s = d.tartalom("5 · Döntések", "C4-diagram szövegként, ADR a kód mellett", """C4 (Simon Brown): kontextus, konténer, komponens, kód; kiegészítő nézetek; jelölés- és eszközfüggetlen. Ágenses munkában szövegként (Mermaid), verziókezelve – az ágens olvassa és frissíti, a változás átnézhető.
ADR (Nygard, 2011): kontextus, döntés, állapot, következmények; a könyv sablonja: + megfontolt alternatívák + MI-közreműködés. Új feltételek: új ADR, a régi „felváltva”.""")
d.kep(s, str(KEP / "c4-kontener.png"), x=0.95, y=1.5, w=6.4, h=3.8)
d.kod(s, "ADR-0003 (részlet)", ["## Döntés", "- azonosítás: OIDC (egyetemi SSO)", "- szerepkörök: saját táblában", "- AUTH_MODE=fejlesztoi élesben tilos", "",
      "## Megfontolt alternatívák", "- saját jelszókezelés", "- címtárcsoportok", "", "## MI-közreműködés", "Tervezet: Claude Code; a tiltás", "igényét az átnézés vetette fel."],
      x=7.55, y=1.5, w=4.85, h=3.8, meret=11)
d.kulcs(s, "Diagram és döntés szövegként, a kód mellett – különben elavul, és az ágens sem látja.", y=5.5)

ellenorzo("5 · Döntések", "Mi történik egy ADR-rel, ha a feltételek megváltoznak?",
          [("A", "új ADR készül, a régi „felváltva” állapotba kerül"), ("B", "a régit töröljük, újat írunk helyette"), ("C", "a régit az új döntéshez igazítjuk"), ("D", "semmi: az elfogadott ADR nem változik")],
          "A", "Így a döntések története megmarad, és később is kiderül, miért volt olyan a rendszer.",
          "a C: az átírt ADR elveszíti a történetet – pedig éppen az a lényeg.")

gyakorolj(5, "C4-diagramok és döntésnaplók", "Rajzoltasd meg a kontextus- és konténerdiagramot, és írj két ADR-t.",
          [("Diagramok", ["Mermaid: kontextus, konténerek"]), ("Ellenőrizd", ["a szereplők = a SPEC szerepkörei?"]),
           ("ADR", ["stílus és hitelesítés, alternatívákkal"]), ("Összevetés", ["git diff m08-start m08-kesz"])],
          "Elvárt eredmény: két diagram és két ADR, mindkettőben legalább két alternatíva és kitöltött MI-közreműködés mező. A /fejlesztoi-keszlet:adr-new parancs segít.")

# Egység 6 --------------------------------------------------------------------
d.szakasz("6", "Terv ágenssel", "Hogyan készíttessünk tervet és feladatlistát úgy, hogy a döntés a miénk maradjon?",
          ["Plan módban PLAN.md-t és TASKS.md-t készíttet", "Öt szempont szerint átnézi a tervet"],
          "Céldia. SPEC.md: mit és miért (J1, termékgazda); PLAN.md: hogyan (J2, vezető fejlesztő); TASKS.md: kis, kipipálható lépések REQ-hivatkozással és tesztfájllal. Ha a változás egy mondatban leírható, a terv kihagyható.")

s = d.tartalom("6 · Terv", "Felderítés, alternatívák, terv, átnézés, J2", """Plan mód (Shift+Tab vagy --permission-mode plan): az ágens olvas, feltár, tervet ír, de a terv jóváhagyásáig nem módosít; a tervet Ctrl+G-vel a saját szerkesztőnkben is átírhatjuk.
Lépésméret: legfeljebb kb. egyórás, önállóan tesztelhető és commitolható lépések. Átnézési szempontok: lefedettség, lépésméret, kockázat, visszaállítás, hatókör (nem-cél, új függőség).
Buktató: technikai alapértéknek látszó üzleti szabály („92 nap”) – jelölni kell.
Eset: a mintaprojekt TASKS.md-je 18 lépés, mindegyik REQ-gel és tesztfájllal; a REQ-028 a K-05-ig kimarad.""", lead="A terv a jóváhagyott specifikációból, új munkamenetben, plan módban indul.")
d.kep(s, str(KEP / "terv-folyamat.png"), y=1.9, h=3.5)
d.kulcs(s, "Lefedettség · lépésméret · kockázat · visszaállítás · hatókör – és csak utána J2.", y=5.6)

ellenorzo("6 · Terv", "Melyik dokumentum válaszol a „hogyan?” kérdésre, és ki hagyja jóvá?",
          [("A", "PLAN.md, a vezető fejlesztő (J2)"), ("B", "SPEC.md, a termékgazda (J1)"), ("C", "TASKS.md, az ágens"), ("D", "CLAUDE.md, a csapat")],
          "A", "A SPEC.md a mit és miért, a PLAN.md a hogyan, a TASKS.md a kis lépések.",
          "a C: a feladatlista a terv része, és nem az ágens hagyja jóvá.")

gyakorolj(6, "terv és feladatlista", "Készíttesd el a tervet a /plan-from-spec paranccsal, nézesd át, és hagyd jóvá.",
          [("Terv", ["/fejlesztoi-keszlet:plan-from-spec"]), ("Átnézés", ["friss kontextusban, csak helyesség"]),
           ("Öt szempont", ["és a technikai alapértékek jelölése"]), ("J2 + PR", ["docs(plan): …"])],
          "Elvárt eredmény: a TASKS.md minden lépése legfeljebb kb. egyórás, REQ-re és tesztfájlra hivatkozik. Összevetés: m08-kesz. Tipikus hiba: egy lépés „a teljes backend” – bontani kell.")

# Zárás -----------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Korlátok", "csapat, terhelés, üzemeltetés, költség"), ("2 Alternatívák", "plan mód, 2–3 változat, REQ-hatás"), ("3 Stílus", "moduláris monolit kiindulásnak"), ("4 Szerződés", "OpenAPI, állapotgép, RFC 9457"),
       ("5 Adatmodell", "főnevekből; időzóna, adatvédelem, napló"), ("6 Ábra és ADR", "C4 szövegként; ADR MI-jelöléssel"), ("7 Terv", "PLAN, TASKS, öt szempont, J2")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens javasol és dokumentál – az ember választ, és a választás indoklása a tárolóba kerül.", y=5.6)

s = d.tartalom("Zárás", "Ismétlés: amire ez a modul épült", """Kérdezd vissza:
1. Miért friss kontextusú átnéző nézi át a specifikációt? (7. fejezet) – Mert nem látta a szerző feltevéseit.
2. Mit tartalmaz a SPEC.md, és mi a nem cél szerepe? (7. fejezet) – Mit és miért; a nem cél véd a hatókör-kiterjesztés ellen, és a terv átnézésének is mércéje.
3. Melyik jóváhagyási pont a J2, és ki adja? (5. fejezet) – A terv jóváhagyása, a vezető fejlesztő.
4. Mikor hagyható el a terv a munkaciklusból? (4. fejezet) – Ha a változás egy mondatban leírható; bizonytalan, több fájlt érintő vagy ismeretlen kódnál nem.""")
d.oldalkartya(s, "Gondold végig", ["Miért friss kontextusú átnéző nézi át a specifikációt?", "Mi a nem cél szerepe a terv átnézésénél?", "Ki adja a J2 jóváhagyást?", "Mikor hagyható el a terv?"],
              x=0.95, y=1.45, w=11.45, h=3.7, meret=16)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/08.html", y=5.4)

s = d.tartalom("Zárás", "Összegző feladat és napló", f"""Az összegző feladat egy R1-es funkció arányos terve: kell-e új ADR, mely végpontok és táblák változnak, rövid PLAN.md és TASKS.md, átnézés és jóváhagyás.
Napló: melyik javaslatot fogadtam el a korlátok kimondása után? Mit jelöltem technikai alapértéknek?
Gyakorlat: {LAB}""", lead="Egy R1-es funkció arányos terve – és egy bekezdés arról, miért elég rövidebb, mint a SPEC 001-hez.")
d.kartyak(s, [("Összegző feladat", ["R1-es funkció: ADR kell-e, végpontok, táblák, PLAN, TASKS, J2"]),
              ("Találd meg a hibát", ["túltervezés, óriáslépés, nem-cél a tervben, jelöletlen alapérték, hiányzó kockázat"]),
              ("Napló", ["mit kértem, hol tévedett az ágens, mit csinálnék másképp"])], y=2.05, h=2.9, meret=13.5)
d.kulcs(s, "Kiindulás: m08-start · mintamegoldás: m08-kesz", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Brown, S.: The C4 model for visualising software architecture. c4model.com", "Nygard, M. (2011): Documenting Architecture Decisions.",
     "Fowler, M. (2015): MonolithFirst. martinfowler.com", "Fielding, R. T. (2000): Architectural Styles and the Design of Network-based Software Architectures. PhD, UC Irvine",
     "RFC 9110 (2022): HTTP Semantics · RFC 9457 (2023): Problem Details for HTTP APIs", "OpenAPI Initiative: OpenAPI Specification v3.2.0 (2025), v3.2.1 (2026)",
     "ISO/IEC/IEEE 42010:2022 – Architecture description", "Anthropic (2026): Permission modes – plan mode. code.claude.com/docs",
     "Mintaprojekt: docs/architektura.md, docs/adr/, docs/api/openapi.yaml, specs/001-rendezvenyek/PLAN.md, TASKS.md (m08-kesz)"], meret=13, ter=5)

d.ment(KI / "08-architektura.pptx")
print("kész:", len(d.prs.slides), "dia")
