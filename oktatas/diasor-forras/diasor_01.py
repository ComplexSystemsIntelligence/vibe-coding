#!/usr/bin/env python3
"""Az 1. modul diasora: Mi a vibe coding, és mikor nem elég?"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/01-vibe-coding.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 1. modul")


def ellenorzo(szam, kerdes, valaszok, jegyzet):
    """Ellenőrző dia: egy kérdés a kérdésbankból, a válasz és a magyarázat a jegyzetben."""
    s = d.tartalom(f"{szam} · Ellenőrizd magad", "Gyors kérdés", jegyzet, lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.15 + i * 0.82
        d.doboz(s, 0.95, y, 11.45, 0.64, SZURKE)
        t = d.tb(s, 1.1, y, 0.5, 0.64, "ABCD"[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.7, y, 10.5, 0.64, v, anchor=MSO_ANCHOR.MIDDLE, meret=15)
    d.kulcs(s, "Előbb mindenki egyedül dönt, utána párban egyeztetnek, végül közösen megbeszéljük.", y=5.6)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom(f"0{n} · Gyakorlat", f"Most gyakorolj: {n}. feladat", jegyzet, lead=cim)
    d.kartyak(s, [("Mit csinálsz?", mit), ("Hol találod?", [f"Gyakorlati útmutató, 1. gyakorlat, {n}. feladat", "Eszköz: böngésző és MI-csevegő; telepíteni nem kell semmit."])],
              y=2.0, h=3.2, szin=[KEK, TURKIZ], meret=14)


# 1 Címdia
d.cimdia("Mi a vibe coding,\nés mikor nem elég?", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 1. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""Kézikönyv: {WEB}/kezikonyv/fejezetek/01-vibe-coding.html
Gyakorlat: {LAB}
Oktatói megjegyzés: ez a könyv nyitó alkalma, a résztvevők egy része még soha nem dolgozott MI-ágenssel. Ne eszközt tanítsunk, hanem kérdést vessünk fel: mikor elég a gyors kísérletezés, és mikor kell több. Szakszót csak akkor használj, ha meg is magyarázod; a rövid jelölések (fázisok, jóváhagyási pontok, kockázati osztályok) az 5. alkalomig nem kellenek.""")

# 2 Nyitó eset
s = d.tartalom("Nyitó eset", "Működik – és a bemutató mégis rossz napra kerül", """Mondd el a történetet szakszavak nélkül: egy kolléga este néhány perc alatt naptárt készít egy MI-csevegővel, a kódot nem olvassa el, a képernyőn minden jó. Két hét múlva az éjjel fél kettőkor kezdődő csillagászati bemutató az előző napnál jelenik meg, mert az időpont egyezményes világidőben érkezett, és a program ezt nem vette figyelembe.
Kérdezd meg: Ki hibázott? Várható válaszok: „a gép”, „aki használta”. Vezesd át oda, hogy a hiba egy kihagyott munka következménye: senki nem írta le, hogyan kell bánni az időpontokkal, és senki nem ellenőrizte.
A kép a mintaprojekt valódi havi nézete, ahol ez a hiba nem fordulhat elő; hogy miért, azt a 6. egység végén mutatjuk meg.""",
               lead="A hiba csendes: a képernyőn minden jónak látszik.")
d.kep(s, str(KEP / "rn-havi.png"), x=0.95, y=1.95, w=7.2, h=3.7)
d.oldalkartya(s, "Kérdések a csoportnak", ["Ki hibázott?", "Ki vette volna észre?", "Mi hiányzott: tudás, eszköz vagy egy lépés?"], x=8.5, y=1.95, w=3.9, h=3.7, meret=14)

# 3 Napirend
s = d.tartalom("Napirend", "Hat egység, mindegyik végén gyakorlás", """Az alkalom hat egységből áll; mindegyik ugyanazt a ritmust követi: cél, rövid magyarázat, egy ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata. Mondd el, hogy az egységek sorrendje a gyakorlat feladatainak sorrendje is: a hallgató önállóan is végigmehet rajtuk a tanulói útvonal szerint.""")
for i, (a, b) in enumerate([("01", "A vibe coding és rokonai"), ("02", "Mit mutatnak a vizsgálatok?"), ("03", "Kockázatok és ellenszerek"), ("04", "Munkamódok a kockázat szerint"), ("05", "Miből áll egy alkalmazás?"), ("06", "A könyv útja az ötlettől az üzemeltetésig")]):
    y = 1.4 + i * 0.7
    d.doboz(s, 0.87, y, 6.9, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 5.5, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "A fejezet végére képes leszel…", ["elhatárolni a három munkamódot", "értelmezni egy termelékenységi vizsgálatot", "megnevezni az öt fő kockázatot", "munkamódot választani a kockázathoz", "megnevezni egy alkalmazás rétegeit", "elhelyezni egy lépést a könyv útján"], x=8.2, y=1.4, w=4.2, h=4.8, meret=13.5)

# --- 1. egység ---
d.szakasz("01", "A vibe coding és rokonai", "Mitől vibe coding a vibe coding?",
          ["Meghatározza a vibe coding, az ágenssel támogatott és a specifikációvezérelt fejlesztés fogalmát"],
          "Egységcél. Kérdezd meg előre: ki használt már MI-t kódíráshoz, és elolvasta-e a kódot? A válaszok jó kiindulópontot adnak.")

s = d.tartalom("01 · Fogalmak", "Egy kifejezés útja, három munkamód", """Karpathy 2025. február 2-án írta le a vibe codingot: minden javaslatot elfogad, a változtatásokat nem olvassa, a hibaüzenetet visszamásolja – eldobható hétvégi projektekhez nem is rossz. Willison márciusban figyelmeztetett: ha átnézted, tesztelted és érted, az nem vibe coding, hanem szoftverfejlesztés. 2026 februárjában Karpathy az ágensmérnökség kifejezést javasolta a felügyelt, professzionális változatra.
Tipikus tévképzet: „ha MI írta, akkor vibe coding”. Hangsúlyozd: a döntő az, hogy átnézi-e valaki. Az ágens itt még csak alapszinten kerül elő: olyan program, amely nemcsak válaszol, hanem cselekszik is (fájlokat ír, parancsot futtat, ellenőriz); részletesen a 2. alkalom tárgyalja.""",
               lead="A döntő kérdés nem az, ki írta a kódot, hanem az, hogy átnézi-e valaki.")
d.kartyak(s, [("Vibe coding", ["a kódot senki nem nézi át", "az eredményt csak a viselkedése alapján ítéljük meg", "", "**Felfedezésre, eldobható kódra.**"]),
              ("Ágenssel támogatott", ["az ágens tervez, ír, ellenőriz", "az ember irányít, átnéz, jóváhagy", "", "**A kódért az ember felel.**"]),
              ("Specifikációvezérelt", ["a jóváhagyott írásos leírás az elsődleges termék", "kód, teszt és átnézés ehhez igazodik", "", "**A könyv fő munkamódja.**"])], y=2.0, h=3.3, szin=[ZOLD, KEK, NARANCS], meret=13.5)

ellenorzo("01", "Mi különbözteti meg a vibe codingot az ágenssel támogatott fejlesztéstől, ha mindkettőben a modell írja a kódot?",
          ["az, hogy a kódot átnézi, teszteli és érti-e valaki, aki felel érte", "az, hogy melyik MI-eszközzel készült", "az, hogy hány sorból áll a kód", "az, hogy természetes nyelvű utasítás alapján készült-e"],
          "Helyes válasz: A. Magyarázat: Willison szerint ha a kódot átnéztük, teszteltük és el tudjuk magyarázni, az szoftverfejlesztés, akkor is, ha minden sorát a modell írta. Aki D-t választ, a Collins szótár tág meghatározására gondol – ez a köznyelvi jelentés, nem a szakmai.")

gyakorolj(1, "Első kör vibe codinggal", ["Havi naptárnézet a mintaadatból, a kód elolvasása nélkül.", "Jegyezd fel a promptok számát és az elégedettséged.", "Egy mondat: miért volt ez vibe coding?"],
          "Adj rá időt, hogy mindenki elkészítse a prototípust. Ha valaki elakad, a mintaprompt átmásolása elég. Figyeld meg, ki kezdi el mégis olvasni a kódot – érdemes megkérdezni, miért.")

# --- 2. egység ---
d.szakasz("02", "Mit mutatnak a vizsgálatok?", "Gyorsabbak vagyunk-e MI-vel – és mitől függ?",
          ["Értelmezi a független vizsgálatok eredményeit, és felismeri az egyenetlen képességhatárt"],
          "Egységcél. Kérdezd meg: hány százalékkal gyorsít szerintetek az MI? Írd fel a becsléseket, a végén visszatérünk rájuk.")

s = d.tartalom("02 · Kísérletek", "Két kísérlet, két ellentétes eredmény – és egy tanulság", """Peng és munkatársai (2023): 95 fejlesztő, egy önálló, jól körülhatárolt feladat, a Copilottal 55,8%-kal gyorsabban. METR (2025): 16 tapasztalt nyílt forrású fejlesztő, saját, átlagosan több mint egymillió soros kódbázisuk, 246 valódi feladat, véletlen besorolás: MI-vel 19%-kal lassabban – miközben 24%-os gyorsulást vártak, és utólag 20%-osat véltek. A 2026-os folytatás már gyorsulást becsült, de a szerzők szerint a szelekció miatt ez nagyon gyenge bizonyíték. Más területek nagy mintás kísérletei: Noy és Zhang (Science, 2023) írásfeladatokon 40% időmegtakarítás, 18%-kal jobb minőség; Brynjolfsson és mtsai (QJE, 2025) ügyfélszolgálaton átlagosan 15%, a kevésbé tapasztaltaknál nagyjából 30%; Cui és mtsai (Management Science, 2025) három cég 4867 fejlesztőjénél 26% több befejezett feladat – itt is a kevésbé tapasztaltak nyertek többet.
Vesd össze az elején felírt becslésekkel. Tanulság: a benyomás nem mérés; a szállítás mutatói a kiadások gyakorisága, az átfutási idő, a hibás változtatások aránya és a helyreállítás ideje (15. fejezet).
Zárásként mutasd meg, mire figyeljünk, ha termelékenységi vizsgálatról olvasunk – a kézikönyv öt kérdése: kik dolgoztak, milyen feladaton, mit mértek, volt-e kontrollcsoport, és mi maradt ki a mérésből.""")
d.nagyszamok(s, [("+55,8%", "önálló, ismerős feladat (Peng et al. 2023)", "Peng et al. 2023"), ("+20%", "vélt gyorsulás a kísérlet után", "Becker et al. 2025 (METR)"), ("−19%", "mért eredmény: lassulás saját nagy kódbázison", "Becker et al. 2025 (METR)")], y=1.6, h=2.9)
d.kulcs(s, "A hatás a feladattól, a kódbázistól és a fejlesztő tapasztalatától függ – mérj, ne higgy a benyomásnak.", y=4.85)

s = d.tartalom("02 · Képességhatár", "Az MI erősítő, és a képességhatára egyenetlen", """DORA 2025: közel ötezer válaszadó, 90% használ MI-t, 30% alig bízik a generált kódban; az áteresztőképességgel már pozitív, a stabilitással továbbra is negatív a kapcsolat. A fő tétel: az MI a szervezet erősségeit és gyengeségeit is felnagyítja.
Dell'Acqua és munkatársai (2023): 758 tanácsadó; a modell képességhatárán belül 12,2%-kal több feladat, 25,1%-kal gyorsabban, több mint 40%-kal jobb minőségben; a határon kívül 19 százalékponttal kisebb eséllyel helyes megoldás.
Kérdezd meg: honnan tudhatjuk előre, hogy egy feladat a határon belül van-e? Várható válasz: sehonnan biztosan – ezért kell ellenőrzés.""")
d.kartyak(s, [("Az MI erősítő (DORA)", ["felnagyítja a meglévő erősségeket és gyengeségeket", "a haszon a mögöttes szervezeti rendszerből jön", "", "**Előbb a folyamatot tedd rendbe.**"]),
              ("Egyenetlen képességhatár", ["hasonló feladatok: az egyik kiváló, a másik rossz", "a határon kívül is magabiztos válasz", "", "**A helyességet teszt és átnézés igazolja.**"])], y=1.95, h=3.4, szin=[KEK, NARANCS], meret=14)

ellenorzo("02", "Mit jelent az „egyenetlen képességhatár”?",
          ["hasonlóan nehéz feladatok közül a modell az egyiket kiválóan, a másikat rosszul oldja meg, és a határ előre nehezen látható", "a modell képességei minden új változattal egyenletesen nőnek", "a modell csak rövid feladatokat old meg jól", "a modell képességei programozási nyelvenként különböznek"],
          "Helyes válasz: A. Magyarázat: a határon kívül a modell ugyanolyan magabiztosan válaszol, mint belül – ezért veszélyes. Munkaszabály: a kimenet helyességét teszt és átnézés igazolja, nem a hangvétel.")

gyakorolj(2, "A prototípus vizsgálata – benyomás és mérés", ["Előbb becsüld meg: hány rendezvény jelenik meg helyesen?", "Négy szélsőséges eset, időzóna-váltással.", "Vesd össze a becslést az eredménnyel."],
          "A legtöbb csoportban a csillagászati bemutató rossz napra kerül; ha valakinél nem, kérdezd meg, mitől lett jó – lehet, hogy véletlenül. Az időzóna-váltás után állíttasd vissza a gépet.")

# --- 3. egység ---
d.szakasz("03", "Kockázatok és ellenszerek", "Mi romlik el, ha senki nem nézi a kódot?",
          ["Megnevezi az MI-vel készített kód öt leggyakoribb kockázatát és ellenszerüket"],
          "Egységcél. Kérdezd meg: mi a legrosszabb, ami egy el nem olvasott kóddal történhet? Gyűjts három-négy választ.")

s = d.tartalom("03 · Számok", "Amit a független mérések mutatnak", """Veracode 2025: több mint száz modell 80 feladatán az esetek 45%-ában ismert sebezhetőség; a nagyobb és újabb modellek sem jobbak érdemben. Spracklen et al. (USENIX Security 2025): a javasolt 2,23 millió csomag 19,7%-a nem létezett, a kitalált nevek 43%-a mind a tíz ismétlésben visszatért – egy támadó lefoglalhatja a nevet. GitGuardian 2026: 2025-ben mintegy 29 millió titok került nyilvános kódtárakba.
Magyarázd el a hallucinációt köznyelven: meggyőzően hangzó, de nem igaz válasz. A pontos mechanizmus a 2. alkalom témája.""")
d.nagyszamok(s, [("45%", "sebezhető megoldás a generált kódban", "Veracode 2025"), ("19,7%", "nem létező, kitalált csomag", "Spracklen et al. 2025"), ("29 millió", "kiszivárgott titok nyilvános kódtárakban, 2025", "GitGuardian 2026")], y=1.6, h=2.9)
d.kulcs(s, "Új csomag csak indoklással és ellenőrzött névvel; titok soha a kódban és a modell előtt.", y=4.85)

s = d.tartalom("03 · Öt kockázat", "Kockázatok és ellenszereik", """Mindegyik kockázathoz egy szervezési és egy technikai ellenszer tartozik. Az éles adatbázist törlő ágens esete (Replit, 2025. július) azt mutatja, hogy a tilalmat jogosultságban kell kifejezni, nem kérésben. Shen és Tamkin 2026-os kísérletében az MI-t használó pályakezdők 17 százalékponttal gyengébben teljesítettek a tudásfelmérőn; aki magyarázatot kért, megőrizte a tanulás nagy részét.
Tipikus tévképzet: „elég, ha megmondom az ágensnek, hogy ne nyúljon hozzá”. Kérdezd meg: mi a különbség egy kérés és egy jogosultság között?""")
d.tablazat(s, ["Kockázat", "Szervezési ellenszer", "Technikai ellenszer"], [["Kitalált részlet, sebezhető kód", "leírás és átnézés", "automatikus tesztek és ellenőrzés"], ["Adat- és titokszivárgás", "titok nem kerül a modell elé", "olvasási tiltás, titokőrző program"], ["Idegen szövegbe rejtett utasítás", "az idegen szöveg adat", "csak olvasó, szűk jogú ágens"], ["Túlzott önállóság", "nincs éles hozzáférés", "korlátozott engedélyek"], ["Rejtett költség, tanulás", "érted, amit beküldesz", "kis lépések, magyarázatot kérő promptok"]], y=1.6, oszlop=[3.4, 3.6, 4.45], meret=13, sormag=0.6)

ellenorzo("03", "Miért teszi a csomaghallucinációt támadhatóvá, hogy a kitalált nevek ismétlődnek?",
          ["mert a támadó a gyakran kitalált néven rosszindulatú csomagot tehet közzé, amelyet egy ellenőrizetlen telepítés letölt", "mert az ismétlődő nevek lassítják a csomagregisztert", "mert a modell ilyenkor a valódi csomagot nem találja meg", "mert a kitalált csomag licence ismeretlen"],
          "Helyes válasz: A. Magyarázat: a kitalált nevek 43%-a mind a tíz ismétlésben újra előkerült, így a támadó előre tudhatja, melyik nevet érdemes lefoglalnia. Ellenszer: új csomag előtt a nevet a regiszterben ellenőrizzük.")

gyakorolj(3, "Kockázatok és feltételezések a kódban", ["Magyaráztasd el a kódot: hogyan kerül napra egy rendezvény?", "Keresd meg az öt kockázat nyomait.", "Legalább öt nyitott kérdés a megrendelőnek."],
          "Itt néznek először a kódba. Bátorítsd a visszakérdezést: nem kell mindent érteni, de a napra sorolást mindenki el tudja mondani a saját szavaival. A nyitott kérdések a 4. feladatban kellenek.")

# --- 4. egység ---
d.szakasz("04", "Munkamódok a kockázat szerint", "Mennyi ellenőrzés kell ehhez a feladathoz?",
          ["Kiválasztja a feladathoz illő munkamódot (felfedező, standard, kritikus), és megindokolja"],
          "Egységcél. Kérdezd meg: szabad-e vibe codingolni? Vezesd át a jobb kérdéshez: mekkora kárt okozhat egy észrevétlen hiba ennél a feladatnál?")

s = d.tartalom("04 · Munkamódok", "Felfedező, standard, kritikus", """Balról jobbra nő a lehetséges kár, és vele a kötelező lépések. Felfedező: külön, eldobható helyen, a közös termékbe nem kerül; a jóváhagyások teljes kikapcsolása csak elzárt gépen. Standard: rövid leírás és terv, tesztek, automatikus ellenőrzés, egy átnéző. Kritikus: részletes leírás, a döntések indoklása, visszaállítási terv, két átnéző, a kényes lépések előtt az ágens engedélyt kér; éles rendszerhez soha nem fér hozzá.
Futó eset: a rendezvénynaptár hat specifikációja mind kritikus (szerepkörök és személyes adat, bejelentkezés és külső rendszerek, jogosultsági szabályok és fájlfeltöltés, éles adat a felhőben, nyilvános felület és telefonazonosító, biztonsági ellenőrzések); egy új exportmező viszont standard is lehet. Az átlépés szabálya: kipróbált ötletből csak jóváhagyott leírással lesz termék, a prototípus kódja nem öröklődik. Tipikus buktató: a jól működő prototípus „csak egy kicsit” rendbe téve élesbe megy.
Az ágens engedélyeinek pontos beállítása a 3., a munkamódok rövid jelölése (kockázati osztályok) az 5. alkalom témája – itt még ne vezesd be.""")
d.kep(s, str(KEP / "munkamodok.png"), y=1.45, h=4.1)
d.kulcs(s, "A munkamód a feladathoz tartozik, nem a projekthez; bizonytalanságnál a szigorúbbat.", y=5.75)

ellenorzo("04", "Melyik munkamód illik ahhoz a kéréshez, hogy a nyilvános adatlapon jelenjen meg a szervező e-mail-címe?",
          ["kritikus, mert személyes adat kerülne nyilvános felületre", "felfedező, mert csak egy mező", "standard, mert új funkció", "egyik sem, mert ez csak megjelenítés"],
          "Helyes válasz: A. Magyarázat: személyes adat nyilvános felületen – a mintaprojekt alapelvei eleve tiltják, így a kérés a megrendelő és az adatvédelmi szempontok elé kerül. Aki C-t választ, a funkciót nézi, nem a lehetséges kárt.")

gyakorolj(4, "Munkamód és második kör tesztekkel", ["Három valós kérés munkamódba sorolása.", "Rövid leírás interjúval; a társad a megrendelő.", "Új beszélgetésben: oldal a böngészőben futó tesztekkel."],
          "A párban dolgozók közül a „megrendelő” dönt, ne az asszisztens. Ellenőrizd, hogy a második kör valóban új beszélgetésben indul. A tesztek a böngészőben futnak, Node.js nem kell.")

# --- 5. egység ---
d.szakasz("05", "Miből áll egy alkalmazás?", "Felület, szerveroldal, adatbázis – és mi köti össze őket?",
          ["Megnevezi egy alkalmazás fő részeit, végigköveti egy kérés útját, és megindokolja a szétbontást"],
          "Egységcél. Kérdezd meg: ki tudja megmondani, hol tárolódik a kosara egy webáruházban? A válaszokból kiderül, ki gondolkodik már rétegekben. Felnőtt közönségnek a hasonlatot (étterem) legfeljebb egy mondatban használd, utána térj át a pontos fogalmakra.")

s = d.tartalom("05 · Rétegek", "Egy kérés útja a felhasználótól az adatbázisig és vissza", """Vezesd végig az ábrát a számok szerint. 1: a látogató megnyitja a havi nézetet. 2: a felület kérést küld az API-nak. 3: a szerveroldal ellenőrzi, érvényes-e a kérés, ki küldte, mit láthat. 4: lekérdezi az adatbázisból a nyilvános adatokat. 5–8: a válasz ugyanezen az úton tér vissza; a felület budapesti idő szerint sorolja napokra.
Fogalmak, ahogy a kézikönyv bevezeti: felület (frontend), szerveroldal (backend), adatbázis, API és szerződése, integrációk vagy köztes réteg (middleware), mobilalkalmazás, futtatási környezet (saját gép vagy konténer, élesben szerver vagy felhő).
Térj vissza a nyitó esethez: a hiba két réteg határán keletkezett – az időpont világidőben érkezett, a megjelenítés nem fordította le helyi időre.""",
               lead="A felület a felhasználó gépén fut; a szabályokat a szerveroldal érvényesíti.")
d.kep(s, str(KEP / "alkalmazas-retegek.png"), y=1.75, h=3.95)

s = d.tartalom("05 · Miért szétbontva?", "Mit nyerünk a rétegekkel – és mit nyer az ágens?", """Az elv Dijkstrától (1974, a felelősségek szétválasztása) és Parnastól (1972: azok mentén bontsunk, amelyek változni fognak) ered. Az öt gyakorlati haszon: egy rész, egy felelősség; külön tesztelhető és cserélhető részek; párhuzamos munka rögzített szerződés mellett; biztonsági határ; skálázás.
Az ágenssel végzett munkában: kisebb feladat, így kevesebb anyagot kell egyszerre átlátnia (a modell pontossága a beadott szöveg hosszával romlik – Anthropic, 2025); világos szerződés, amelytől nem térhet el csendben; rétegenkénti leírás és ellenőrzés.
Tipikus ágenshiba, amelyet érdemes megmutatni: a jogosultságot a felületen oldja meg azzal, hogy elrejti a gombot. Kérdezd meg: hogyan lehet a gomb nélkül is elküldeni a kérést? (Közvetlenül az API-nak.)""")
d.kartyak(s, [("Miért bontjuk szét?", ["egy rész, egy felelősség", "külön tesztelhető, cserélhető", "párhuzamos munka szerződéssel", "biztonsági határ: a szerveroldal dönt", "skálázás részenként"]),
              ("Mit nyer az ágenssel végzett munka?", ["kisebb feladat, kevesebb átlátandó anyag", "világos szerződés: nincs csendes eltérés", "rétegenkénti leírás és ellenőrzés", "", "**A felületen elrejtett gomb nem jogosultság.**"])], y=1.6, h=3.7, szin=[KEK, NARANCS], meret=14)

ellenorzo("05", "Egy webes alkalmazásban melyik rész dönti el megbízhatóan, hogy egy felhasználó jóváhagyhat-e egy kérelmet?",
          ["a szerveroldal (backend), minden kérésnél újra", "a felület (frontend), azzal, hogy elrejti a gombot", "az adatbázis, mert ott vannak az adatok", "a böngésző, a felhasználó beállításai alapján"],
          "Helyes válasz: A. Magyarázat: a felület a felhasználó gépén fut, ott bármi átírható, és a kérés gomb nélkül is elküldhető az API-nak. Aki B-t választ, a képernyőből indul ki – ez pontosan az a hiba, amelyet az ágens is gyakran elkövet, ha egyetlen kérésben kérjük az egész funkciót.")

gyakorolj(5, "Az alkalmazás rétegei és egy kérés útja", ["Egy ismert alkalmazás rétegei és egy számozott kérésút.", "Egy valódi API-kérés a böngésző fejlesztői eszközeiben.", "A prototípus szabályai rétegenként."],
          "A fejlesztői eszközök megnyitása: Windowson F12 vagy Ctrl+Shift+I, macOS-en Cmd+Option+I; a Network fülön a Fetch/XHR szűrő. Ha valaki nem talál JSON-választ, egy időjárás- vagy menetrendoldal jó választás. Ellenőrizd, hogy a jogosultság mindenkinél a szerveroldalra kerül.")

# --- 6. egység ---
d.szakasz("06", "A könyv útja", "Hogyan jut el egy ötlet biztonságosan az üzemeltetésig?",
          ["Elhelyez egy fejlesztési lépést a könyv útján, és megtalálja a részletesen tárgyaló fejezetet"],
          "Egységcél. Kérdezd meg: milyen lépések maradtak ki a nyitó történetből? Gyűjtsd össze őket, és a következő dián vesd össze az úttal.")

s = d.tartalom("06 · Az út", "Az ötlettől az üzemeltetésig, hét lépésben", """Megfogalmazzuk, mit akarunk (7. fejezet) – jóváhagyjuk (7.) – megtervezzük (8.) – rétegenként megírjuk és teszteljük (9–13.) – más is átnézi (6., 14., 15.) – kiadjuk (15–16.) – üzemeltetjük és tanulunk (4., 16–18.). Alatta az alapok: a modell és a prompt (2.), az eszköz és a környezet (3.), az ágenssel végzett munka rendje (4.), a módszertan és a jóváhagyások (5.), a verziókezelés (6.). A zöld pontokon ember dönt. A szürke címkék az 5. alkalom rövid jelölései – most csak mutasd meg, hogy léteznek.
Térj vissza a nyitó esethez: a valódi naptárban egy írásos követelmény, egy projektszabály és egy teszt zárja ki a hibát – az 1., a 3. és a 4. lépés eredménye.""")
d.kep(s, str(KEP / "munkafolyamat.png"), y=1.45, h=3.9)
d.kulcs(s, "Ha a leírás nem tartható, nem az ágens dönt csendben: a leírás módosul, és újra jóváhagyják.", y=5.6)

s = d.tartalom("06 · Alapelvek", "Hét alapelv, amely nem alku tárgya", """A mintaprojekt hét alapelve tartja egyben az utat; csak a csapat közös döntésével változhatnak. A projekt története is ezt a rendet követi: előbb a specifikáció, utána a terv, csak ezután a kód. Amikor a megrendelő menet közben a közös karbantartás mellett döntött, ez is új, jóváhagyott leírásként érkezett, nem csendes kódmódosításként.""")
d.kartyak(s, [("Munka", ["1. a specifikáció az elsődleges termék", "2. ellenőrizhetőség nélkül nincs kész", "3. kis lépések", "4. független ellenőrzés"]),
              ("Védelem", ["5. személyes adat nem kerül naplóba és nyilvános felületre", "6. hozzáférhetőség", "7. legkisebb jogosultság: az ágensnek nincs éles hozzáférése"])], y=1.6, h=3.3, szin=[KEK, NARANCS], meret=14)
d.kulcs(s, "Az út nem bürokrácia az ágens körül, hanem a gyorsaság biztonságos kerete.", y=5.15)

ellenorzo("06", "Mi történik, ha megvalósítás közben kiderül, hogy a jóváhagyott leírás nem tartható?",
          ["a leírás módosul, és a jóváhagyó újra dönt róla", "az ágens a legjobb belátása szerint eltér a leírástól", "a fejlesztő a kódban dönt, és egy megjegyzésben jelzi", "a funkciót szó nélkül elhagyjuk"],
          "Helyes válasz: A. Magyarázat: az eltérésről nem az ágens dönt csendben; a visszacsatolás a leírást is módosíthatja, utána újra jóváhagyják. Kapcsold a mintaprojekt közös karbantartásos változáskéréséhez.")

gyakorolj(6, "Összevetés a valódi naptárral és a könyv útjával", ["Összevető táblázat a két körről.", "A valódi időkezelés és tesztje a GitHubon.", "Melyik lépés hiányzott az első körből?"],
          "A mintaprojekt fájljait a böngészőben, a GitHubon nézik meg (m10-kesz címke); git nem kell hozzá. A várt válasz: az első körből hiányzott a leírás, a jóváhagyás, a teszt és az átnézés.")

# Módszer
s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A lépések a kézikönyv összefoglaló dobozából valók. Kérd meg a résztvevőket, hogy válasszanak ki egyet, amelyet a saját munkájukban holnaptól másképp csinálnak.")
lep = [("1 Munkamód", "nevezd meg"), ("2 Lehetséges kár", "felfedező, standard vagy kritikus"), ("3 Kötelező lépések", "írás, ellenőrzés, jóváhagyás"), ("4 Mérés", "ne a benyomás"),
       ("5 Képességhatár", "leírás, szabály, teszt"), ("6 Jogosultság", "titok és éles adat elérhetetlen"), ("7 Rétegek", "minden szabálynak egy helye"), ("8 Átlépés", "prototípusból jóváhagyott leírással")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, ZOLD, NARANCS, KEK])
d.kulcs(s, "A kód előállítása olcsó lett; a jó döntés és a megbízható ellenőrzés nem.", y=5.5)

# Ismétlés és önellenőrzés
s = d.tartalom("Zárás", "Ismétlés és önellenőrzés", """Ez az első fejezet, ezért korábbi fejezetekből nincs ismétlés; a kérdések a fejezet egészét fogják össze. Megoldások: 1. Az, hogy átnézi-e valaki. 2. Más feladat és más résztvevők. 3. Felnagyítja a meglévő erősségeket és gyengeségeket. 4. A modell a határon kívül is magabiztos; teszt és átnézés kell. 5. A támadó előre lefoglalhatja a nevet. 6. Standard, illetve kritikus (személyes adat). 7. Prototípusból csak jóváhagyott leírással lesz termék. 8. Mert a kérés gomb nélkül is elküldhető; a jogosultságról a szerveroldal dönt.""")
d.oldalkartya(s, "Gondold végig", ["Mitől vibe coding a vibe coding?", "Hogyan fér össze +55,8% és −19%?", "Mit jelent, hogy az MI erősítő?", "Miért veszélyes az egyenetlen határ?", "Miért támadható a csomaghallucináció?", "Exportmező vagy nyilvános e-mail: melyik munkamód?", "Mi az átlépés szabálya?", "Miért nem elég elrejteni a gombot?"], x=0.95, y=1.45, w=11.45, h=4.2, meret=13.5)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/01.html", y=5.8)

# Összegző feladat
s = d.tartalom("Zárás", "Összegző feladat és tanulási napló", f"Gyakorlat: {LAB}#sec-labor-01-osszegzo · A „Találd meg a hibát” feladat: {LAB}#sec-labor-01-hiba. Ha marad idő, a hibakereső feladatot közösen beszéljétek meg: a kód, az asszisztens bizonyíték nélküli állítása és a „tedd rendbe egy kicsit” kérés is hibás.",
               lead="Egyoldalas átlépési javaslat: a havi nézet prototípusból termékké válik.")
d.kartyak(s, [("Az átlépési javaslat", ["munkamód és indoklás", "nyitott kérdések és döntéshozóik", "a hét lépés erre a funkcióra szabva", "mit tartasz meg a prototípusból"]),
              ("Találd meg a hibát", ["a napot az időpont első tíz karaktere adja", "„teszteltem, minden működik” bizonyíték nélkül", "„tedd rendbe egy kicsit, és mehet”"]),
              ("Tanulási napló", ["mit kértem?", "hol tévedett az asszisztens?", "mit csinálnék másképp?"])], y=1.95, h=3.4, szin=[KEK, PIROS, TURKIZ], meret=13.5)

# Források
s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Karpathy: bejegyzés az X platformon (2025. február 2.) · Willison: Not all AI-assisted programming is vibe coding (2025) · The New Stack: agentic engineering (2026)",
     "Peng et al.: The Impact of AI on Developer Productivity (2023) · Dell'Acqua et al.: Navigating the Jagged Technological Frontier (HBS WP 24-013, 2023)",
     "Becker et al.: Measuring the Impact of Early-2025 AI … (METR, 2025) · METR: We are Changing our Developer Productivity Experiment Design (2026)",
     "DORA: Accelerate State of DevOps 2024; State of AI-assisted Software Development 2025; AI Capabilities Model",
     "Veracode: 2025 GenAI Code Security Report · Spracklen et al.: We Have a Package for You! (USENIX Security 2025) · GitGuardian: State of Secrets Sprawl 2026",
     "Dijkstra: On the role of scientific thought (EWD447, 1974) · Parnas: On the Criteria to Be Used in Decomposing Systems into Modules (CACM, 1972) · Anthropic: Effective context engineering for AI agents (2025)",
     "OWASP Top 10 for LLM Applications 2025 · Shen és Tamkin: How AI Impacts Skill Formation (2026) · Fortune: a Replit-eset (2025) · Claude Code: Permission modes",
     "Mintaprojekt: docs/alapelvek.md, specs/001–006, web/src/ido.ts és tesztje (m10-kesz)"], meret=12.5, ter=5)

d.ment(KI / "01-vibe-coding.pptx")
print("kész:", len(d.prs.slides), "dia")
