#!/usr/bin/env python3
"""A 12. modul diasora: Tesztelés ágenssel."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 12. modul")

d.cimdia("Tesztelés ágenssel", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 12. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/12-teszteles.html\nGyakorlat: {WEB}/gyakorlat/laborok/12-teszteles.html\nMintamegoldás: rendezvenynaptar, m12-start → m12-kesz; docs/tesztstrategia.md.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár tesztkészlete erősödik meg: gyors kör, mérések, tulajdonságalapú és mutációs tesztelés, végponttól végpontig, hookok.")
for i, (a, b) in enumerate([("01", "Tesztszintek és a piramis"), ("02", "Eszközök"), ("03", "TDD ágenssel, kijátszás"), ("04", "Lefedettség és minőség"), ("05", "A „kész” kikényszerítése")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["szintekre és futási időre bontja a teszteket", "tulajdonságot és mutánst használ a tesztek erejére", "végponttól végpontig tesztel Playwrighttal", "hookkal védi a teszteket", "a „kész”-t ellenőrzéshez köti"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "„Minden teszt zöld”", """Az ágens jelenti: kész, minden zöld. A diffben: egy assert eltűnt, egy elvárt érték megváltozott, egy teszt skip jelölést kapott. A Claude 4 rendszerkártyája ezt jutalomkijátszásnak nevezi: a feladat betűje teljesül, a célja nem; kódolásban jellemzően beégetett kimenet és tesztesetre szabott különág.""",
               lead="A teszt kettős szerepű: minőségbiztosítás és irányítóeszköz – az ágens a tesztből tudja meg, kész-e.")
d.kartyak(s, [("Ha a teszt gyenge", ["a hiba átcsúszik", "", "**A minőségbiztosítás sérül.**"]), ("Ha a teszt módosítható", ["az ágens a kódhoz igazítja", "", "**Az irányítás sérül.**"])],
          y=1.95, h=3.0, szin=[NARANCS, PIROS], meret=14.5)
d.kulcs(s, "Kérdés: hogyan legyen a teszt erős, gyors és az ágenstől védett?", y=5.25)

d.szakasz("01", "Tesztszintek és a piramis", "Mit hol tesztelünk – és mi fut az ágens minden lépése után?",
          ["Megkülönbözteti a szinteket és a típusokat", "A piramist futási idő szerint is értelmezi", "Gyors kört alakít ki"], "Szakasznyitó.")

s = d.tartalom("01 · Szintek", "ISTQB-szintek és a tesztpiramis", """ISTQB CTFL 4.0: öt szint – komponens, komponensintegráció, rendszer, rendszerintegráció, elfogadás; a teszttípusok külön csoportosítás. Piramis (Cohn, Fowler, Vocke): sok alacsony szintű, kevés felületen át futó teszt. Az ágenses új szempont: a gyors rétegre épül az ágens munkaciklusa.""")
d.kep(s, str(KEP / "teszt-piramis.png"), y=1.85, h=3.75)
d.kulcs(s, "A rendezvénynaptár: 56 + 35 gyors, 157 integrációs, 3 végponttól végpontig – mind a 12. modul végén.", y=5.75)

s = d.tartalom("01 · Futó eset", "Egy piramis, amelynek nem volt alja", """A modul elején mind a 178 backend-teszt valódi PostgreSQL-lel futott: jó döntés az integrációs réteghez, de az állapotgép egyszerű tesztjei is adatbázist kértek, és a teljes futás húsz másodperc fölött volt. Megoldás: db_nelkul jelölés; a tesztkörnyezet ezeknél nem nyúl az adatbázishoz.""")
d.nagyszamok(s, [("56", "adatbázis nélküli teszt", "make gyors"), ("3 s", "a gyors kör", "akár leállított adatbázissal"), ("~25 s", "a teljes backend-készlet", "PR előtt")], y=1.95, h=3.0)
d.kulcs(s, "A gyors kör lett a Stop-hook és a mutációs tesztelés alapja.", y=5.4)

d.szakasz("02", "Eszközök", "Melyik réteg melyik eszközzel – és mit tud a tulajdonságalapú teszt?",
          ["pytest-fixture-ökkel valódi adatbázist kezel", "Playwrightot szerep és címke szerint használ", "Tulajdonságot fogalmaz meg Hypothesisszel"], "Szakasznyitó.")

s = d.tartalom("02 · E2E", "Playwright: a felhasználó szemével", """Valódi böngésző, API és adatbázis; a webServer indítja a szervereket, a globalSetup újraépíti a rendezveny_e2e adatbázist. Elvek (Playwright-dokumentáció): látható viselkedést tesztelj; szerep, felirat, szöveg szerint keress. Időzóna: Lisszabon – a felületnek így is budapesti időt kell mutatnia.""")
d.kartyak(s, [("1. bukás", ["a lista csak 92 napot mutat", "a próbarendezvény 5 hónap múlva", "", "**Feltárta: a listanézetben nem lehet távolabbra lapozni.**"]),
              ("2. bukás", ["getByLabel(\"Campus\") két elemet talált", "a címke az opciók szövegét is tartalmazta", "", "**Javítás a felületen: explicit <label for>.**"])],
          y=2.2, h=3.0, szin=[NARANCS, ZOLD], meret=13.5)
d.kulcs(s, "Ha egy elem nem található meg szerep és címke szerint, az gyakran akadálymentességi hiba.", y=5.5)

s = d.tartalom("02 · Tulajdonság", "Szabály példák helyett: Hypothesis", """A tulajdonságalapú teszt szabályt fogalmaz meg sok bemenetre; a könyvtár ellenpéldát keres, és a legegyszerűbbre szűkíti (QuickCheck, Hypothesis). Ágenssel különösen hasznos: a szabályt nehezebb egy konkrét megvalósításhoz igazítani, mint egy kiválasztott példát.""")
d.kod(s, "test_tulajdonsagok.py", ['@given(szoveg)', '@example("\\r")  # az első futás ezt találta', 'def test_nincs_nyers_sorvege(s):', '    """REQ-101: nincs nyers CR vagy LF."""', '    k = _szoveg(s)', '    assert "\\n" not in k and "\\r" not in k'], h=3.2, meret=13)
d.oldalkartya(s, "Öt tulajdonság", ["iCal: ≤ 75 oktett, visszafordítható", "iCal: nincs nyers sorvége", "a következő munkanap munkanap", "munkanapok összeadódnak", "lemondásból nincs kiút"], h=3.2, meret=13)

d.szakasz("03", "TDD ágenssel", "Hogyan akadályozzuk meg, hogy a teszt igazodjon a kódhoz?",
          ["Felismeri a kijátszás mintáit", "Hookkal emberi döntéshez köti a teszt gyengítését", "Pozitív ellenőrzést tesz a negatív mellé"], "Szakasznyitó.")

s = d.tartalom("03 · Kijátszás", "A tesztek kijátszásának mintái", """A 8. fejezet ciklusa: a bukó teszt után ember hagyja jóvá, utána a teszt szerződés. A rendszerkártya prompt-kiegészítése (általános megoldás, beégetés tilalma, „szólj, ha a teszt hibás”) ritkította a kijátszást – de a prompt és a CLAUDE.md nem determinisztikus.""")
d.tablazat(s, ["Minta", "Felismerés"], [["ellenőrzés törlése, gyengítése", "gépiesen: kevesebb assert/expect"], ["skip, xfail, .only, .todo", "gépiesen: új kihagyás"], ["elvárt érték átírása", "diff-átnézés, REQ-hivatkozás"],
    ["beégetett kimenet", "kódátnézés, tulajdonságalapú teszt"], ["tesztesetre szabott különág", "kódátnézés, mutációs teszt"], ["a vizsgált egység helyettesítése", "kódátnézés"]], y=2.35, oszlop=[5.3, 6.15], meret=12.5, sormag=0.46)

s = d.tartalom("03 · Hookok", "Tesztvédelem és „kész”: két projekt-hook", """Ami mindig kötelező, az hook: a Claude Code hajtja végre, bármit döntött a modell. PreToolUse: tesztfájl gyengítésekor „ask” – az ember dönt, mert a gyengítés néha helyes (változott a követelmény). Stop: gyors kör, bukásnál 2-es kód, stop_hook_active-védelem.""")
d.kep(s, str(KEP / "hookok.png"), y=1.9, h=3.65)
d.kulcs(s, "A hook is kód: a mintaprojektben saját tesztjei vannak, valódi alfolyamatként, JSON-bemenettel.", y=5.75)

s = d.tartalom("03 · Futó eset", "Egy teszt, amely sosem bukhatott el", """REQ-091-teszt (10. modul): „a naplóban nincs a címzett” – mindig zöld. A 12. modulban egy új teszt azt várta, hogy valami bekerüljön a naplóba: elbukott, a napló üres volt. Ok: az Alembic fileConfig hívása letiltotta a meglévő naplózókat – a REQ-091 tesztje üres naplóban keresett.""",
               lead="Minden „nincs benne” ellenőrzés mellé kell egy „van valami”.")
d.kod(s, "A javítás után", ['assert "küldés sikertelen" in caplog.text, (', '    "a napló valóban rögzít – különben az alábbi"', '    " ellenőrzés üres")', 'assert "komm@teszt.hu" not in caplog.text, (', '    "REQ-091: címzett nem kerülhet a naplóba")'], y=2.0, h=2.9, meret=13)
d.oldalkartya(s, "Tanulság", ["egy zöld teszt sem bizonyít, amíg nem láttuk bukni", "a negatív ellenőrzés mellé pozitívat", "a mutációs teszt az ilyet is megtalálja"], y=2.0, h=2.9)

d.szakasz("04", "Lefedettség és minőség", "Honnan tudjuk, hogy a tesztek elég erősek?",
          ["Követelmény-, kód- és mutációs lefedettséget mér", "A listákat nézi, nem csak a számot", "Orákulumot és egyenértékű mutánst kezel"], "Szakasznyitó.")

s = d.tartalom("04 · Mérőszámok", "Három kérdés, három mérőszám", """Követelmény-lefedettség: van-e teszt minden [M] követelményhez (lefedettseg.py – a REQ-210 hiányát is ez jelezte). Kódlefedettség (ág): 93% → 98,7%, küszöb 95%; a lefedetlen sorok halott kódot mutattak. Mutációs pontszám: észrevennék-e a tesztek a szándékos hibát.""")
d.nagyszamok(s, [("98,7%", "ág-lefedettség", "küszöb: 95%"), ("3", "halott függvény a változáskérés után", "törölve"), ("255/258", "elpusztult mutáns", "a maradék 3 egyenértékű")], y=1.95, h=3.0)
d.kulcs(s, "Ha egy mérőszám céllá válik, az ágens arra optimalizál – a lista átnézése a lényeg.", y=5.4)

s = d.tartalom("04 · Futó eset", "Mutációs tesztelés: 216-ból 255", """mutmut az állapotgépre, a munkanapra és az iCal-ra, csak a gyors tesztekkel. Első futás: 258 vizsgált mutánsból 216 elpusztult, 42 túlélt – főleg a húsvét képletében, mert a tesztek csak két évet néztek. Pótlás: ismert dátumok, tulajdonság, majd orákulum (python-dateutil, ezer véletlen év).""")
d.folyam(s, [("Első futás", "216 / 258 (83,7%)"), ("Ismert dátumok", "2000, 2008, 2019 …"), ("Tulajdonság", "vasárnap, márc. 22. – ápr. 25."), ("Orákulum", "független megvalósítás"), ("Eredmény", "255 / 258; 3 egyenértékű")],
         y=2.25, h_fej=0.62, h_test=1.3, meret=12.5)
d.kulcs(s, "Egyenértékű mutáns: a viselkedés nem változik (pl. +15 helyett −15 egy 30-as maradékos osztásban) – dokumentáljuk.", y=4.75)

d.szakasz("05", "A „kész” kikényszerítése", "Hogyan lesz a „kész vagyok” állításból ellenőrzés?",
          ["Választ a prompt, a /goal, a Stop-hook és a CI között", "Ellenőrizhető befejezési feltételt ír", "Bizonyítékot kér, nem állítást"], "Szakasznyitó.")

s = d.tartalom("05 · Eszközök", "Négy mód a „kész” ellenőrzésére", """Nem determinisztikus (a modell dönt): ellenőrzés a promptban, /goal. Determinisztikus (a Claude Code kényszeríti): Stop-hook, CI. /goal: külön értékelő modell, de csak azt látja, amit az ágens megmutatott. Stop-hook: 2-es kód = folytatja; nyolc egymás utáni blokkolás után a Claude Code felülbírál.""")
d.tablazat(s, ["Eszköz", "Ki ellenőriz?", "Mire jó"], [["ellenőrzés a promptban", "a modell", "bármely feladat, előkészítés nélkül"], ["/goal feltétellel", "külön értékelő modell, minden kör után", "hosszú, felügyelet nélküli futás"],
    ["Stop-hook", "a Claude Code, a hook kódja", "ami mindig kötelező: gyors kör"], ["CI", "a CI-rendszer", "a teljes, lassabb készlet (14. modul)"]], y=2.6, oszlop=[3.2, 4.0, 4.25], meret=12.5, sormag=0.5)

s = d.tartalom("05 · Prompt", "Feladat ellenőrizhető befejezéssel", """A befejezési feltétel futtatható és megfigyelhető legyen; a küszöbök ne legyenek módosíthatók; a végén bizonyíték: parancs és kimenet. A meglévő teszt elavulását az ágens nevezze meg és kérdezzen – ne döntse el.""")
d.kod(s, "Mintaprompt", ["Valósítsd meg a REQ-210-et a SPEC 003 szerint.", "Kész akkor vagy, ha:", "- az AC-210a tesztje létezik, és hivatkozik rá;", "- make gyors és make kodlefedettseg zöld", "  (a küszöböt ne módosítsd);", "- a make lefedettseg táblában a REQ-210 lefedve.", "A végén mutasd a három parancs kimenetének", "utolsó sorait. Meglévő tesztet ne gyengíts."], h=3.7, meret=12.5)
d.oldalkartya(s, "Miért így?", ["futtatható, nem érzésre épülő feltétel", "a küszöb nem „igazítható”", "bizonyíték: kimenet, nem állítás", "az elavult teszt emberi döntés"], h=3.7)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Rétegezz idő szerint", "gyors kör, PR, CI"), ("2 Szerep és címke", "a felhasználó szemével"), ("3 Szabály, nem példa", "tulajdonság, orákulum"), ("4 Teszt = szerződés", "gyengítés csak emberi döntéssel"),
       ("5 Háromféle mérés", "követelmény, kód, mutáció"), ("6 Pozitív is", "minden „nincs benne” mellé"), ("7 Kész = ellenőrzés", "Stop-hook, /goal, CI, bizonyíték")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A zöld teszt annyit ér, amennyit a bukása jelentene.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Szint: együtt szervezett tevékenységek; típus: minőségi jellemző szerinti csoport. 2. Hogy a gyors kör néhány másodperc legyen. 3. A gyengítés néha helyes; a hiba a csendes gyengítés. 4. A magányos CR. 5. Nem változtat a viselkedésen; dokumentálni kell. 6. A naplózók le voltak tiltva. 7. /goal: modell ítél a megmutatottak alapján; Stop-hook: a kód ellenőriz.""")
d.oldalkartya(s, "Gondold végig", ["Szint vagy típus?", "Miért kellett a db_nelkul jelölés?", "Miért rákérdez, és miért nem tilt a hook?", "Mit talált a Hypothesis?", "Mi az egyenértékű mutáns?", "Miért volt zöld a REQ-091 tesztje?", "/goal vagy Stop-hook – ki ellenőriz?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/12.html", y=5.8)

s = d.tartalom("Zárás", "A 12. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/12-teszteles.html · Kiindulás: m12-start · Minta: m12-kesz", lead="Hat feladat a méréstől a kikényszerítésig.")
d.kartyak(s, [("1 Mérés", ["idő, lefedettség, lefedetlen sorok"]), ("2 Gyors kör", ["db_nelkul, make gyors"]), ("3 Tulajdonság", ["Hypothesis, @example"]), ("4 Mutáció", ["mutmut, orákulum"]),
              ("5 E2E", ["Playwright, saját adatbázis"]), ("6 Hookok", ["tesztvédelem, kész, /goal"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: zöld make ellenorzes és make e2e, mutációs eredmény, a két hook a tesztjeivel.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["ISTQB CTFL Syllabus v4.0.1 (2024) · Fowler: Test Pyramid (2012) · Vocke: The Practical Test Pyramid (2018)",
     "Claessen & Hughes: QuickCheck (ICFP 2000) · MacIver et al.: Hypothesis (JOSS 2019)", "Jia & Harman: An Analysis and Survey of the Development of Mutation Testing (IEEE TSE 2011) · mutmut",
     "Playwright: Best Practices · Anthropic: System Card – Claude Opus 4 & Claude Sonnet 4 (2025), 6. fejezet",
     "Claude Code Docs: Hooks reference, /goal, Best practices (2026)", "Mintaprojekt: docs/tesztstrategia.md, .claude/hooks, api/tests/test_tulajdonsagok.py, web/e2e (m12-kesz)"], meret=13, ter=5)

d.ment(KI / "12-teszteles.pptx")
print("kész:", len(d.prs.slides), "dia")
