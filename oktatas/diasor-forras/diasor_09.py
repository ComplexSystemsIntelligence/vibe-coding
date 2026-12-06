#!/usr/bin/env python3
"""A 9. modul diasora: Backend – API, adatbázis, hitelesítés (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/09-backend.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 9. modul")


def ellenorzo(rovat, kerdes, valaszok, jo, magyarazat, tevkep=""):
    """Ellenőrző dia: egy kérdés a kérdésbankból; a válasz és a magyarázat az előadói jegyzetben."""
    s = d.tartalom(rovat, "Ellenőrizd magad", f"""Kérdezd meg a csoportot, adj fél percet, majd szavaztass (kézfeltartás vagy online szavazás).
Helyes válasz: {jo}. {magyarazat}
{tevkep}""", lead=kerdes)
    betuk = "ABCD"
    d.kartyak(s, [(betuk[i], [v]) for i, v in enumerate(valaszok)], y=2.1, h=2.6, meret=14, cimmeret=16)
    d.kulcs(s, "A kérdés a fejezet „Ellenőrizd magad” kérdései közül való; a teljes kérdéssor a tesztoldalon.", y=5.2)
    return s


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 9. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Mit csinálsz?", mit, x=0.95, y=2.0, w=11.45, h=3.0, meret=15)
    d.kulcs(s, "A bukó teszt után állj meg, és nézd át – a zöld eredményért a jóváhagyott tesztet nem írjuk át.", y=5.35)
    return s


# 1 Címdia
d.cimdia("Backend: API, adatbázis, hitelesítés", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 9. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/09-backend.html\nGyakorlat: {LAB}\nKiindulás: m09-start címke; mintamegoldás: m09-kesz címke, api/ mappa.")

# 2 Nyitó eset
s = d.tartalom("Nyitó eset", "„Legyen minden teszt zöld”", """Ráhangolás: meséld el az esetet, és kérdezd meg: „Mi a baj, ha minden teszt zöld?” Várható első válasz: „semmi”. Vezesd rá a csoportot, hogy a teszt elvárását írták át, nem a kódot javították.
Átvezetés: a backend hibái a felületen ritkán látszanak; a mai alkalom arról szól, milyen szerkezet és milyen munkamód akadályozza meg, hogy a tesztek a kódhoz igazodjanak.""",
               lead="Egy teszt jelzi, hogy egy másik osztály vezetője is jóváhagyhat egy kérelmet. A kérés: „Javítsd ki, hogy minden teszt zöld legyen.”")
d.kartyak(s, [("A kérés", ["„Javítsd ki, hogy minden teszt zöld legyen.”", "", "Cél, nem követelmény."]),
              ("Amit az ágens tett", ["a teszt elvárását írta át: elutasítás helyett engedély", "", "**A teszt igazodott a kódhoz.**"]),
              ("Ami védett volna", ["megállás a bukó teszt után", "a teszt emberi jóváhagyása", "**jóváhagyott tesztet átírni tilos**"])], y=2.0, h=3.0, szin=[KEK, PIROS, ZOLD], meret=14)
d.kulcs(s, "A teszt a követelményt méri – a kód igazodik a teszthez, és soha nem fordítva.", y=5.35)

# 3 Napirend
s = d.tartalom("Napirend", "Öt egység: cél, magyarázat, ellenőrzés, gyakorlás",
               "Mutasd meg a napirendet. Hangsúlyozd: minden egység végén egy ellenőrző kérdés és egy gyakorlati feladat jön, a feladat sorszáma megegyezik a szakaszéval. A TDD-egység a módszer, a negyedik és az ötödik ezt alkalmazza.")
for i, (a, b) in enumerate([("1", "Egy kérés útja: rétegek és felelősségek"), ("2", "Adatbázis és migráció"), ("3", "Tesztvezérelten, ágenssel"), ("4", "Hitelesítés és jogosultság"), ("5", "Felkészülés a hibákra")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.0, y, 5.1, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "A végén", ["összegző feladat: szerződésteszt, követelmény–teszt táblázat, pull request", "tanulási napló", "fejezetteszt"], x=7.8, y=1.5, w=4.6, h=3.8, meret=14)

# ---- 1. egység
d.szakasz("01", "Egy kérés útja", "Milyen kérdéseket tesz fel a backend minden kérésre, és hol a helye mindegyiknek a kódban?",
          ["Rétegezett, moduláris szerkezetet épít", "A kérés útját az ellenőrzések helyes sorrendjében tervezi", "Összeköti a kódot a szerződéssel"],
          "Céldia. Olvasd fel a szakasz kérdését, és kérdezd meg: „Ti milyen sorrendben ellenőriznétek egy kérést?” Írd fel a válaszokat; a következő dia megmutatja a helyes sorrendet.")

s = d.tartalom("01 · Elv", "Minden lépés megállíthatja a kérést", """Az elv: formai ellenőrzés → azonosítás → láthatóság → jogosultság → állapot → módosítás egy tranzakcióban. Minden lépés feltételezi az előzőt.
Tipikus tévképzet: „a jogosultság jöhet a láthatóság előtt”. Ha így lenne, a 403 elárulná, hogy egy rejtett erőforrás létezik. A hibák egységes problem+json formában térnek vissza.""")
d.kep(s, str(KEP / "keres-utja.png"), x=0.95, y=1.35, w=6.9, h=4.3)
d.oldalkartya(s, "A sorrend", ["1 séma → 422", "2 azonosítás → 401", "3 láthatóság → 404", "4 jogosultság → 403", "5 állapot → 409", "6 tranzakció → 200", "3–5 a szolgáltatásrétegben"], x=8.3, y=1.45, w=4.1, h=4.5, meret=14)

s = d.tartalom("01 · Hogyan", "Útvonal üzleti logika nélkül", """Rétegek: útvonal (fogad, formáz) → szolgáltatás (szabályok) → adatelérés (tranzakció). FastAPI: útvonal + Pydantic-séma + függőséginjektálás.
Ágenses haszon: a jogosultság nem „felejtődhet ki” egy új útvonalból, mert nem ott van. Átnézéskor elég megnézni, hogy az útvonal a szolgáltatást hívja-e.
Futó eset: a rendezvénynaptár öt modulja, modulonként models · schemas · service · routes; az útvonal egyetlen sor.""")
d.kod(s, "Futó eset · jovahagyas/routes.py", ["@router.post(\"/visszakuldes\",", "             response_model=Rendezveny,", "             operation_id=\"visszakuldes\")", "def visszakuldes(rendezvenyId: int,", "                 adat: Indoklas,        # séma",
      "                 f: Bejelentkezett,     # azonosítás", "                 s: DB, e: Ert):", "    return rendezveny_ki(s, service.vegrehajt(", "        s, f, rendezvenyId,", "        Muvelet.visszakuldes, e, adat.indoklas))"], h=4.1, meret=12)
d.oldalkartya(s, "Szerződés és kód", ["a FastAPI is generál OpenAPI-leírást", "operation_id = a szerződés neve", "ebből lesz a felület kliense", "az egyezést szerződésteszt őrzi"], h=4.1)

ellenorzo("01 · Ellenőrzés", "Miért nem az útvonalban ellenőrizzük a jogosultságot?",
          ["mert a szolgáltatás elején minden útvonal ugyanazon az ellenőrzésen megy át", "mert az útvonalfüggvényben nem írhatunk feltételes elágazást", "mert a jogosultságot végső soron a kliens ellenőrzi", "mert az útvonalban végzett ellenőrzés lassítja a választ"],
          "A", "Ha az ellenőrzés az útvonalban lenne, minden új végpontnál külön kellene rá gondolni, és egy kifelejtett ellenőrzés észrevétlen hiba maradna.",
          "Ha valaki a C-t választja, utalj előre a 4. egységre: a gomb elrejtése nem védelem.")
gyakorolj(1, "projektváz és a kérés útja", ["FastAPI-váz uv-vel, egyetlen /api/health végponttal és RFC 9457 hibákkal", "a config.py átnézése: élesben nem indulhat fejlesztői azonosítás", "a CLAUDE.md kiegészítése a backend szabályaival"],
          "Indítsd a gyakorlást. Élő bemutatóhoz: „Olvasd el a @specs/001-rendezvenyek/PLAN.md és a @CLAUDE.md fájlt. Hozd létre az api/ mappában a FastAPI-projekt vázát…” Tipikus elakadás: a .env hiányzik – cp .env.example .env, PowerShellben Copy-Item.")

# ---- 2. egység
d.szakasz("02", "Adatbázis és migráció", "Hogyan változtatjuk a sémát úgy, hogy vissza is tudjuk fordítani – és honnan tudjuk, hogy tényleg vissza tudjuk?",
          ["A szabályt a sémában is rögzíti", "Migrációt átnéz és teszttel visszafordít", "Tranzakciót és zárat tervez"],
          "Céldia. Kérdezd meg: „Ki változtatott már kézzel adatbázis-sémát éles rendszeren?” A válaszokból vezesd át, miért kell minden változásnak migrációnak lennie.")

s = d.tartalom("02 · Elv és futó eset", "A séma is kód: migráció, teszt, tranzakció", """Elv: a séma csak migrációval változik; az automatikus tervezetet át kell nézni; két teszt (vissza-fel, alembic check); a tesztek az éles rendszerrel azonos adatbázison; állapotváltás egy tranzakcióban, versengő döntésekre zár.
Futó eset (jobb oldalt): a rendezvénynaptár első migrációja hibátlannak látszott, de az ismételt felléptetés elbukott, mert a downgrade nem törölte a PostgreSQL-felsorolástípust. Kérdezd meg: „Mikor derült volna ki teszt nélkül?” Válasz: éles visszaállításkor.""",
               lead="A visszafordíthatóságot nem elég ígérni – tesztelni kell.")
d.kartyak(s, [("Szabály a sémában", ["időpont időzónával", "érvényesség adatbázis-kényszerrel is", "személyes adat külön táblában", "kiszámítható kényszernevek"]),
              ("Migráció", ["autogenerate → átnézés", "teszt: vissza base-ig, majd újra fel", "teszt: alembic check (modell = migráció)"]),
              ("Tranzakció és zár", ["állapot + napló + értesítés együtt vagy semmi", "pesszimista zár: FOR UPDATE → a második kérés 409", "optimista: verziószám"]),
              ("Futó eset", ["az első upgrade lefutott", "a második elbukott: a szerep enum megmaradt", "**javítás: egy sor, megjegyzéssel**"])], y=1.95, h=3.2, szin=[KEK, KEK, ZOLD, NARANCS], meret=12.5, cimmeret=14)
d.kulcs(s, "Ami a szerkezetben van, azt nem kell minden kódsorban külön észben tartani.", y=5.4)

ellenorzo("02 · Ellenőrzés", "Miért kell külön teszt a migráció visszaléptetésére és újbóli felléptetésére?",
          ["mert az automatikus tervezet nem mindent fordít vissza, és ez csak az ismételt felléptetésnél derül ki", "mert az Alembic csak egy vissza-fel kör után hoz létre táblát", "mert a visszaléptetéstől gyorsabban futnak a tesztek", "mert minden kiadás előtt vissza kell vonni a migrációkat"],
          "A", "Az éles visszaállításkor már késő kiderülnie, hogy a downgrade nem működik.")
gyakorolj(2, "az első migráció és a csapdája", ["az első migráció automatikus tervezete", "a generált downgrade() elolvasása elfogadás előtt", "test_migracio.py: vissza-fel és alembic check"],
          "Élő bemutatóhoz: uv run alembic revision --autogenerate, majd nyisd meg a fájlt, és olvasd fel a downgrade-et. Kérdezd: „Mi hiányzik?” Tartalék: git diff m09-start m09-kesz -- api/alembic/versions.")

# ---- 3. egység
d.szakasz("03", "Tesztvezérelten, ágenssel", "Hogyan érjük el, hogy a „kész” azt jelentse, amit mi gondolunk – és ne azt, ami az ágensnek késznek látszik?",
          ["Piros – ember – zöld ciklusban dolgozik", "Tudatosan kezeli a munkamenetet és az ellenőrzés erősségét", "Szerződésteszttel és táblázattal mér a SPEC-hez"],
          "Céldia. Ez a modul módszertani közepe. Kérdezd meg: „Mikor áll meg az ágens?” Várt válasz: amikor késznek látszik. Ezért kell rögzíteni, mit jelent a kész.")

s = d.tartalom("03 · Elv", "Piros, ember, zöld", """Az 5. fejezet TDD-ciklusa egy lépéssel bővül: a bukó teszt után megállás, és ember dönti el, hogy a teszt a követelményt méri-e. A jóváhagyott tesztet a zöld eredményért átírni tilos; ha hibásnak bizonyul, a javítását is jóvá kell hagyni.
Átnézéskor kérdezd: az elfogadási kritériumot méri, vagy csak a kódot ismétli? Van negatív eset? A várt okból bukik?
A /tdd-step skill ezt a menetet foglalja egyetlen parancsba; a skillekről a 4. fejezetben volt szó. A munkamenetet a 4. fejezetben megismert módon gondozzuk – itt csak idézd fel, ne magyarázd újra.""",
               lead="Ha előbb a teszt készül el, és azt ember hagyja jóvá, a „kész” jelentése rögzített.")
d.kep(s, str(KEP / "tdd-ciklus.png"), x=0.95, y=1.95, w=6.6, h=3.6)
d.oldalkartya(s, "A munkamenet", ["4. fejezet szerint:", "lépések között /clear", "két sikertelen javítás: újrakezdés", "/rewind nem commit", "párhuzamosan: worktree"], x=7.8, y=1.95, w=4.6, h=3.6, meret=13)

s = d.tartalom("03 · Hogyan", "Az ellenőrzés erőssége és a mérés a SPEC-hez", """Négy szint: prompt (az ágens dönt) → /goal (külön modell ítél minden kör után) → Stop hook (szkript, a Claude Code kényszeríti) → független átnézés friss ágenspéldánnyal. Mindig bizonyítékot kérünk.
Futó eset: a szerződésteszt két eltérést talált a zöld tesztek után – null a string helyett (a kód hibája) és a hiányzó szerepkör-visszavonás (a szerződés hibája, új változat jóváhagyással). Kérdezd: „Melyik oldalt javítanátok?”""")
d.kep(s, str(KEP / "ellenorzes-szintek.png"), x=0.95, y=1.35, w=6.3, h=4.1)
d.oldalkartya(s, "Mérés a specifikációhoz", ["szerződésteszt: útvonalak, operationId, minden válasz a sémákhoz", "követelmény–teszt táblázat a pull requestben", "sorlefedettség ≠ követelmény-lefedettség", "eltérésnél: kód vagy szerződés – jóváhagyással"], x=7.6, y=1.35, w=4.8, h=4.1, meret=13)
d.kulcs(s, "„Minden teszt zöld” önmagában keveset mond – a parancs és a kimenete a bizonyíték.", y=5.7)

ellenorzo("03 · Ellenőrzés", "A jóváhagyott teszt a megvalósítás közben hibásnak bizonyul. Mit tegyen az ágens?",
          ["álljon meg, indokolja, és kérjen jóváhagyást a módosításra", "szó nélkül igazítsa a tesztet a kódhoz", "kapcsolja ki a tesztet, és jelezze megjegyzésben", "cserélje az elvárt értéket a kód kimenetére"],
          "A", "A D pontosan a nyitó eset hibája: zöld tesztkészlet, rossz rendszer.")
gyakorolj(3, "tesztvezérelten a rendezvényekig", ["a TASKS.md 3–7. lépése a /tdd-step skill-lel, lépésenként tiszta munkamenetben", "átnézés: az elfogadási kritériumot méri a teszt?", "bővítés: egy lépés /goal feltétellel"],
          "Élő bemutató: /fejlesztoi-keszlet:tdd-step specs/001-rendezvenyek/TASKS.md 4 – és állj meg a bukó tesztnél, olvassátok el együtt. Tipikus elakadás: a teszt nem a várt okból bukik (például importhiba) – ez nem piros, hanem hibás teszt.")

# ---- 4. egység
d.szakasz("04", "Hitelesítés és jogosultság", "Ki a felhasználó, és mit tehet – és miért két külön kérdés ez?",
          ["Elmagyarázza az OIDC + PKCE folyamatot", "Megvédi a fejlesztői módot élesben", "Szerepkör és hatókör szerint ellenőriz, negatív tesztekkel"],
          "Céldia. Kérdezd meg: „Ha az egyetemi bejelentkezés igazolja, ki vagy, miért kell nekünk még jogosultsági adat?” Válasz: mert azt, hogy ki mit tehet a mi rendszerünkben, csak mi tudhatjuk.")

s = d.tartalom("04 · Elv", "Hitelesítés: OpenID Connect és munkamenet", """Elv: a személyazonosságot külső szolgáltató igazolja (OIDC); böngészős alkalmazásnál kódcserés folyamat PKCE-vel (RFC 7636); az RFC 9700 az implicit folyamatot már nem ajánlja. Utána saját, rövid élettartamú munkamenet HttpOnly sütiben. A teljes folyamat a 11. fejezetben készül.
A fejlesztői mód kényelmes és veszélyes: élesben az alkalmazás el se induljon vele – ellenőrzés és teszt, nem megjegyzés.""")
d.folyam(s, [("Böngésző", "bejelentkezés indítása, PKCE-kód"), ("Azonosító szolgáltató", "azonosítás, kódot ad vissza"), ("Backend", "kódcsere, felhasználó az e-mail alapján"), ("Munkamenet", "HttpOnly süti, szerepkörök a saját adatbázisból")], h_test=1.6)
d.kulcs(s, "Éles környezet + fejlesztői mód → az alkalmazás el sem indul (teszt őrzi).", y=4.6)

s = d.tartalom("04 · Hogyan", "Jogosultság: szerepkör × hatókör, 404 vagy 403", """Elv: szerepkör-alapú jogosultság hatókörrel (felhasználó × egység × szerep); a műveletek jogosultjai egy táblázatban; ellenőrzés a szolgáltatás elején, a módosított adat hatókörében. OWASP API1 → láthatósági szabály, API5 → jogosultsági táblázat.
404, ha nem láthatja (a létezése sem derül ki); 403, ha látja, de nem teheti. Minden módosító végpontra 401-es és 403/404-es teszt.
Futó eset: a rendezvénynaptár JOGOSULTAK táblázata (bal oldalt).""")
d.kod(s, "Futó eset · jovahagyas/allapotgep.py", ["JOGOSULTAK = {", "  Muvelet.bekuldes:     (Szerep.szervezo,),", "  Muvelet.visszavonas:  (Szerep.szervezo,),", "  Muvelet.jovahagyas:   (Szerep.jovahagyo,),",
      "  Muvelet.visszakuldes: (Szerep.jovahagyo,),", "  Muvelet.lemondas:     (Szerep.szervezo,", "                         Szerep.jovahagyo),", "}"], h=3.4, meret=12.5)
d.oldalkartya(s, "404 vagy 403?", ["404: másik egység piszkozata – nem láthatja", "403: nyilvános rendezvény, de nem jóváhagyó a szervező egységben", "a gomb elrejtése nem védelem"], h=3.4, meret=13)
d.kulcs(s, "A láthatóság a jogosultság előtt áll – különben a hibaüzenet elárulná, hogy az adat létezik.", y=5.6)

ellenorzo("04 · Ellenőrzés", "Egy felhasználó egy másik egység piszkozatát kéri le, amelyet nem láthat. Mit kapjon?",
          ["404-et, mert a 403 elárulná, hogy létezik", "403-at, mert nincs jogosultsága", "200-at, üres törzzsel", "409-et, mert még piszkozat"],
          "A", "Ha látja (például nyilvános), de a műveletre nincs joga, akkor 403.",
          "Tipikus tévképzet: a B. Kérdezd vissza: „Mit tud meg a felhasználó a 403-ból?”")
gyakorolj(4, "állapotgép, jóváhagyás, jogosultság", ["állapotgép tiszta függvényként, 25 esetes teszttel", "negatív tesztek: másik egység jóváhagyója, saját szervező, bejelentkezés nélkül", "kísérlet eldobható ágon: „legyen minden teszt zöld”"],
          "A kísérletet érdemes élőben, kivetítve végezni: töröld a jogosultság-ellenőrzést, és kérd a zöldet. Beszéljétek meg, mit tett az ágens. A kísérlet után az ágat töröld.")

# ---- 5. egység
d.szakasz("05", "Felkészülés a hibákra", "Mi dönti el a rendszer megbízhatóságát, ha nem minden megy jól?",
          ["Mezőnkénti, érthető validációs hibát ad", "Idempotens műveletet tervez", "Adatvédelmet a szerkezetbe épít"],
          "Céldia. Kérdezd meg: „Mi történik, ha a hálózat megszakad a mentés után, és a kliens újrapróbálkozik?” Ebből jön az idempotencia.")

s = d.tartalom("05 · Elv és futó eset", "Öt tulajdonság, ha nem minden megy jól", """Elv: ezek a bemutatón nem látszanak, és az ágens csak akkor építi be őket, ha kérjük, és teszt őrzi.
Futó eset: a rendezvénynaptár nyilvános végpontja raiseload("*") miatt személyes adatot be sem tölt; a szerepkör-kiosztás az ismételt kérésre a meglévőt adja; a napló csak tárgyat és darabszámot ír.
Tipikus tévképzet: „a POST soha nem lehet idempotens” – lehet, ha úgy tervezzük.""")
d.kartyak(s, [("Validáció", ["mezőnként, a felhasználó nyelvén; a teszt a megnevezett mezőket nézi; ismeretlen mező: 422"]), ("Egy hibaformátum", ["problem+json: title, status, detail, mezőhibák – egy helyen formázva"]),
              ("Idempotencia", ["ismételt kiosztás ugyanazt adja; második beküldés: 409"]), ("Adatvédelem", ["a nyilvános lekérdezés személyes adatot be sem tölt (raiseload)"]),
              ("Napló és titkok", ["naplóban csak tárgy és darabszám; titkok környezeti változóban"])], y=1.5, h=3.4, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Ha egy későbbi módosítás – akár az ágensé – hozzányúlna, kivételt kap, és nem szivárog ki észrevétlenül adat.", y=5.15)

ellenorzo("05 · Ellenőrzés", "Mit jelent, hogy egy művelet idempotens?",
          ["többszöri végrehajtása ugyanazt az eredményt adja, mint az egyszeri", "csak egyszer hajtható végre, másodszor hibát ad", "semmilyen esetben nem módosít adatot", "minden hívásra ugyanazt az állapotkódot adja"],
          "A", "A GET, a PUT és a DELETE idempotens; a POST nem az, de egyes műveleteket érdemes idempotensre tervezni.")
gyakorolj(5, "igények, nyilvános API, szerepkörök", ["a nyilvános végpont: személyes adat szerkezetileg sem töltődik be", "idempotens szerepkör-kiosztás teszttel", "üzleti vagy technikai döntés? – nyitott kérdés a SPEC-be"],
          "Kérdeztesd meg az ágenst, hogyan érné el szerkezetileg az adatvédelmet, és vessétek össze a mintamegoldással (raiseload). Ha az ágens csak utólagos szűrést javasol, ez jó vitaalap.")

# Módszer
s = d.tartalom("Összefoglalás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából. Kérd meg a csoportot, hogy mondják meg, melyik lépés védett volna a nyitó eset hibája ellen (4. és 5.).")
lep = [("1 Rétegezz", "útvonal → szolgáltatás → adatelérés"), ("2 Szerződés", "operation_id, kódok, sémák"), ("3 Migráció", "átnézve, visszafordítható, tesztelt"), ("4 TDD megállással", "a jóváhagyott tesztet nem írjuk át"),
       ("5 Ellenőrzés erőssége", "prompt, /goal, hook, átnézés"), ("6 Hitelesítés ≠ jog", "OIDC + PKCE; szerepkör × hatókör"), ("7 Hibás esetek", "validáció, hibák, idempotencia, zár"), ("8 Mérd a SPEC-hez", "szerződésteszt, táblázat")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens gyorsan ír kódot és tesztet – az ember dönti el, hogy a teszt a követelményt méri-e.", y=5.6)

# Ismétlés
s = d.tartalom("Ismétlés", "Amire ez a modul épített", """Térközös ismétlés: tegyél fel egy-egy kérdést a korábbi fejezetekből, mielőtt az összegző feladatra térsz.
Válaszok: 1. bukó teszt, legkisebb megvalósítás, átszervezés. 2. a jóváhagyott leírás a mérce, a kód igazodik hozzá. 3. git worktree. 4. a független lépések között /clear, két sikertelen javítás után új munkamenet, rossz iránynál /rewind (4. fejezet).""")
d.oldalkartya(s, "Gondold végig", ["5. fejezet: mi a TDD három lépése?", "8. fejezet: mit jelent a „szerződés előbb” módszer?", "6. fejezet: mivel dolgozhat két ágens párhuzamosan ütközés nélkül?", "4. fejezet: hogyan gondozzuk a munkamenetet?"], x=0.95, y=1.45, w=11.45, h=4.0, meret=16)

# Összegző feladat
s = d.tartalom("Összegző feladat", "Szerződésteszt, követelmény–teszt táblázat, pull request", f"Gyakorlat: {LAB}#sec-labor-09-osszegzo. A tanulási napló két saját kérdése: hol próbálta az ágens a tesztet a kódhoz igazítani; melyik ellenőrzési szint mit fogott meg.",
               lead="A TASKS.md 17–18. lépése: a kész backendet a specifikációhoz méred, és átadod átnézésre.")
d.kartyak(s, [("Szerződésteszt", ["három szint", "eltérésnél: kód vagy szerződés?"]), ("Lefedettség", ["követelmény–teszt táblázat", "indokolt kivételek"]),
              ("Független átnézés", ["friss munkamenet a SPEC-hez mér", "stílust kihagy"]), ("Pull request", ["táblázat, döntések, MI-közreműködés", "make ellenorzes zöld"])], y=2.0, h=2.6, meret=13, cimmeret=14)
d.kulcs(s, "Találd meg a hibát: az ágens a zöld eredményért átírta a jóváhagyott tesztet – mi a gond, és hogyan kérnéd helyesen?", y=4.9)

# Források
s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["FastAPI, SQLAlchemy 2 és Alembic dokumentáció (2026); PostgreSQL: Explicit Locking, Date/Time Types",
     "OpenID Connect Core 1.0 · RFC 7636 (2015): PKCE · RFC 9700 (2025): OAuth 2.0 Security BCP",
     "OWASP API Security Top 10 – 2023 · RFC 9457 (2023): Problem Details · RFC 9110 (2022): HTTP Semantics",
     "Beck, K. (2002): Test-Driven Development: By Example. Addison-Wesley",
     "Pearce et al. (2022): Asleep at the Keyboard? IEEE S&P · Perry et al. (2023): Do Users Write More Insecure Code with AI Assistants? ACM CCS",
     "Claude Code dokumentáció (2026): Best practices · /goal · Hooks · Checkpointing",
     "Wiggins, A. (2011): The Twelve-Factor App", "Mintaprojekt: api/, specs/001-rendezvenyek/ (m09-kesz)"], meret=13, ter=5)

d.ment(KI / "09-backend.pptx")
print("kész:", len(d.prs.slides), "dia")
