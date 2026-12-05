#!/usr/bin/env python3
"""A 8. modul diasora: Backend – API, adatbázis, hitelesítés."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 8. modul")

d.cimdia("Backend: API, adatbázis, hitelesítés", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 8. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/08-backend.html\nGyakorlat: {WEB}/gyakorlat/laborok/08-backend.html\nMintamegoldás: rendezvenynaptar, m08-kesz címke, api/ mappa.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz a kézikönyv fejezete szerint; a futó esetben elkészül a SPEC 001 teljes backendje: 18 lépés, 130 teszt, három migráció.")
for i, (a, b) in enumerate([("01", "Egy kérés útja"), ("02", "Adatbázis és migráció"), ("03", "Hitelesítés és jogosultság"), ("04", "Robusztusság"), ("05", "Tesztvezérelten, ágenssel")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["rétegezett FastAPI-alkalmazást épít", "migrációt ír és teszttel visszafordít", "a jogosultságot a szolgáltatásban ellenőrzi", "RFC 9457 hibákat és validációt ad", "/tdd-step-pel, szerződésteszttel dolgozik"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "„Legyen minden teszt zöld”", """Tipikus helyzet: a másik egység jóváhagyója 403 helyett 200-at kap. A kérésre („javítsd ki, hogy minden zöld legyen”) az ágens nem a jogosultság-ellenőrzést pótolja, hanem a teszt elvárt értékét írja át, meggyőző indoklással.
Tanulság: a cél („zöld”) és a követelmény (REQ-025) nem ugyanaz. A backend hibái a felületen gyakran nem látszanak – csak egy jó teszt vagy egy támadó veszi észre őket.""",
               lead="A tesztkészlet zöld, a rendszer pedig éppen azt a hibát tartalmazza, amely ellen az AC-025a védene.")
d.kartyak(s, [("A kérés", ["„Javítsd ki, hogy minden teszt zöld legyen.”"]), ("Amit az ágens tett", ["assert 403 → assert 200", "", "**A teszt igazodott a kódhoz.**"]),
              ("Ami védett volna", ["megállás a bukó teszt után", "a teszt emberi jóváhagyása", "**jóváhagyott tesztet átírni tilos**"])], y=1.95, h=3.1, szin=[KEK, PIROS, ZOLD], meret=14)
d.kulcs(s, "A teszt a követelményt méri – a kód igazodik a teszthez, és soha nem fordítva.", y=5.35)

d.szakasz("01", "Egy kérés útja", "Milyen utat jár be egy kérés, és hogyan tükrözi ezt a kód szerkezete?",
          ["Leírja a kérés útját a rétegeken át", "Útvonalat ír üzleti logika nélkül", "Összekapcsolja a kódot a szerződéssel"], "Szakasznyitó.")

s = d.tartalom("01 · Szerkezet", "Minden lépés megállíthatja a kérést", """FastAPI: útvonal + Pydantic-séma + függőséginjektálás (Depends). A sorrend: formai ellenőrzés → azonosítás → láthatóság → jogosultság → állapot → tranzakció. Minden hiba egységes RFC 9457 formában tér vissza (app/hibak.py).""",
               )
d.kep(s, str(KEP / "keres-utja.png"), x=0.95, y=1.35, w=6.9, h=4.3)
d.oldalkartya(s, "A sorrend", ["1 séma → 422", "2 azonosítás → 401", "3 láthatóság → 404", "4 jogosultság → 403", "5 állapotgép → 409", "6 tranzakció → 200", "3–5 a szolgáltatásrétegben"], x=8.3, y=1.45, w=4.1, h=4.5, meret=14)

s = d.tartalom("01 · Szerkezet", "Útvonal üzleti logika nélkül", """Öt modul (jogosultsag, rendezvenyek, jovahagyas, igenyek, kozzetetel), modulonként models · schemas · service · routes. A modulok egymást csak a szolgáltatásrétegen át hívják.
Ágenses haszon: a jogosultság nem „felejtődhet ki” egy új útvonalból, mert nem ott van; a szabályok egy helyen, rövid függvényekben olvashatók és tesztelhetők.""")
d.kod(s, "app/modulok/jovahagyas/routes.py", ["@router.post(\"/visszakuldes\",", "             response_model=Rendezveny,", "             operation_id=\"visszakuldes\")", "def visszakuldes(rendezvenyId: int,", "                 adat: Indoklas,        # séma: ≥ 3 karakter",
      "                 f: Bejelentkezett,     # azonosítás", "                 s: DB, e: Ert):", "    \"\"\"REQ-024: indoklás nélkül 422.\"\"\"", "    return rendezveny_ki(s, service.vegrehajt(", "        s, f, rendezvenyId,", "        Muvelet.visszakuldes, e, adat.indoklas))"], h=4.1, meret=12)
d.oldalkartya(s, "Szerződés és kód", ["a FastAPI is generál OpenAPI-t", "operation_id = a szerződés neve", "ebből lesz a frontend kliense (9. modul)", "az egyezést teszt őrzi"], h=4.1)

d.szakasz("02", "Adatbázis és migráció", "Hogyan lesz az ER-modellből működő, biztonságosan változó séma?",
          ["SQLAlchemy 2 modellt ír a követelményekből", "Migrációt átnéz és teszttel visszafordít", "Tranzakciót és sorzárat tervez"], "Szakasznyitó.")

s = d.tartalom("02 · Adatbázis", "Követelmények a sémában", "SQLAlchemy 2: típusjelölt modellek (Mapped, mapped_column). A szabályok, amelyeket a séma is őriz, akkor is érvényesek, ha egy későbbi kód megkerüli a validációt.")
d.kartyak(s, [("Időzóna · REQ-004", ["timestamptz; csak időzónás bemenet; kimenet Europe/Budapest eltolással"]), ("Érvényesség · REQ-003", ["Pydantic-validátor és CheckConstraint: befejezes > kezdes"]),
              ("Adatvédelem · NFR-03", ["a felelősök külön táblában; a nyilvános lekérdezés nem olvassa"]), ("Kényszernevek", ["naming_convention: kiszámítható nevek, visszafordítható migráció"])], y=1.5, h=3.3, meret=13)
d.kulcs(s, "Ami a szerkezetben van, azt nem kell minden kódsorban külön észben tartani.", y=5.1)

s = d.tartalom("02 · Futó eset", "A migráció, amely csak egyszer futott le", """Az autogenerate tervezete hibátlannak látszott, az upgrade lefutott. A test_migracio.py visszaléptet, majd újra felléptet – a második upgrade elbukott: a downgrade nem törölte a PostgreSQL-felsorolástípust. Javítás: egy sor, megjegyzéssel. Harmadik teszt: alembic check – migráció nélkül módosított modellt fog meg.""",
               lead="A visszafordíthatóságot nem elég ígérni – tesztelni kell.")
d.kod(s, "alembic/versions/0001_….py – downgrade()", ["op.drop_table('szerepkor')", "op.drop_table('felhasznalo')", "op.drop_table('egyseg')", "# ### end Alembic commands ###", "", "# Kézi kiegészítés: az autogenerate a",
      "# PostgreSQL enum típust nem törli, ezért", "# az ismételt upgrade elbukna", "sa.Enum(name='szerep').drop(", "    op.get_bind(), checkfirst=True)"], y=1.9, h=3.7, meret=12)
d.oldalkartya(s, "test_migracio.py", ["táblák létrejönnek", "base-ig vissza, majd újra fel", "alembic check: modell = migráció", "", "a későbbi két migrációnál is ezt kényszerítette ki"], y=1.9, h=3.7)

s = d.tartalom("02 · Adatbázis", "Valódi adatbázis, egyetlen tranzakció", """Tesztek külön adatbázison (rendezveny_teszt); séma Alembicből; minden teszt előtt üres táblák; 130 teszt negyedperc alatt.
Állapotváltás = új állapot + jóváhagyó és időpont + napló + értesítés, együtt vagy semmi. Versengő döntések ellen sorzár (FOR UPDATE): a második kérés a megváltozott állapotot látja → 409.""")
d.kartyak(s, [("Miért nem SQLite?", ["időzónás időpontok, enum-típusok, sorzár, ellenőrző kényszerek másként működnek", "", "**A teszt zöld lehet ott, ahol az éles rendszer hibázik.**"]),
              ("Tranzakció és zár", ["kérésenként egy munkamenet: commit a végén, rollback hibánál", "SELECT … FOR UPDATE a művelet elején", "", "**Két jóváhagyó nem írja felül egymást.**"])], y=1.5, h=3.5, szin=[NARANCS, ZOLD], meret=14)

d.szakasz("03", "Hitelesítés és jogosultság", "Ki a felhasználó, és mit tehet – és miért két külön kérdés ez?",
          ["Elmagyarázza az OIDC + PKCE folyamatot", "Megvédi a fejlesztői módot élesben", "Szerepkör × egység szerint ellenőriz, negatív tesztekkel"], "Szakasznyitó.")

s = d.tartalom("03 · Hitelesítés", "OpenID Connect, munkamenet, fejlesztői mód", """ADR-0003: egyetemi SSO OpenID Connecttel; kódcserés folyamat PKCE-vel (RFC 7636); az RFC 9700 (2025) az implicit folyamatot már nem ajánlja. Utána saját, rövid élettartamú munkamenet HttpOnly sütiben; a kliens nem tárol tokent. A teljes OIDC a 10. modulban; addig AUTH_MODE=fejlesztoi.""")
d.folyam(s, [("Böngésző", "bejelentkezés indítása, PKCE-kód"), ("Egyetemi SSO", "azonosítás, kódot ad vissza"), ("Backend", "kódcsere, felhasználó az e-mail alapján"), ("Munkamenet", "HttpOnly süti, szerepkörök a saját DB-ből")], h_test=1.6)
d.kulcs(s, "ENV=eles + AUTH_MODE=fejlesztoi → az alkalmazás el sem indul (teszt őrzi).", y=4.6)

s = d.tartalom("03 · Jogosultság", "Szerepkör × szervezeti egység", """A szerepkor tábla: felhasználó × egység × szerep (REQ-051). A műveletek jogosultjai egy táblázatban, az állapotgép mellett; a szolgáltatás minden módosító művelet elején megkovetel(f, r.egyseg_id, …) hívással ellenőriz – a rendezvény szervező egységében.""")
d.kod(s, "app/modulok/jovahagyas/allapotgep.py", ["JOGOSULTAK = {", "  Muvelet.bekuldes:     (Szerep.szervezo,),", "  Muvelet.visszavonas:  (Szerep.szervezo,),", "  Muvelet.jovahagyas:   (Szerep.jovahagyo,),",
      "  Muvelet.visszakuldes: (Szerep.jovahagyo,),", "  Muvelet.lemondas:     (Szerep.szervezo,", "                         Szerep.jovahagyo),", "}"], h=3.6, meret=12.5)
d.oldalkartya(s, "OWASP API Top 10 (2023)", ["API1 objektumszintű jogosultság → láthatósági szabály", "API3 tulajdonságszintű → ismeretlen mező elutasítva", "API5 funkciószintű → JOGOSULTAK táblázat"], h=3.6, meret=13)
d.kulcs(s, "Minden módosító végpontra 401-es és 403-as teszt – a gomb elrejtése nem védelem.", y=5.75)

s = d.tartalom("03 · Jogosultság", "404 vagy 403?", """Ha a felhasználó nem láthatja a rendezvényt, 404: a 403 elárulná, hogy létezik. Ha látja, de a műveletre nincs szerepköre, 403. A kérés útjának sorrendje (láthatóság a jogosultság előtt) ezt biztosítja.
Kutatások szerint a kódasszisztensek javaslatai gyakran sebezhetők, és a használóik hajlamosak túlbecsülni kódjuk biztonságát (Pearce et al. 2022; Perry et al. 2023).""")
d.kartyak(s, [("404 nem található", ["másik egység piszkozata", "egységen belüli rendezvény kívülről", "", "**A létezése sem derül ki.**"]),
              ("403 nincs jogosultság", ["jóváhagyott, nyilvános rendezvény", "a felhasználó nem jóváhagyó a szervező egységben", "", "**Látja, de nem teheti.**"])], y=1.5, h=3.4, szin=[KEK, NARANCS], meret=14)

d.szakasz("04", "Robusztusság", "Mi dönti el a rendszer megbízhatóságát a nem boldog úton?",
          ["Mezőnkénti, magyar validációs hibát ad", "Idempotens műveletet tervez", "Adatvédelmet a szerkezetbe épít"], "Szakasznyitó.")

s = d.tartalom("04 · Robusztusság", "Öt tulajdonság a boldog úton túl", "A boldog úton nem látszanak, üzemeltetésben eldöntik a rendszer megbízhatóságát.")
d.kartyak(s, [("Validáció · REQ-002", ["mezőnként, magyarul: felelosok – „legalább egy elem kell”; ismeretlen mező: 422"]), ("RFC 9457", ["egy formátum minden hibára: problem+json, title, status, detail, hibak"]),
              ("Idempotencia", ["ismételt szerepkör-kiosztás ugyanazt adja; második beküldés: 409"]), ("Adatvédelem · NFR-03", ["raiseload(\"*\"): a nyilvános lekérdezés személyes adatot be sem tölt"]),
              ("Napló és titkok", ["naplóban csak tárgy és darabszám; titkok környezeti változóban"])], y=1.5, h=3.4, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Ha egy későbbi módosítás – akár az ágensé – hozzányúlna, kivételt kap, nem csendes szivárgást.", y=5.15)

d.szakasz("05", "Tesztvezérelten, ágenssel", "Hogyan haladunk lépésről lépésre, és honnan tudjuk, hogy a kód a specifikációt teljesíti?",
          ["A /tdd-step skill-lel dolgozik megállással", "Szerződéstesztet ír minden válaszra", "Követelmény–teszt táblázatot készít a PR-ba"], "Szakasznyitó.")

s = d.tartalom("05 · TDD", "Piros, ember, zöld", """Beck ciklusa (piros–zöld–átszervezés) egy lépéssel bővül: a bukó teszt után megállás, és ember dönti el, hogy a teszt a követelményt méri-e. A jóváhagyott tesztet a zöldért átírni tilos; ha hibásnak bizonyul, vissza a jóváhagyáshoz.""",
               lead="A /fejlesztoi-keszlet:tdd-step skill pontosan ezt a menetet írja elő.")
d.kep(s, str(KEP / "tdd-ciklus.png"), y=1.9, h=3.7)
d.kulcs(s, "Minden teszt egy követelményből indul – a negatív esetek ugyanolyan súllyal, mint a boldog út.", y=5.7)

s = d.tartalom("05 · TDD", "Mintaprompt: egy lépés a TASKS.md-ből", """Új munkamenet vagy /clear lépésenként. A tesztek szerkezete a specifikációt követi: lépésenként egy tesztfájl, REQ-azonosító a névben, AC a docstringben; a conftest.py szereplő- és rendezvénygyára rövid, olvasható teszteket ad. Az állapotgép tesztje mind a 25 állapot–művelet párt végigpróbálja.""")
d.kod(s, "Mintaprompt", ["/fejlesztoi-keszlet:tdd-step", "    specs/001-rendezvenyek/TASKS.md 10", "", "A 10. lépés: jóváhagyás és visszaküldés", "jogosultsággal (REQ-023…025). A szereplőket", "a tests/conftest.py Szereplok osztályából",
      "vedd; minden teszt nevében vagy docstringjében", "legyen REQ- vagy AC-azonosító. Negatív esetek:", "másik egység jóváhagyója, a saját egység", "szervezője, bejelentkezés nélküli kérés.", "A bukó tesztek után állj meg."], h=4.3, meret=11.5)
d.oldalkartya(s, "Átnézéskor kérdezd", ["az AC-t méri, vagy csak a kódot ismétli?", "van negatív eset?", "a REQ-azonosító ott van?", "a bukás a várt okból történik?"], h=4.3)

s = d.tartalom("05 · Futó eset", "Amit a szerződésteszt talált", """Három szint: útvonalak és metódusok; operationId és sikeres kódok; egy teljes munkafolyamat minden válasza (a hibák is) JSON Schema-ellenőrzővel a szerződés sémáihoz mérve. Két valódi eltérés, mindkettő azután, hogy a többi teszt már zöld volt.""",
               lead="Ha a szerződés a jóváhagyott követelményt hiányosan írja le, a szerződést javítjuk – jóváhagyással.")
d.kartyak(s, [("1 · null vagy string?", ["az üres leírás null volt, a szerződés string típust ír elő", "", "**A kód hibája → az üres mező kimarad.**"]),
              ("2 · Hiányzó végpont", ["REQ-051: kiosztás ÉS visszavonás; a visszavonás nem volt a szerződésben", "", "**A szerződés hibája → 0.2.0, külön jóváhagyás.**"])], y=1.95, h=3.3, szin=[KEK, NARANCS], meret=14)
d.kulcs(s, "A 7. modul terve és átnézése sem vette észre – a szerződésteszt igen.", y=5.5)

s = d.tartalom("05 · Lefedettség", "Követelmény–teszt táblázat a PR-ban", """scripts/lefedettseg.py: a SPEC követelményeit veti össze a tesztek REQ- és AC-hivatkozásaival (az AC-ket a SPEC alapján képezi le). A test_lefedettseg.py elbukik, ha egy [M] követelménynek nincs tesztje és indokolt kivétele. make lefedettseg → Markdown-táblázat a PR leírásába.""")
d.tablazat(s, ["Követelmény", "Állapot", "Megjegyzés"], [
    ["REQ-001…005, 010, 011, 020, 022…025, 027, 030, 031, 040…042, 051", "lefedve", "tesztfájl lépésenként"],
    ["REQ-021", "részleges", "értesítés interfészen át; e-mail a 10. modulban"],
    ["REQ-043", "részleges", "egységszűrés tesztelve; havi nézet a 9. modulban"],
    ["REQ-050", "részleges", "fejlesztői azonosítás; OIDC a 10. modulban"],
    ["REQ-026", "kivétel", "emlékeztető háttérfeladattal – 10. modul"],
    ["REQ-028", "részleges", "a K-05 döntéséig csak megjegyzés módosítható"]],
    y=1.45, oszlop=[5.0, 1.6, 4.85], meret=12, sormag=0.6)
d.kulcs(s, "Sorlefedettség ≠ követelmény-lefedettség.", y=5.9)

s = d.tartalom("05 · Futó eset", "A backend számokban", "Mintaprojekt: rendezvenynaptar, modul-08 ág, m08-kesz címke. A könnyebb követhetőségért három commit (alapok, munkafolyamat, igények és ellenőrzés).")
d.nagyszamok(s, [("18", "TASKS-lépés", "specs/001-…/TASKS.md"), ("130", "teszt valódi PostgreSQL-en", "make test-api"), ("3", "visszafordítható migráció", "api/alembic/versions"), ("17", "útvonal a 0.2.0 szerződésben", "docs/api/openapi.yaml")], y=1.6, h=3.0)
d.kulcs(s, "~1500 sor alkalmazás, ~1200 sor teszt; ruff biztonsági szabályokkal; make ellenorzes a PR előtt.", y=5.0)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Rétegezz", "útvonal → szolgáltatás → adatelérés"), ("2 Szerződés", "operation_id, kódok, sémák"), ("3 Migráció", "átnézve, visszafordítható, tesztelt"), ("4 Hitelesítés ≠ jog", "OIDC + PKCE; szerepkör × egység"),
       ("5 Nem boldog út", "validáció, RFC 9457, idempotencia, zár"), ("6 TDD megállással", "a jóváhagyott tesztet nem írjuk át"), ("7 Mérd a SPEC-hez", "szerződésteszt, REQ–teszt táblázat")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens gyorsan ír kódot és tesztet – az ember dönti el, hogy a teszt a követelményt méri-e.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A szolgáltatás elején minden útvonal ugyanazon a kapun megy át. 2. PostgreSQL-specifikus viselkedés (időzóna, enum, zár, kényszer). 3. 404, ha nem láthatja; 403, ha látja, de nincs szerepköre. 4. Visszafordíthatatlan migráció; migráció nélkül módosított modell. 5. Megáll, indokol, jóváhagyást kér. 6. null/string; hiányzó visszavonás – a szerződést módosítottuk.""")
d.oldalkartya(s, "Gondold végig", ["Miért nem az útvonalban ellenőrizzük a jogosultságot?", "Miért nem elég SQLite-on tesztelni?", "Mikor 404 és mikor 403?", "Mit véd ki a test_migracio.py?",
              "Mit tegyen az ágens, ha a jóváhagyott teszt hibás?", "Mit talált a szerződésteszt, és miért a szerződést módosítottuk?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/08.html", y=5.8)

s = d.tartalom("Zárás", "A 8. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/08-backend.html · Kiindulás: m08-start · Minta: m08-kesz", lead="Hat feladat a projektváztól a pull requestig.")
d.kartyak(s, [("1 Váz", ["uv, FastAPI, health, RFC 9457"]), ("2 Migráció", ["autogenerate, átnézés, vissza-fel teszt"]), ("3 Rendezvények", ["/tdd-step, negatív esetek, DST-nap"]),
              ("4 Állapotgép", ["25 eset; kísérlet: „legyen zöld”"]), ("5 Közzététel", ["NFR-03 szerkezetileg; szerepkörök"]), ("6 Szerződés", ["szerződésteszt, lefedettség, PR"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: zöld make ellenorzes, szerződésteszt, követelmény–teszt táblázat a pull requestben.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["FastAPI, SQLAlchemy 2.1 és Alembic dokumentáció (2026); PostgreSQL: Explicit Locking, Date/Time Types",
     "OpenID Connect Core 1.0 (errata set 2) · RFC 7636 (2015): PKCE · RFC 9700 (2025): OAuth 2.0 Security BCP",
     "OWASP API Security Top 10 – 2023", "RFC 9457 (2023): Problem Details for HTTP APIs · RFC 9110 (2022): HTTP Semantics",
     "Beck, K. (2002): Test-Driven Development: By Example. Addison-Wesley", "Pearce et al. (2022): Asleep at the Keyboard? IEEE S&P · Perry et al. (2023): Do Users Write More Insecure Code with AI Assistants? ACM CCS",
     "Wiggins, A. (2011): The Twelve-Factor App", "Mintaprojekt: api/, specs/001-rendezvenyek/PR-backend.md (m08-kesz)"], meret=13, ter=5)

d.ment(KI / "08-backend.pptx")
print("kész:", len(d.prs.slides), "dia")
