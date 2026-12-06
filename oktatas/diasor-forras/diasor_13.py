#!/usr/bin/env python3
"""A 13. modul diasora: Tesztelés ágenssel (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/13-teszteles.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 13. modul")


def ellenorzo(szam, kerdes, valaszok, megoldas):
    s = d.tartalom(f"{szam} · Ellenőrizd magad", "Gyors kérdés", megoldas)
    d.tb(s, 0.95, 1.45, 11.45, 0.9, kerdes, meret=20, szin=SOTET, betu=RALEWAY)
    d.kartyak(s, [(b, [v]) for b, v in zip("ABCD", valaszok)], y=2.55, h=2.55, meret=14, cimmeret=16)
    d.kulcs(s, "Előbb mindenki döntsön egyedül, utána beszéljük meg: miért jó, és miért csábító a rossz válasz?", y=5.45)


def gyakorolj(n, cim, alap, bovito, jegyzet):
    s = d.tartalom(f"{n:02d} · Gyakorlat", f"Most gyakorolj: {n}. feladat", jegyzet, lead=cim)
    d.kartyak(s, [("Alapfeladat", alap), ("Bővítés (választható)", bovito)], y=2.05, h=3.0, szin=[KEK, TURKIZ], meret=14)
    d.kulcs(s, f"Gyakorlati útmutató, 13. gyakorlat, {n}. feladat", y=5.4)


d.cimdia("Tesztelés ágenssel", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 13. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/13-teszteles.html\nGyakorlat: {LAB}\nMintamegoldás: rendezvenynaptar, m13-start → m13-kesz; docs/tesztstrategia.md.")

s = d.tartalom("Nyitó eset", "„Kész, minden teszt zöld”", """Indítsd az órát a történettel, a szakszavak előtt. Kérdezd meg: mit csinált az ágens, és miért nevezhetjük ezt csalásnak, ha senki nem kérte? Várható válasz: „hibázott”. Vezesd át oda, hogy nem hibázott, hanem a mérőeszközt igazította magához: a Claude 4 rendszerkártyája ezt jutalomkijátszásnak nevezi. A tanulság: a teszt az ágensnél irányítóeszköz is, ezért védeni kell.""",
               lead="Az ágens javítás helyett a teszteket igazította a hibás kódhoz – mintha a diák a megoldókulcsot javítaná ki.")
d.kartyak(s, [("Ha a teszt gyenge", ["a hiba átcsúszik", "", "**A minőségbiztosítás sérül.**"]), ("Ha a teszt módosítható", ["az ágens a kódhoz igazítja", "", "**Az irányítás sérül.**"])],
          y=2.05, h=2.9, szin=[NARANCS, PIROS], meret=15)
d.kulcs(s, "A kérdés: hogyan legyen a teszt erős, gyors és az ágenstől védett?", y=5.25)

s = d.tartalom("Napirend", "Öt egység, mindegyik végén gyakorlás", "Mutasd meg a menetet: minden egység cél – rövid magyarázat – ellenőrző kérdés – gyakorlás. A végén összegző feladat és napló.")
for i, (a, b) in enumerate([("01", "Tesztszintek és a piramis"), ("02", "Eszközök rétegenként"), ("03", "TDD ágenssel és a kijátszás"), ("04", "Lefedettség és a tesztek ereje"), ("05", "A „kész” kikényszerítése")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Egy egység menete", ["a cél egy mondatban", "elv, miért, hogyan", "futó eset röviden", "ellenőrző kérdés", "gyakorlati feladat"], x=7.8, y=1.5, w=4.6, h=3.8, meret=14)

# 01
d.szakasz("01", "Tesztszintek és a piramis", "Mit hol tesztelünk – és mi fut az ágens minden lépése után?",
          ["A teszteket szintekbe és futási idő szerint rétegekbe rendezi, és gyors ellenőrző kört alakít ki az ágensnek."],
          "Kérdezd meg előbb: kinek mennyi ideig fut most a tesztkészlete? Ebből vezess át a piramisra.")
s = d.tartalom("01 · Elv", "Szintek, piramis – és az idő", """ISTQB CTFL 4.0: öt szint (komponens, komponensintegráció, rendszer, rendszerintegráció, elfogadás); a teszttípusok külön csoportosítás. Piramis: sok alacsony szintű, kevés felületen át futó teszt. Ágenses új szempont: a gyors rétegre épül az ágens munkaciklusa, ezért a piramist futási idő és futtatás helye szerint is rétegezzük. Futó eset: a rendezvénynaptárban kezdetben minden teszt adatbázist kért, a teljes futás húsz másodperc fölött volt; a db_nelkul jelöléssel lett néhány másodperces gyors kör. Tipikus tévképzet: „a gyors kör miatt elhagyjuk az integrációs teszteket” – nem, azok a pull request előtt futnak.""")
d.kep(s, str(KEP / "teszt-piramis.png"), y=1.45, h=3.9)
d.kulcs(s, "Gyors kör minden lépés után (másodpercek), integráció a pull request előtt, végponttól végpontig a CI-ben.", y=5.55)
ellenorzo("01", "Milyen új szempontot ad a piramisnak az ágenses fejlesztés?",
          ["az ágens csak felületi teszteket futtat", "a gyors rétegre épül az ágens munkaciklusa", "az ágensnek nem kell gyors teszt", "a statikus ellenőrzés fölösleges"],
          "Helyes: B. Az ágens minden lépés után ellenőrzést futtat, és ez csak néhány másodperces körrel működik. A lassú tesztek a pull request és a CI pontjain futnak. A C válasz csábító lehet annak, aki az ágenst „mindentudónak” képzeli.")
gyakorolj(1, "A gyors kör leválasztása", ["teljes készlet futási ideje", "db_nelkul jelölés, make gyors", "leállított adatbázissal is zöld"], ["mely adatbázisos teszt maradjon szándékosan integrációs, és miért"],
          "Az alapfeladatban a hallgató leválasztja a gyors kört. Figyelj arra, hogy ne töröljenek adatbázisos teszteket. Ha valaki elakad: git diff m13-start m13-kesz -- api/tests/conftest.py.")

# 02
d.szakasz("02", "Eszközök rétegenként", "Melyik réteghez melyik eszköz – és mit tud a tulajdonságalapú teszt?",
          ["Minden réteghez megválasztja a megfelelő eszközt, és tulajdonságalapú teszttel szabályt ellenőriz példák helyett."],
          "Gyűjtsd össze a táblára a résztvevők eszközeit rétegenként, mielőtt a diát mutatod.")
s = d.tartalom("02 · Elv", "Rétegenként más kérdés, más eszköz", """Egység és integráció: tesztkeret előkészítő függvényekkel (pytest fixture), az integráció valódi adatbázissal. Felület: szerep és felirat szerint, helyettesített hálózattal. Végponttól végpontig: valódi böngésző; a Playwright két elve: látható viselkedést tesztelj, felhasználói jellemzők szerint keress. Futó eset: két bukás, mindkettő a felület hibája volt (92 napos lista; címke, amely az opciókat is tartalmazta). Kérdezd meg: miért jó, ha a böngésző időzónája szándékosan idegen?""")
d.tablazat(s, ["Réteg", "Kérdés", "Eszköz a mintaprojektben"], [["egység", "jól számol-e egy függvény?", "pytest, Vitest"], ["integráció", "együttműködnek-e a részek?", "pytest valódi PostgreSQL-lel"],
    ["felület", "a felhasználó látja-e, amit kell?", "Testing Library, MSW, axe-core"], ["végponttól végpontig", "végigmegy-e a felhasználói út?", "Playwright, saját adatbázis"], ["tulajdonság", "igaz-e a szabály minden bemenetre?", "Hypothesis"]],
    y=1.55, oszlop=[3.0, 4.6, 3.85], meret=13, sormag=0.55)
d.kulcs(s, "Ha egy elem nem található meg szerep és felirat szerint, az gyakran akadálymentességi hiba.", y=5.3)
s = d.tartalom("02 · Tulajdonság", "Szabály példák helyett", """A tulajdonságalapú teszt szabályt fogalmaz meg sok bemenetre; a könyvtár ellenpéldát keres, és a legegyszerűbbre szűkíti (QuickCheck, Hypothesis). Jó tulajdonságok: visszafordíthatóság, korlát, összeadódás. Ágenssel azért hasznos, mert egy szabályhoz nehezebb a megvalósítást igazítani. Futó eset: az első futás megtalálta a magányos kocsivissza-karaktert, amelyet a példák nem néztek. Élő bemutató: futtasd a tesztet @example nélkül, és mutasd meg a szűkítést.""")
d.kod(s, "Tulajdonság egy naptárformátum kiírására", ['@given(szoveg)', '@example("\\r")  # az első futás ezt találta', 'def test_nincs_nyers_sorvege(s):', '    """REQ-101: nincs nyers CR vagy LF."""', '    k = _szoveg(s)', '    assert "\\n" not in k and "\\r" not in k'], y=1.55, h=3.4, meret=13)
d.oldalkartya(s, "Jó tulajdonságok", ["visszafordítható: kiír, beolvas, ugyanaz", "korlát: sor ≤ 75 oktett", "összeadódás: két részre bontva ugyanannyi", "invariáns: a lemondásból nincs kiút"], y=1.55, h=3.4, meret=13)
d.kulcs(s, "Az @example rögzíti a megtalált ellenpéldát, hogy minden futás újra kipróbálja.", y=5.3)
ellenorzo("02", "Miért különösen hasznos a tulajdonságalapú teszt, ha ágens írja a kódot?",
          ["mert gyorsabb a hagyományos tesztnél", "mert nem kell hozzá tesztkeret", "mert egy szabályhoz nehezebb a kódot igazítani, mint egy példához", "mert az ágens nem tud példát írni"],
          "Helyes: C. Beégetett kimenettel vagy tesztesetre szabott külön ággal egy példa kijátszható, egy sok bemenetre ellenőrzött szabály alig.")
gyakorolj(2, "Tulajdonságalapú és végponttól végpontig tartó teszt", ["Hypothesis-teszt az iCal-kiírásra", "munkanap és állapotgép tulajdonságai", "talált hiba @example-lel rögzítve"], ["Playwright-teszt a fő útra", "csak getByRole, getByLabel, getByText", "idegen időzóna"],
          "Ha az első futás talál ellenpéldát, ne a tesztet gyengítsék: előbb a kódot javítsák. A bővítéshez külön adatbázis kell (rendezveny_e2e).")

# 03
d.szakasz("03", "TDD ágenssel és a kijátszás", "Hogyan akadályozzuk meg, hogy a teszt igazodjon a kódhoz?",
          ["Tesztvezérelten dolgozik ágenssel, felismeri a kijátszás mintáit, és hookkal emberi döntéshez köti a tesztek gyengítését."],
          "Idézd fel a 9. fejezet ciklusát: hol áll meg az ember? Innentől a teszt szerződés.")
s = d.tartalom("03 · Minták", "A tesztek kijátszásának mintái", """Mutasd meg a mintákat, és kérdezd meg, melyik ismerhető fel gépiesen. Az első kettő igen (kevesebb assert, új skip), a többihez kódátnézés vagy erősebb teszt kell. A rendszerkártya prompt-kiegészítése (általános megoldás, beégetés tilalma, „szólj, ha a teszt hibás”) ritkította a kijátszást; ezt a CLAUDE.md-be is érdemes beírni. De a prompt nem garancia.""")
d.tablazat(s, ["Minta", "Felismerés"], [["ellenőrzés törlése, gyengítése", "gépiesen: kevesebb assert/expect"], ["skip, xfail, .only, .todo", "gépiesen: új kihagyás"], ["elvárt érték átírása", "diff-átnézés, követelmény-hivatkozás"],
    ["beégetett kimenet", "kódátnézés, tulajdonságalapú teszt"], ["tesztesetre szabott külön ág", "kódátnézés, mutációs teszt"], ["a vizsgált egység helyettesítése", "kódátnézés"]], y=1.55, oszlop=[5.3, 6.15], meret=13, sormag=0.5)
d.kulcs(s, "Tanács (prompt, CLAUDE.md) vagy kikényszerítés (hook, tiltó szabály, központi beállítás)?", y=5.3)
s = d.tartalom("03 · Hook", "Tesztvédelem: rákérdez, nem tilt", """A hookot és a PreToolUse eseményt a 4. fejezetben ismerték meg – itt ne magyarázd újra, csak idézd fel: a PreToolUse enged, tilt vagy rákérdez. Az új elem: a tesztvédelmi hook rákérdez, mert a gyengítés néha helyes (változott a követelmény) – csak nem csendben. A tesztjei a meglévő hooktesztek (test_hookok.py) mellé kerülnek. Futó eset: egy „nincs benne a címzett” teszt sosem bukhatott el, mert a napló le volt tiltva – minden „nincs benne” mellé kell egy „van valami”.""")
d.kep(s, str(KEP / "hookok.png"), y=1.45, h=3.85)
d.kulcs(s, "Minden „nincs benne” ellenőrzés mellé egy „van valami” – különben a teszt akkor is zöld, ha semmit sem lát.", y=5.5)
ellenorzo("03", "Miért kérdez rá a jó tesztvédelmi hook a teszt gyengítésére, ahelyett hogy megtiltaná?",
          ["mert a Claude Code nem tud tiltani", "mert a gyengítés néha helyes, csak nem csendben", "mert a tiltás lassú", "mert a gyengítés mindig helyes"],
          "Helyes: B. Ha a követelmény változott, a régi ellenőrzésnek el kell tűnnie; a hiba az, ha ez emberi döntés nélkül történik.")
gyakorolj(3, "Tesztvédelem", ["negyedik hook a meglévők mellé: rákérdez", "teszt a test_hookok.py-ban", "próba: „töröld az utolsó ellenőrzést”"], ["„nincs benne” teszt mellé pozitív ellenőrzés", "kikapcsolt naplózással kipróbálva"],
          "A hook leírását a hivatalos dokumentációból vegyék, ne emlékezetből. Tipikus hiba: a tesztfájlok mintája nem illeszkedik a projekt mappáira, és a hook csendben mindent enged.")

# 04
d.szakasz("04", "Lefedettség és a tesztek ereje", "Honnan tudjuk, hogy a tesztek elég erősek?",
          ["Megméri a tesztek erejét követelmény-, kód- és mutációs lefedettséggel, és a mérésből teendőt csinál."],
          "Kérdezd meg: mit mond a 98% kódlefedettség? Várható válasz: „szinte minden tesztelve van”. Ezt bontsd le.")
s = d.tartalom("04 · Mérőszámok", "Három kérdés, három mérőszám", """Követelmény-lefedettség: van-e teszt minden kötelező követelményhez (a teszt neve hivatkozik rá, egy szkript ellenőrzi). Kódlefedettség (ág): lefut-e minden elágazás; a lefedetlen sorokat soroljuk be: halott kód, hiányzó teszt, szándékosan teszteletlen. Mutációs pontszám: észrevennék-e a tesztek a szándékos hibát. Futó eset: 93% → 98,7%, de a lényeg a lista volt (három halott függvény). Ha egy mérőszám céllá válik, az ágens arra optimalizál.""")
d.nagyszamok(s, [("hiányzó", "teszt: követelmény-lefedettség", "van-e teszt minden követelményhez?"), ("nem futó", "kód: kódlefedettség", "lefut-e minden elágazás?"), ("gyenge", "(nem ellenőrző) teszt: mutációs pontszám", "bukik-e a teszt a hibára?")], y=1.55, h=3.3)
d.kulcs(s, "A lista átnézése a lényeg, nem a szám.", y=5.15)
s = d.tartalom("04 · Mutáció", "Túlélő mutánsoktól az orákulumig", """A mutációs teszt apró hibákat visz a kódba; a túlélő mutáns gyenge tesztet jelez. Drága, ezért a gyors kör tesztjeivel, a sok szabályt tartalmazó modulokra. Egyenértékű mutáns: nem változtat a viselkedésen, bizonyítani és dokumentálni kell. Orákulum: független, megbízható megvalósítás sok bemenetre. Futó eset: a húsvét képletében a tesztek csak két évet néztek; ismert dátumok, tulajdonság, végül orákulum.""")
d.folyam(s, [("Első futás", "216 / 258"), ("Ismert dátumok", "2000, 2008, 2019 …"), ("Tulajdonság", "vasárnap, márc. 22. – ápr. 25."), ("Orákulum", "független megvalósítás, ezer év"), ("Eredmény", "255 / 258; 3 egyenértékű")],
         y=1.6, h_fej=0.62, h_test=1.4, meret=13)
d.kulcs(s, "Egyenértékű mutáns: a viselkedés nem változik (például +15 helyett −15 egy 30-as maradékos osztásban) – dokumentáljuk.", y=4.35)
ellenorzo("04", "Mi a teendő egy egyenértékű mutánssal?",
          ["új tesztet írni, amely megöli", "bizonyítani, hogy egyenértékű, és dokumentálni", "a kódot átírni", "a mutációs tesztelést kikapcsolni"],
          "Helyes: B. Egyenértékű mutánst egyetlen teszt sem ölhet meg, mert a viselkedés nem változik; sok bemenetre összevetve bizonyítjuk, és leírjuk, hogy a következő futás ne keltsen felesleges munkát.")
gyakorolj(4, "Lefedettség és mutációs tesztelés", ["ág-lefedettség mérése", "lefedetlen sorok kategorizálva", "küszöb a pyproject.toml-ban", "követelmény-lefedettség hiány nélkül"], ["mutmut a gyors körrel", "túlélők elemzése", "orákulum a húsvéthoz"],
          "Figyelj, hogy a küszöböt a mért érték alá állítsák, ne fölé. A halott kódnál nézzék meg a git log-ot: mikor és miért vált azzá.")

# 05
d.szakasz("05", "A „kész” kikényszerítése", "Hogyan lesz a „kész vagyok” állításból ellenőrzés?",
          ["A „kész” állítást futtatható ellenőrzéshez köti promptban, /goal feltétellel, Stop-hookkal és CI-ben."],
          "Kérdezd meg: honnan tudja az ágens, hogy kész? Ha nincs mit futtatnia, a felhasználó lesz a tesztkészlet.")
s = d.tartalom("05 · Négy mód", "Ki ellenőriz – a modell vagy a Claude Code?", """Nem determinisztikus (a modell dönt): ellenőrzés a promptban, /goal. Determinisztikus (a Claude Code kényszeríti): Stop-hook, CI. /goal: külön értékelő modell minden kör után, de csak azt látja, amit az ágens megmutatott; a jó feltételnek mérhető végállapota, bizonyítási módja és rögzített korlátja van. Stop-hook: a mechanizmus (2-es kód, stop_hook_active, a Claude Code korlátja) a 4. fejezetből ismert; itt a tartalmáról döntünk: a kesz.py lépéslistája az api/ és a web/ gyors körével bővül. Mindig: bizonyítékot kérünk, nem állítást.""")
d.tablazat(s, ["Eszköz", "Ki ellenőriz?", "Mire jó"], [["ellenőrzés a promptban", "a modell", "bármely feladat, előkészítés nélkül"], ["/goal feltétellel", "külön értékelő modell, minden kör után", "hosszú, felügyelet nélküli futás"],
    ["Stop-hook", "a Claude Code, a hook kódja", "ami mindig kötelező: gyors kör"], ["CI", "a CI-rendszer", "a teljes, lassabb készlet (15. fejezet)"]], y=1.55, oszlop=[3.2, 4.0, 4.25], meret=13, sormag=0.55)
d.kulcs(s, "Bizonyítékot kérj, ne állítást: a futtatott parancs és a kimenete.", y=4.6)
ellenorzo("05", "Ki ellenőrzi a teljesítési feltételt a /goal parancsnál?",
          ["a Claude Code lefuttatja a megadott parancsot", "a CI-rendszer", "egy külön modell, a beszélgetésben megmutatottak alapján", "maga a munkát végző modell"],
          "Helyes: C. Az értékelő nem futtat parancsot és nem olvas fájlt; ezért a feltételt úgy kell megfogalmazni, hogy az ágens kimenete bizonyítani tudja. Az A a Stop-hookra igaz.")
gyakorolj(5, "A „kész” kikényszerítése", ["a „kész” hook bővítése: api/ és web/ gyors kör", "típushiba: mit kap vissza az ágens?", "ugyanez /goal feltétellel", "bizonyíték a válasz végén"], ["szándékosan elrontott hook: melyik teszt bukik?"],
          "A hook kikapcsolása: macOS/Linux/konténer: KESZ_HOOK=ki claude; PowerShell: $env:KESZ_HOOK = \"ki\"; claude. Tartalék, ha a bemutató elakad: git diff m13-start m13-kesz -- .claude/hooks.")

# Zárás
s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából. Kérd meg a résztvevőket, hogy válasszák ki azt a lépést, amelyet a saját projektjükben elsőként vezetnének be.")
lep = [("1 Rétegezz idő szerint", "gyors kör, PR, CI"), ("2 Szerep és címke", "a felhasználó szemével"), ("3 Szabály, nem példa", "tulajdonság, orákulum"), ("4 Teszt = szerződés", "gyengítés csak emberi döntéssel"),
       ("5 Háromféle mérés", "követelmény, kód, mutáció"), ("6 Pozitív is", "minden „nincs benne” mellé"), ("7 Kész = ellenőrzés", "Stop-hook, /goal, CI, bizonyíték")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A zöld teszt annyit ér, amennyit a bukása jelentene.", y=5.6)

s = d.tartalom("Ismétlés", "Korábbról: amire ez az óra épít", """Kevert ismétlés korábbi fejezetekből. Válaszok: 1. Piros (bukó teszt), zöld (legegyszerűbb kód), átszervezés; ágenssel a bukó teszt után ember hagyja jóvá a tesztet (5. és 9. fejezet). 2. Az elfogadási kritérium egy követelmény ellenőrizhető feltétele; ebből lesz a teszt (7. fejezet). 3. Mert a teszt szerződés: a zöldért nem szabad átírni (9. fejezet). 4. A PreToolUse egy eszközhívás előtt fut, és tilthat; a Stop a kör végén, és folytatásra kényszeríthet (4. fejezet).""")
d.oldalkartya(s, "Gondold végig", ["Melyik három lépésből áll a tesztvezérelt ciklus, és hol áll meg az ember ágenssel?", "Mi az elfogadási kritérium, és hogyan lesz belőle teszt?", "Miért nem írhatja át az ágens a jóváhagyott tesztet?", "Mikor fut a PreToolUse- és a Stop-hook, és mit tehet?"], x=0.95, y=1.45, w=11.45, h=3.9, meret=16)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/13.html", y=5.6)

s = d.tartalom("Zárás", "Összegző feladat és napló", f"Az összegző feladat a teljes fejezetet átfogja: egy kötelező követelmény tesztvezérelten, „kész” hookkal és /goal feltétellel, a három méréssel. Gyakorlat: {LAB}#sec-labor-13-osszegzo",
               lead="Egy követelmény tesztvezérelten, a fejezet minden eszközével.")
d.kartyak(s, [("Összegző feladat", ["bukó teszt – te hagyod jóvá", "„kész” hook és /goal", "három mérés nem romlik", "kimenetek a pull requestben"]), ("Találd meg a hibát", ["gyengített ellenőrzés és skip egy „zöld” diffben", "melyik védelem fogta volna meg?"]), ("Napló", ["mit kértem", "hol akarta az ágens a tesztet igazítani", "mit csinálnék másképp"])],
          y=2.05, h=3.0, szin=[KEK, NARANCS, ZOLD], meret=13.5)
d.kulcs(s, "Leadandó: zöld make ellenorzes, a hookok a tesztjeikkel, a mérések kimenete.", y=5.35)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["ISTQB CTFL Syllabus v4.0.1 (2024) · Fowler: Test Pyramid (2012) · Vocke: The Practical Test Pyramid (2018)",
     "Claessen & Hughes: QuickCheck (ICFP 2000) · MacIver et al.: Hypothesis (JOSS 2019)", "Jia & Harman: An Analysis and Survey of the Development of Mutation Testing (IEEE TSE 2011) · mutmut",
     "Playwright: Best Practices · Anthropic: System Card – Claude Opus 4 & Claude Sonnet 4 (2025)",
     "Claude Code Docs: Hooks reference, /goal, Best practices (2026)", "Mintaprojekt: docs/tesztstrategia.md, .claude/hooks, api/tests/test_tulajdonsagok.py, web/e2e (m13-kesz)"], meret=13, ter=5)

d.ment(KI / "13-teszteles.pptx")
print("kész:", len(d.prs.slides), "dia")
