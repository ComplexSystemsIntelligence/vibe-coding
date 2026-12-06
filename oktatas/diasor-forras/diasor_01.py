#!/usr/bin/env python3
"""Az 1. modul diasora: Vibe codingtól a fegyelmezett fejlesztésig."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 1. modul")

d.cimdia("Vibe codingtól a fegyelmezett fejlesztésig", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 1. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/01-vibe-coding.html\nGyakorlat: {WEB}/gyakorlat/laborok/01-vibe-coding.html\nA könyv nyitó modulja: fogalmak, független kutatások, kockázatok, munkamódok és a könyv munkafolyamata. A futó eset a rendezvénynaptár havi nézete (m09-kesz).")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz. Az első kettő a fogalmakat és a bizonyítékokat tisztázza, a harmadik a kockázatokat, a negyedik és az ötödik azt a munkarendet, amelyre a könyv további fejezetei épülnek.")
for i, (a, b) in enumerate([("01", "A vibe coding születése"), ("02", "Mit mutatnak a vizsgálatok?"), ("03", "Kockázatok és ellenszerek"), ("04", "Munkamódok kockázat szerint"), ("05", "A könyv munkafolyamata")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["elhatárolja a vibe codingot és az ágenssel támogatott fejlesztést", "értelmezi a termelékenységi kutatásokat", "felismeri az egyenetlen képességhatárt", "munkamódot választ a kockázathoz", "megnevezi az öt fő kockázatot"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Működik – és a bemutató mégis rossz napra kerül", """Egy MI-asszisztens néhány perc alatt havi nézetet készít a rendezvényekből; a kódot senki nem olvassa el. Ha a május 11-én hajnali 1:30-kor kezdődő bemutató időpontja UTC-ben érkezik (2027-05-10T23:30:00Z), és a kód a szöveg első tíz karakteréből veszi a napot, a bemutató az előző napon jelenik meg. A valódi rendezvénynaptárban ezt a REQ-004 követelmény, a CLAUDE.md időzóna-szabálya és a napKulcs függvény tesztje zárja ki. Ez a képernyőkép a valódi havi nézet.""",
               lead="A hiba csendes: a képernyőn minden jónak látszik.")
d.kep(s, str(KEP / "rn-havi.png"), x=0.95, y=1.95, w=7.2, h=3.7)
d.oldalkartya(s, "Ami a valódi nézet mögött áll", ["REQ-004: Europe/Budapest zóna", "CLAUDE.md: a böngésző időzónájára építeni tilos", "web/src/ido.ts: napKulcs", "teszt: „késő esti UTC már másnap”"], x=8.5, y=1.95, w=3.9, h=3.7)

d.szakasz("01", "A vibe coding születése", "Mit jelentett eredetileg, és mit jelent ma?",
          ["Felidézi a fogalom eredetét", "Elhatárolja a vibe codingot és az ágenssel támogatott fejlesztést", "Megmondja, mire jó és mire nem"], "Szakasznyitó.")

s = d.tartalom("01 · Eredet", "Egy kifejezés útja egy év alatt", """Karpathy 2025. február 2-án írta le: minden javaslatot elfogad, a diffeket nem olvassa, a hibaüzenetet visszamásolja – eldobható hétvégi projektekhez nem is rossz. Willison márciusban figyelmeztetett: ha átnézted, tesztelted és érted, az nem vibe coding, hanem szoftverfejlesztés. A Collins 2025-ben az év szavának választotta, már tág jelentéssel. 2026 februárjában Karpathy az ágensmérnökség kifejezést javasolta a felügyelt, professzionális változatra.""")
d.folyam(s, [("2025. február", "Karpathy: „elfelejteni, hogy a kód létezik”"), ("2025. március", "Willison: nem minden MI-vel írt kód vibe coding"), ("2025. november", "Collins: az év szava, tág jelentéssel"), ("2026. február", "Karpathy: ágensmérnökség – irányítás és felügyelet")], y=2.0, h_fej=0.62, h_test=1.6, meret=13)
d.kulcs(s, "A döntő kérdés nem az, ki írta a kódot, hanem az, hogy átnézi-e valaki.", y=4.6)

s = d.tartalom("01 · Fogalmak", "Három munkamód egy skálán", """A három nem egymás ellenfele: ugyanaz a Claude Code mindhárom módban dolgozhat. A határt a feladat kockázata húzza meg, nem az eszköz. A vibe coding kiváló felfedezésre; rossz választás közös, karbantartandó, személyes adatot vagy jogosultságot érintő kódhoz.""")
d.kartyak(s, [("Vibe coding", ["a kódot senki nem nézi át", "az eredményt csak a viselkedése alapján ítéljük meg", "", "**Felfedezésre, eldobható kódra.**"]),
              ("Ágenssel támogatott", ["az ágens tervez, ír, futtat", "az ember irányít, átnéz, jóváhagy", "", "**A kódért az ember felel.**"]),
              ("Specifikáció-vezérelt", ["a jóváhagyott SPEC az elsődleges termék", "kód, teszt és átnézés ehhez igazodik", "", "**A könyv fő munkamódja.**"])], y=1.95, h=3.3, szin=[ZOLD, KEK, NARANCS], meret=13.5)

d.szakasz("02", "Mit mutatnak a vizsgálatok?", "Gyorsabbak vagyunk-e MI-vel – és mitől függ?",
          ["Értelmezi a kontrollált kísérleteket", "Értelmezi a DORA-jelentéseket", "Felismeri az egyenetlen képességhatárt"], "Szakasznyitó.")

s = d.tartalom("02 · Kísérletek", "Két kísérlet, két ellentétes eredmény", """Peng és munkatársai (2023): 95 fejlesztő, egy önálló JavaScript-feladat, a Copilottal 55,8%-kal gyorsabban. METR (2025): 16 tapasztalt nyílt forrású fejlesztő, saját, átlagosan egymillió soros tárolójuk, 246 valódi feladat, véletlen besorolás: MI-vel 19%-kal lassabban. A 2026-os folytatás már gyorsulást becsült, de a szerzők szerint a szelekció miatt ez nagyon gyenge bizonyíték.""")
d.tablazat(s, ["Vizsgálat", "Kik, min", "Eredmény"], [["Peng et al. 2023", "95 fejlesztő, önálló HTTP-kiszolgáló", "55,8%-kal gyorsabb"], ["METR 2025", "16 tapasztalt fejlesztő, saját nagy tároló", "19%-kal lassabb"], ["METR 2026 (folytatás)", "57 fejlesztő, 800+ feladat", "gyorsulás, de a nulla is benne van"]], y=2.0, oszlop=[2.9, 5.0, 3.55], meret=13, sormag=0.55)
d.kulcs(s, "A hatás a feladattól, a kódbázistól és a fejlesztő tapasztalatától függ.", y=4.6)

s = d.tartalom("02 · Érzékelés", "A gyorsaság érzete nem mérés", """A METR 2025-ös kísérletének legfontosabb tanulsága a különbség az érzékelés és a mérés között: előzetesen 24%-os gyorsulást vártak, utólag 20%-os gyorsulást véltek, a mérés 19%-os lassulást mutatott. Ha egy csapat azt mondja, kétszer gyorsabb, kérdezzük meg, mit mértek. A szállítás mutatói: telepítési gyakoriság, átfutási idő, hibás változások aránya, helyreállítási idő (14. fejezet).""")
d.nagyszamok(s, [("+24%", "várt gyorsulás a kísérlet előtt", "Becker et al. 2025 (METR)"), ("+20%", "vélt gyorsulás a kísérlet után", "Becker et al. 2025 (METR)"), ("−19%", "mért eredmény: lassulás", "Becker et al. 2025 (METR)")], y=1.95, h=2.7)
d.kulcs(s, "Mérj, ne higgy a benyomásnak.", y=5.0)

s = d.tartalom("02 · DORA", "Az MI erősítő", """DORA 2024: a válaszadók több mint háromnegyede napi munkájában támaszkodik az MI-re; a használat 25%-os növekedésével javult a dokumentáció és a kódminőség, de becslésük szerint 1,5%-kal csökkent az áteresztőképesség és 7,2%-kal a stabilitás. DORA 2025: közel ötezer válaszadó, 90% használ MI-t, 30% alig bízik a generált kódban; az áteresztőképességgel már pozitív, a stabilitással továbbra is negatív a kapcsolat. A fő tétel: az MI a szervezet erősségeit és gyengeségeit is felnagyítja.""")
d.kartyak(s, [("Szabályzat és adat", ["világos, ismert MI-szabályzat", "egészséges adatkörnyezet", "az MI számára elérhető belső adatok", "erős verziókezelési gyakorlat"]),
              ("Munka és platform", ["kis lépésekben végzett munka", "felhasználóközpontú szemlélet", "jó minőségű belső platform", "", "**A könyv munkafolyamata ugyanezekre épít.**"])], y=1.95, h=3.2, szin=[KEK, KEK], meret=13.5)
d.kulcs(s, "A haszon a mögöttes szervezeti rendszerből jön, nem az eszközből.", y=5.4)

s = d.tartalom("02 · Képességhatár", "Az egyenetlen képességhatár", """Dell'Acqua és munkatársai (HBS, 2023): a Boston Consulting Group 758 tanácsadója GPT-4-gyel vagy nélküle dolgozott. A modell képességhatárán belül az MI-t használók több feladatot, gyorsabban és jobb minőségben végeztek el; a határon kívül 19 százalékponttal kisebb eséllyel jutottak helyes megoldásra. A határ egyenetlen és előre nehezen látható, a modell pedig a határon kívül is magabiztos.""")
d.nagyszamok(s, [("+12,2%", "több elvégzett feladat a határon belül", "Dell'Acqua et al. 2023"), ("+25,1%", "gyorsabb munka a határon belül", "Dell'Acqua et al. 2023"), ("−19 pp", "helyes megoldás esélye a határon kívül", "Dell'Acqua et al. 2023")], y=1.95, h=2.5)
d.kulcs(s, "Munkaszabály: a helyességet teszt és átnézés igazolja, nem a hangvétel.", y=4.8)

d.szakasz("03", "Kockázatok és ellenszerek", "Mi romlik el, ha senki nem nézi a kódot?",
          ["Megnevezi az öt fő kockázatot", "Mindegyikhez szervezési és technikai ellenszert rendel", "Valós esetekből tanul"], "Szakasznyitó.")

s = d.tartalom("03 · Számok", "Amit a független mérések mutatnak", """Veracode 2025: több mint száz modell 80 feladatán az esetek 45%-ában ismert sebezhetőség; a nagyobb és újabb modellek sem jobbak érdemben. Spracklen et al. (USENIX Security 2025): 2,23 millió javasolt csomag 19,7%-a nem létezett, a kitalált nevek 43%-a mind a tíz ismétlésben visszatért – ezt egy támadó ki tudja használni. GitGuardian 2026: 2025-ben mintegy 29 millió titok került nyilvános GitHub-tárolókba.""")
d.nagyszamok(s, [("45%", "sebezhető megoldás a generált kódban", "Veracode 2025"), ("19,7%", "nem létező, kitalált csomag", "Spracklen et al. 2025"), ("29 millió", "kiszivárgott titok nyilvános tárolókban, 2025", "GitGuardian 2026")], y=1.95, h=2.6)
d.kulcs(s, "Új függőség csak indoklással és ellenőrzött névvel; titok soha a tárolóban.", y=4.9)

s = d.tartalom("03 · Öt kockázat", "Kockázatok és ellenszereik", """Mindegyik kockázathoz egy szervezési és egy technikai ellenszer tartozik. Az éles adatbázist törlő ágens esete (Replit, 2025. július) azt mutatja, hogy a tilalmat jogosultságban kell kifejezni, nem utasításban. Shen és Tamkin 2026-os kísérletében az MI-t használó pályakezdők 17 százalékponttal gyengébben teljesítettek a tudásfelmérőn; aki magyarázatot kért, megőrizte a tanulás nagy részét.""")
d.tablazat(s, ["Kockázat", "Szervezési ellenszer", "Technikai ellenszer"], [["Hallucináció, sebezhető kód", "SPEC és átnézés", "tesztek, CI-kapu, statikus elemzés"], ["Adat- és titokszivárgás", "titok nem kerül kontextusba", ".env olvasása tiltva; titokvédelmi hook"], ["Promptinjektálás", "az idegen szöveg adat", "csak olvasó, szűk jogú ágens a CI-ban"], ["Túlzott önállóság", "nincs éles hozzáférés", "engedélyezési mód, tiltó szabály, védett main"], ["Rejtett költség, tanulás", "érted, amit beküldesz", "kis lépések, magyarázatot kérő promptok"]], y=1.95, oszlop=[3.3, 3.6, 4.55], meret=12.5, sormag=0.5)

d.szakasz("04", "Munkamódok kockázat szerint", "Mennyi ellenőrzés kell ehhez a feladathoz?",
          ["Kockázati osztályba sorol (R0–R2)", "Az osztályhoz igazítja a dokumentumot, az ellenőrzést és a jóváhagyást", "Az átlépés szabálya szerint lép tovább"], "Szakasznyitó.")

s = d.tartalom("04 · Munkamódok", "R0 felfedező, R1 standard, R2 kritikus", """Balról jobbra nő a lehetséges kár, és vele a kötelező lépések. R0: eldobható mappa vagy külön ág, a main ágra nem kerül; Bypass csak elszigetelt konténerben. R1: rövid SPEC és PLAN, Plan mód, tesztek, CI-kapu, egy átnéző. R2: teljes SPEC, ADR, visszaállítási terv, két átnéző, a kényes részeken Manual mód; éles hozzáférés semmilyen módban.""")
d.kep(s, str(KEP / "munkamodok.png"), y=1.85, h=3.95)
d.kulcs(s, "Bizonytalanságnál a magasabb osztály.", y=5.9)

s = d.tartalom("04 · Futó eset", "Minden eddigi SPEC R2-es – és ez nem túlzás", """A rendezvénynaptár öt specifikációja mind kritikus: szerepkörök és személyes adat (001), hitelesítés és külső rendszerek (002), jogosultsági modell és fájlfeltöltés (003), éles adat a felhőben (004), nyilvános végpont és eszközazonosító (005). A backend pull requestjéhez két átnézőt írtak elő. Az osztály a feladathoz tartozik, nem a projekthez: egy új exportmező R1 is lehet.""",
               lead="Az átlépés szabálya: prototípusból csak jóváhagyott specifikációval lesz termék.")
d.kartyak(s, [("Prototípus (R0)", ["megmutatja, mit akar a megrendelő", "feltételezésekre épül", "", "**A kódja nem öröklődik.**"]),
              ("Nyitott kérdések", ["időzóna, hét első napja", "több napos rendezvény", "lemondott rendezvény"]),
              ("SPEC.md (J1)", ["a termékgazda döntései", "követelmények, elfogadás", "", "**Innen indul a termék.**"])], y=2.3, h=2.8, szin=[ZOLD, NARANCS, KEK], meret=13)

d.szakasz("05", "A könyv munkafolyamata", "Hogyan jut el egy ötlet biztonságosan a kiadásig?",
          ["Elhelyezi a fázisokat (F0–F7) és a jóváhagyásokat (J1–J5)", "Tudja, melyik fejezet melyik lépést tárgyalja", "Ismeri a mintaprojekt alapelveit"], "Szakasznyitó.")

s = d.tartalom("05 · Munkafolyamat", "A könyv munkafolyamata egy oldalon", """F0 alapozás (2., 3., 5. fejezet), F1 specifikáció (6.), F2 terv (7.), F3 megvalósítás tesztekkel (8–12.), F4 független átnézés (13.), F5 CI-kapu (14.), F6 kiadás (14–15.), F7 üzemeltetés és tanulás (15–17.). A zöld pontokon ember dönt: J1 termékgazda, J2 vezető fejlesztő, J3 fejlesztő, J4 átnéző, J5 a kiadásért felelős. A visszacsatolás a hibából szabályt, skillt vagy tesztet csinál.""")
d.kep(s, str(KEP / "munkafolyamat.png"), y=1.85, h=3.6)
d.kulcs(s, "Ha a SPEC nem tartható, nem az ágens dönt csendben: a SPEC módosul, és újra jóváhagyják.", y=5.65)

s = d.tartalom("05 · Alapelvek", "Hét alapelv, amely nem alku tárgya", """A mintaprojekt docs/alapelvek.md fájlja. Módosításuk csak pull requestben, a csapat jóváhagyásával lehetséges. A git-történet is ezt a rendet követi: az indító tároló után a SPEC 001, utána az architektúra és a PLAN.md, csak ezután a backend – mindegyik saját ágon, összefésüléssel.""")
d.kartyak(s, [("Munka", ["1. a specifikáció az elsődleges termék", "2. ellenőrizhetőség nélkül nincs kész", "3. kis lépések", "4. független ellenőrzés"]),
              ("Védelem", ["5. személyes adat nem kerül naplóba és nyilvános felületre", "6. hozzáférhetőség (WCAG 2.2 AA)", "7. legkisebb jogosultság: az ágensnek nincs éles hozzáférése"])], y=1.95, h=3.2, szin=[KEK, NARANCS], meret=14)
d.kulcs(s, "A munkafolyamat nem bürokrácia az ágens körül, hanem a gyorsaság biztonságos kerete.", y=5.4)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Munkamód", "nevezd meg"), ("2 Osztály", "R0, R1 vagy R2"), ("3 Kötelező lépések", "dokumentum, ellenőrzés, jóváhagyás"), ("4 Mérés", "ne a benyomás"),
       ("5 Képességhatár", "SPEC, szabály, teszt"), ("6 Jogosultság", "titok és éles adat elérhetetlen"), ("7 Átlépés", "prototípusból SPEC-kel")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A kód előállítása olcsó lett; a jó döntés és a megbízható ellenőrzés nem.", y=5.5)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Az, hogy átnézi-e valaki. 2. Más feladat és más résztvevők. 3. Felnagyítja a meglévő erősségeket és gyengeségeket. 4. A modell a határon kívül is magabiztos; teszt és átnézés kell. 5. A támadó előre lefoglalhatja a nevet. 6. R1, illetve R2 (személyes adat, 5. alapelv). 7. Prototípusból csak jóváhagyott SPEC-kel lesz termék.""")
d.oldalkartya(s, "Gondold végig", ["Mitől vibe coding a vibe coding?", "Hogyan fér össze +55,8% és −19%?", "Mit jelent, hogy az MI erősítő?", "Miért veszélyes az egyenetlen határ?", "Miért támadható a csomaghallucináció?", "iCal-mező vagy nyilvános e-mail: melyik osztály?", "Mi az átlépés szabálya?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/01.html", y=5.8)

s = d.tartalom("Zárás", "Az 1. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/01-vibe-coding.html · Kiindulás: üres mappa · Összevetés: m09-kesz", lead="Ugyanaz a havi nézet kétszer: vibe codinggal, majd specifikációval és tesztekkel.")
d.kartyak(s, [("1 Vibe coding", ["prototípus, kódolvasás nélkül"]), ("2 Vizsgálat", ["szélsőséges esetek, időzóna"]), ("3 Rövid SPEC", ["interjú, a társ dönt"]), ("4 Tesztekkel", ["új munkamenet, előbb teszt"]), ("5 Összevetés", ["valódi havi nézet, REQ-004"]), ("6 Osztály", ["három jegy, R0–R2"])], y=1.95, h=2.6, meret=12, cimmeret=13)
d.kulcs(s, "Leadandó: kitöltött összevető táblázat, SPEC.md, zöld tesztkimenet, a három jegy indokolt osztálya.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Karpathy: bejegyzés az X platformon (2025. február 2.) · Willison: Not all AI-assisted programming is vibe coding (2025)",
     "Peng et al.: The Impact of AI on Developer Productivity (2023) · Dell'Acqua et al.: Navigating the Jagged Technological Frontier (HBS WP 24-013, 2023)",
     "Becker et al.: Measuring the Impact of Early-2025 AI … (METR, 2025) · METR: We are Changing our Developer Productivity Experiment Design (2026)",
     "DORA: Accelerate State of DevOps 2024; State of AI-assisted Software Development 2025; AI Capabilities Model",
     "Veracode: 2025 GenAI Code Security Report · Spracklen et al.: We Have a Package for You! (USENIX Security 2025) · GitGuardian: State of Secrets Sprawl 2026",
     "OWASP Top 10 for LLM Applications 2025 · Shen és Tamkin: How AI Impacts Skill Formation (2026) · Claude Code: Permission modes",
     "Mintaprojekt: docs/alapelvek.md, specs/001–005 (SPEC.md), web/src/ido.ts, .claude/settings.json"], meret=12.5, ter=5)

d.ment(KI / "01-vibe-coding.pptx")
print("kész:", len(d.prs.slides), "dia")
