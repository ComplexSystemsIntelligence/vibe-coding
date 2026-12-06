#!/usr/bin/env python3
"""A 11. modul diasora: Middleware és integráció (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/11-middleware.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 11. modul")


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevhit):
    """Egy kérdés a kérdésbankból; a válasz és a magyarázat az előadói jegyzetben."""
    betuk = "ABCD"
    jegyzet = (f"Tedd fel a kérdést, adj egy kis gondolkodási időt, és kérj kézfeltartást vagy szavazást. "
               f"Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevhit}")
    s = d.tartalom(rovat, "Ellenőrizd magad", jegyzet, lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.85
        d.doboz(s, 0.95, y, 11.45, 0.7, SZURKE)
        t = d.tb(s, 1.1, y, 0.6, 0.7, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.75, y, 10.5, 0.7, v, anchor=MSO_ANCHOR.MIDDLE, meret=15)
    return s


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=mit)
    d.kulcs(s, f"Gyakorlati útmutató, 11. gyakorlat, {n}. feladat", y=4.6)
    return s


# --- Címdia, nyitó eset, napirend -------------------------------------------
d.cimdia("Middleware és integráció", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 11. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/11-middleware.html\nGyakorlat: {LAB}\nKiindulás: m11-start; mintamegoldás: m11-kesz, a változáskéréshez m11-dontesek → m11-kozos-karbantartas.")

s = d.tartalom("Nyitó eset", "Visszaigazolás egy meg nem történt vásárlásról",
               """Indítsd a kérdéssel: kapott-e már valaki visszaigazoló levelet olyan vásárlásról, amely végül nem sikerült? Hagyj két-három történetet. Az eset: egy jegyrendszer a levelet a vásárlás közben, közvetlenül küldte; lassú levelezőszervernél a vevő várt, meghiúsult fizetésnél a levél már elment. Vezesd át: a program logikája hibátlan volt – a gond a rendszer határán keletkezett. Ez a modul erről a határról szól.""",
               lead="A belső logika kiszámítható – a levelezőszerver, a fizetési szolgáltató és a böngésző nem.")
d.kartyak(s, [("„Fél percig nem történik semmi”", ["a vevő vár a levelezőszerverre", "", "**Bizonytalan lépés a kérés útjában.**"]),
              ("Levél meghiúsult vásárlásról", ["a levél elment, a vásárlás visszagörgetődött", "", "**Az értesítés és az állapot szétvált.**"])],
          y=1.95, h=3.0, szin=[NARANCS, PIROS], meret=14.5)
d.kulcs(s, "A kérdés: hogyan építsük meg a határréteget, hogy a környezet hibái ne a felhasználó bajává váljanak?", y=5.25)

s = d.tartalom("Napirend", "Hat egység", "Mutasd meg a napirendet: minden egység egy tanulási eredmény, a végén ellenőrző kérdéssel és gyakorlati feladattal. A szakasz és a laborfeladat sorszáma egyezik.")
for i, (a, b) in enumerate([("1", "Middleware és az integráció specifikációja"), ("2", "Háttérfolyamat és kimenő sor"), ("3", "Kapcsolódás a külvilághoz"),
                            ("4", "A nyilvános felület védelme"), ("5", "Saját MCP-szerver"), ("6", "Változáskérés")]):
    y = 1.4 + i * 0.7
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Egységenként", ["cél", "rövid magyarázat", "ellenőrző kérdés", "gyakorlati feladat"], x=7.8, y=1.5, w=4.6, h=4.0, meret=15)

# --- 1. egység --------------------------------------------------------------
d.szakasz("1", "Middleware és az integráció specifikációja", "Mi tartozik a rendszer határára, és hogyan lesz belőle specifikáció?",
          ["Megkülönbözteti a middleware két jelentését, és a külső kapcsolatokra önálló specifikációt ír, a nyitott kérdéseket beállításként kezelve"],
          "Olvasd fel a célt. Kérdezd meg: ki hallotta már a middleware szót, és mit értett rajta? Tipikusan csak az egyik jelentést ismerik.")

s = d.tartalom("1 · Elv", "Nyitott kérdés = beállítás, nem kitalált érték", """Két jelentés: szűkebben a kérés útjába illesztett réteg (sebességkorlát, CORS), tágabban minden, ami a környezettel köt össze (sor, munkás, azonosítás, levelezés). Az integráció saját specifikációt kap: megbízhatóság, kifelé menő adat, nyitott kérdések. Hangsúlyozd: az ágens a réseket magabiztosan kitölti – ezért a nyitott részlet beállítás legyen, alapérték nélkül. A rendezvénynaptárban három ilyen kérdés volt (K-03, K-08, K-09); a döntés egyetlen pull request lett.""",
               lead="A döntés után a sorrend: specifikáció → szerződés → kód és tesztek.")
d.kep(s, str(KEP / "integraciok.png"), x=0.95, y=1.95, w=7.3, h=3.6)
d.oldalkartya(s, "A specifikációban", ["mi történik kiesésnél?", "mi látszik kifelé?", "ki dönt a nyitott kérdésről?", "amíg nincs döntés: kikapcsolva vagy legszűkebb mód"], x=8.6, y=1.95, w=3.8, h=3.6, meret=13)

ellenorzo("1 · Ellenőrizd magad", "Hogyan kezeljük a specifikációban azt az üzleti részletet, amelyről még nincs döntés?",
          ["az ágens által javasolt ésszerű értékkel", "beállításként, üzleti alapérték nélkül; addig kikapcsolva vagy a legszűkebb módon",
           "a funkció kihagyásával, amíg valaki nem kéri", "egy gyakori iparági értékkel, amelyet később módosítunk"], 1,
          "Így a kérdésnek kijelölt helye van, és a döntés később egyetlen, körülhatárolt változtatás lesz.",
          "„az ésszerű érték jobb, mint a semmi” – de az ésszerű érték is üzleti döntés, amelyet nem az ágens hoz meg.")
gyakorolj(1, "specifikáció az integrációkhoz", "Specifikációs interjú az integrációkról, összevetés a SPEC 002-vel, ADR a kimenő sorról.",
          "Mutasd meg a mintaprompt utolsó mondatát („ami nem tőlem jön, az nyitott kérdés”), és kérd, hogy ezt figyeljék az ágens válaszában.")

# --- 2. egység --------------------------------------------------------------
d.szakasz("2", "Háttérfolyamat és kimenő sor", "Mi kerüljön a kérés útjába, és hogyan lesz megbízható az értesítés?",
          ["Eldönti, mi tartozik a kérés útjába és mi a háttérbe, és megbízható értesítést épít kimenő sorral"],
          "Kérdezd meg: mi a baj azzal, ha a levelet „a válasz után, a háttérben” küldjük? Várható válasz: semmi. Vezesd rá: folyamatleállás, visszagörgetés.")

s = d.tartalom("2 · Kimenő sor", "Az értesítés a tranzakcióban születik", """Az értesítést nem küldjük el, hanem a kérés tranzakciójában egy táblába írjuk; egy külön munkás a véglegesítés után küldi. Három részlet: zárolás kihagyással (FOR UPDATE SKIP LOCKED – két munkás sem küld kétszer), újrapróbálkozás növekvő várakozással, legalább egyszeri kézbesítés. A tesztben az idő paraméter, nem sleep. Helyben a levelek a Mailpitbe mennek.""",
               lead="Visszagörgetés → nincs sor → nincs levél. Lassú levelezőszerver → a felhasználó nem vár.")
d.kep(s, str(KEP / "kimeno-sor.png"), y=1.95, h=3.0)
d.kulcs(s, "Az időfüggő függvény paraméterként kapja a „mostot” – a teszt egy másodpercet sem vár.", y=5.15)

ellenorzo("2 · Ellenőrizd magad", "Mi a kimenő sor (transactional outbox) lényege?",
          ["a levelet a böngésző küldi el", "az értesítés a kérés tranzakciójában egy táblába kerül, és egy háttérfolyamat a véglegesítés után küldi",
           "az értesítést egy külső üzenetközvetítő tárolja a tranzakción kívül", "a levelet a címzett tölti le kézzel"], 1,
          "Így az értesítés pontosan akkor létezik, amikor az állapotváltás is.",
          "„elég a háttérben küldeni” – a háttérben küldés a visszagörgetés gondját nem oldja meg.")
gyakorolj(2, "kimenő sor, munkás és emlékeztető", "Munkás zárolással és újrapróbálkozással; a Mailpit leállítása és újraindítása; emlékeztető teszttel előre.",
          "Élő bemutatóként állítsd le a Mailpitet (docker compose stop mail), küldj be egy rendezvényt, indítsd újra: a levél pontosan egyszer érkezik meg. Tartalék: git diff m11-start m11-kesz -- api/app/munkas.py")

# --- 3. egység --------------------------------------------------------------
d.szakasz("3", "Kapcsolódás a külvilághoz", "Hogyan kötünk be azonosítási szolgáltatót, naptárprogramokat és más honlapokat?",
          ["Szabvánnyal kapcsolódik: OpenID Connect, iCalendar, beágyazható elem CORS-szabályokkal"],
          "Két szabály vezet: szabvánnyal kapcsolódjunk, és a biztonsági protokollt bevált könyvtár kezelje.")

s = d.tartalom("3 · Három kapcsolat", "Szabvány és bevált könyvtár", """OIDC: átirányítás state-tel, nonce-szal, PKCE-vel, kódcsere, tokenellenőrzés – könyvtárral; a saját szabály: csak ellenőrzött e-mail, csak helyi visszatérési cím. iCalendar: 75 oktettes sorok, jelölt elválasztók, állandó UID, STATUS:CANCELLED. Beágyazás: egyedi HTML-elem árnyék-DOM-mal, a cím szövegként. CORS *: csak GET, süti nélkül – de nem jogosultsági eszköz. Futó eset: egy "\\;" a kódban csak figyelmeztetést adott; azóta a figyelmeztetés hiba.""")
d.kartyak(s, [("OpenID Connect", ["bevált könyvtár", "ellenőrzött e-mail", "nincs nyitott átirányítás"]),
              ("iCalendar", ["állandó UID", "lemondás: CANCELLED", "UTF-8-at nem vág ketté"]),
              ("Beágyazott elem", ["árnyék-DOM", "a cím szövegként", "CORS *: csak GET, süti nélkül"])], y=1.5, h=3.1, szin=[KEK, TURKIZ, NARANCS], meret=13.5)
d.kulcs(s, "A figyelmeztetést ugyanúgy olvasni kell, mint a hibát – és ami lehet, legyen hiba.", y=4.9)

ellenorzo("3 · Ellenőrizd magad", "Miért biztonságos az Access-Control-Allow-Origin: * egy nyilvános, csak olvasható API-n?",
          ["mert a csillag minden jogosulatlan hozzáférést kizár", "mert a CORS megakadályozza a túlterhelést",
           "mert csak GET-re és süti nélkül szól, és ezt bárki bejelentkezés nélkül is megkapja", "mert a böngésző a csillagot figyelmen kívül hagyja"], 2,
          "A CORS nem jogosultsági eszköz, szerverről érkező kérést nem korlátoz; a terhelés ellen a sebességkorlát véd.",
          "„a CORS véd a támadóktól” – a CORS csak azt szabályozza, hogy a böngészőben futó szkript megkapja-e a választ.")
gyakorolj(3, "iCal és beágyazható naptár", "iCal-végpont és előfizetés, beágyazható elem, két CORS-beállítás a böngésző konzoljában.",
          "Kérd, hogy a két CORS-beállításnál készítsenek képernyőképet a konzolról – ez lesz a bizonyíték a pull requestben.")

# --- 4. egység --------------------------------------------------------------
d.szakasz("4", "A nyilvános felület védelme", "Hogyan védjük a bejelentkezés nélkül elérhető API-t a túlterheléstől?",
          ["Sebességkorlátot tesz a nyilvános felületre szabványos 429-es válasszal, és leírja a megoldás határait"],
          "Kérdezd meg: mi történik, ha egy hibás szkript másodpercenként százszor kérdez? És véd-e ellene a CORS?")

s = d.tartalom("4 · Tokenvödör", "Kliensenként egy vödör", """Minden kérés elvesz egy tokent, a tokenek folyamatosan visszatöltődnek; üres vödörnél 429 Too Many Requests, szabványos hibaleírással és Retry-After fejléccel. A middleware csak a nyilvános útvonalakra vonatkozik (teszt). Tiszta függvény a „most” paraméterével. Tudatos határ: memóriában, egy példányra; több példánynál proxy vagy közös tár – leírva.""")
d.kartyak(s, [("Tiszta függvény", ["enged(kulcs, most) → várakozás", "", "**A teszt nem vár.**"]),
              ("Tudatos határ", ["memóriában, egy példányra", "több példány: proxy vagy közös tár", "", "**Leírva a kódban és a telepítési döntésben.**"])], y=1.5, h=3.3, szin=[ZOLD, NARANCS], meret=14)
d.kulcs(s, "Próba: 130 kérés egymás után – hányadiknál jön a 429?", y=5.1)

ellenorzo("4 · Ellenőrizd magad", "Mit ad vissza a nyilvános API, ha egy kliens túllépi a sebességkorlátot?",
          ["403-as állapotkódot", "500-as állapotkódot", "429-es állapotkódot szabványos hibaleírással és Retry-After fejléccel", "200-as állapotkódot üres válasszal"], 2,
          "A Retry-After megmondja, hány másodperc múlva érdemes újra próbálkozni.",
          "„403, hiszen tiltott” – a 403 a jogosultság hiányát jelzi, a 429 a túl sok kérést.")
gyakorolj(4, "sebességkorlát", "Tokenvödör a nyilvános API-ra; 130 kérés bash- és PowerShell-ciklussal.",
          "Windowsos hallgatóknak mutasd meg a PowerShell-változatot is; a konténerben a bash-ciklus fut.")

# --- 5. egység --------------------------------------------------------------
d.szakasz("5", "Az ágens és a rendszer: saját MCP-szerver", "Hogyan adhat a saját rendszerünk eszközt egy MI-ágensnek – biztonságosan?",
          ["Saját, csak olvasó MCP-szervert ír Pythonban, kipróbálja, a Claude Code-ban beköti, és integrációs teszttel ellenőrzi"],
          "Fordítsd meg a nézőpontot: eddig az ágens írta a rendszert, most a rendszer ad eszközt az ágensnek. Fogalmak röviden: az MCP nyílt protokoll (specifikáció: 2026-07-28); a gazda (Claude Code) szerverekhez kapcsolódik; a szerver eszközt (a modell hívja), erőforrást (csatolható adat) és promptot adhat. Helyben stdio, a fejlesztő jogosultságaival; távolról Streamable HTTP, hitelesítéssel és korláttal. Hatókörök: helyi (alap), projekt (.mcp.json, jóváhagyással), felhasználói. Két kérdés minden szervernél: mit láthat az ágens, és hol fut?")

s = d.tartalom("5 · Lépésenként", "Saját MCP-szerver néhány sorban", """Élő bemutató: uv add "mcp[cli]", a konyvtar.py a kézikönyvből, uv run mcp dev konyvtar.py (Inspector), claude mcp add konyvtar -- uv run konyvtar.py, /mcp, kérdés. A bekötés, a hatókörök és a jóváhagyás a 4. fejezetből ismert (ott a távoli dokumentációs szervert kötötték be); itt csak a helyi programként induló szerver az új. A projekt .mcp.json-jában a claude-code-docs mellé kerül a rendezvenynaptar szerver. Figyelmeztesd őket: az SDK 2.x-ben az osztály MCPServer; a régi leírások és az ágens emlékezete FastMCP-t írhat (1.x). Tipikus hiba: print() a stdio-szerverben – összezavarja az üzeneteket; logging kell. Tartalék, ha a bemutató elakad: a kézikönyv kész kódja.""")
d.kep(s, str(KEP / "sajat-mcp-szerver.png"), y=1.4, h=2.75)
d.kod(s, "konyvtar.py (részlet)", ["from mcp.server import MCPServer", 'mcp = MCPServer("konyvtar")', "@mcp.tool()", "def konyv_keresese(kifejezes: str) -> list[dict]:",
      '    """Könyvek keresése címben és szerzőben."""'], x=0.95, y=4.3, w=7.55, h=1.55, meret=11)
d.oldalkartya(s, "Ne felejtsd", ["docstring = eszközleírás", "stdio: nincs print()", "első változat: csak olvas"], x=8.8, y=4.3, w=3.6, h=1.55, meret=12)

ellenorzo("5 · Ellenőrizd magad", "Mi a szerepe a docstringnek egy @mcp.tool() dekorátorral jelölt függvényben?",
          ["csak a fejlesztőknek szóló megjegyzés, a modell nem látja", "ebből lesz az eszköz leírása, ez alapján dönti el a modell, mikor és hogyan hívja",
           "a függvény visszatérési értékét határozza meg", "az eszköz jogosultságait állítja be"], 1,
          "A paraméterek típusaiból a bemenet leírása, a docstringből az eszköz leírása készül.",
          "„a docstring csak dokumentáció” – itt a modell ebből választ eszközt.")
gyakorolj(5, "saját MCP-szerver lépésenként", "A könyvtári példa Inspectorral, majd a rendezvénynaptár szervere helyben és távolról, a Claude Code-ból kérdezve.",
          "Futó eset a megbeszéléshez: a rendezvénynaptár szerverének egységtesztjei zöldek voltak, stdio-n indítva mégis hibával leállt – hiányzó modellbetöltés miatt. Kérdezd meg, milyen teszt fogta volna meg.")

# --- 6. egység --------------------------------------------------------------
d.szakasz("6", "Változáskérés", "Mi történik, ha a döntés nem egy beállítást, hanem a folyamatot írja át?",
          ["Egy folyamatot átíró döntést változáskérésként vezet végig: felváltott követelmények, nem visszafelé kompatibilis szerződés, adatmigráció"],
          "Kérdezd meg: mi a különbség egy nyitott kérdés lezárása és egy változáskérés között?")

s = d.tartalom("6 · Négy új dolog", "Felváltott követelmények, adatok, szerződés, felelősség", """A sorrend ugyanaz, mint egy új funkciónál. Új: (1) saját specifikáció, elején, mit vált fel; a régiek áthúzva maradnak; (2) adatmigráció a meglévő adatokra, a veszteség kimondva; (3) nem visszafelé kompatibilis szerződés – a fordító hibalistája munkalista; (4) ha bárki szerkeszthet, a felelősséget a pontos napló adja. Futó eset: a rendezvénynaptár közös karbantartása; minden teszt zöld volt, a napló képernyőképe mégis tíz mezőt mutatott egy helyett.""",
               lead="Ami a döntésből nem következik, az kimondott feltételezés vagy új nyitott kérdés.")
d.kep(s, str(KEP / "valtozaskeres.png"), y=1.95, h=2.6)
d.kep(s, str(KEP / "rn-kozos-naplo.png"), y=4.7, h=1.0)
d.kulcs(s, "A felületet a felhasználó szemével is meg kell nézni: képernyőkép a végén.", y=5.85)

ellenorzo("6 · Ellenőrizd magad", "Miért kap a változáskérés saját specifikációt, ahelyett hogy a régit átírnánk?",
          ["mert a régi specifikáció már túl hosszú", "mert a régit nem lehet módosítani",
           "mert így látszik, mit és miért vált fel, a régi követelmények áthúzva megmaradnak", "mert minden új funkcióhoz új specifikáció kell"], 2,
          "Így a követelmények története nem vész el, és a lefedettség ellenőrzése nem kér tesztet a megszűnt követelményekhez.",
          "„a specifikáció a jelen állapotot írja le, a régi felesleges” – a felváltás oka és hatóköre csak így követhető.")
gyakorolj(6, "változáskérés – közös karbantartás", "SPEC 003, oda-vissza kipróbált migráció, a fordító hibalistája, dokumentumfeltöltés, a napló képernyőképe.",
          "Tartalék: git diff m11-dontesek m11-kozos-karbantartas --stat. Kérd, hogy a migrációt oda-vissza próbálják ki, és írják le, mi vész el visszafelé.")

# --- Zárás ------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer nyolc lépésben", "Foglald össze a nyolc lépést; kérdezd meg, melyik volt új, és melyiket alkalmazták már korábban más formában (például a tiszta függvényt a „most” paraméterével).")
lep = [("1 Specifikáció", "nyitott kérdés = beállítás"), ("2 Kérés vagy háttér", "bizonytalan lépés a háttérbe"), ("3 Kimenő sor", "tranzakció, zár, újrapróbálás"), ("4 Szabvány + könyvtár", "OIDC, RFC 5545, egyedi elem, CORS"),
       ("5 Védett nyilvános API", "429 + Retry-After, határok"), ("6 Szűk MCP", "pontos leírás, csak olvas"), ("7 Valódi indítás is", "helyettesítés + integrációs teszt"), ("8 Változáskérés", "SPEC, ADR, migráció, képernyőkép")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "A rendszer határán a környezet hibázik – a mi dolgunk, hogy ez ne legyen a felhasználó baja.", y=5.6)

s = d.tartalom("Ismétlés", "Amire ez a modul épít", "Térközös ismétlés: tedd fel a kérdéseket gyorsan, válaszokat a csoporttól kérj. Válaszok: 1. nyitott kérdésként, felelőssel; 2. a szerződés módosításával; 3. ugyanabban a tranzakcióban, egységesen; 4. claude mcp add, a csapat közös, titok nélküli szerverét projekt-hatókörben, a .mcp.json-ba, jóváhagyással.")
d.oldalkartya(s, "Korábbi fejezetekből", ["7. Mi a teendő, ha a specifikációs interjúban egy szám nem a termékgazdától jön?", "8. Mi a teendő, ha el kell térni az API-szerződéstől?",
                                          "9. Hogyan kezeljük a hibákat és a tranzakciót a backendben?", "4. Hogyan kötöttünk be MCP-szervert, és melyik hatókörbe?"], x=0.95, y=1.45, w=11.45, h=4.0, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/11.html", y=5.75)

s = d.tartalom("Gyakorlat", "Összegző feladat és napló", f"Az összegző feladat egy integrációs jelentés a pull requesthez, bizonyítékokkal. A napló két saját kérdése: hol próbált az ágens értéket kitalálni, és mit mutatott meg az Inspector vagy az integrációs teszt. Gyakorlat: {LAB}",
               lead="Integrációs jelentés bizonyítékokkal: megbízhatóság, kifelé menő adat, védelem, az ágens szemszöge.")
d.kartyak(s, [("Megbízhatóság", ["Mailpit le-föl", "pontosan egy levél"]), ("Kifelé menő adat", ["iCal = elem = MCP", "név, e-mail nincs"]),
              ("Védelem", ["429 és Retry-After"]), ("Az ágens szemszöge", ["kérdés MCP-n át", "miért nincs írás?"])], y=2.0, h=2.5, meret=13, cimmeret=14)
d.kulcs(s, "Ahol nincs bizonyíték, a jelentés ezt kimondja – nem állítja, hogy kész.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Richardson, C.: Pattern: Transactional outbox · PostgreSQL: Explicit Locking", "OpenID Connect Core 1.0 · RFC 7636 (PKCE) · RFC 9700 (OAuth 2.0 Security BCP)",
     "RFC 5545: iCalendar · WHATWG HTML: Custom elements · WHATWG Fetch: CORS · RFC 6585: 429 Too Many Requests", "Model Context Protocol Specification 2026-07-28 · MCP Python SDK 2.x · Build an MCP server",
     "Anthropic: Connect Claude Code to tools via MCP · OWASP: File Upload Cheat Sheet", "Mintaprojekt: specs/002-integraciok, docs/adr/0005, api/app/munkas.py, api/app/mcp_szerver.py (m11-kesz); specs/003-kozos-karbantartas, docs/adr/0006 (m11-kozos-karbantartas)"], meret=12.5, ter=4)

d.ment(KI / "11-middleware.pptx")
print("kész:", len(d.prs.slides), "dia")
