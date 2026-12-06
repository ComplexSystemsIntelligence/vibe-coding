#!/usr/bin/env python3
"""Az 5. modul diasora: Szoftverfejlesztési módszertanok ágenssel (óravázlat-szerkezet: egységenként cél, tartalom, ellenőrzés, gyakorlás)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/05-modszertanok.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú fejlesztésig · 5. modul")


def celdia(szam, cim, kerdes, eredmeny, jegyzet):
    d.szakasz(szam, cim, kerdes, [eredmeny], jegyzet)


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevkep):
    betuk = "ABCD"
    s = d.tartalom(rovat, "Ellenőrizd magad", f"Kérdezd meg a csoportot, adj fél percet, majd szavaztass. Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevkep}", lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.78
        d.doboz(s, 0.95, y, 11.45, 0.64, SZURKE)
        t = d.tb(s, 1.1, y, 0.5, 0.64, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.65, y, 10.6, 0.64, v, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.kulcs(s, f"Több kérdés: {WEB}/oktatas/tesztek/05.html", y=5.55)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 5. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Alapfeladat", mit, x=0.95, y=2.0, w=11.45, h=3.2, meret=15)
    d.kulcs(s, "Ellenőrzés a feladat végén: „Ezt kell látnod”. Aki kész, a bővítő feladattal folytatja.", y=5.45)


# --- nyitás -------------------------------------------------------------------
d.cimdia("Szoftverfejlesztési módszertanok ágenssel", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 5. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/05-modszertanok.html\nGyakorlat: {LAB}\nKiindulás: m05-start · Mintamegoldás: m05-kesz (docs/tortenetterkep.md, docs/backlog.md, docs/kanban-tabla.md, docs/definition-of-done.md).\nEz a modul vezeti be a könyv közös jelöléseit: F0–F7, J1–J5, R0–R2. A további modulok mind ezekre hivatkoznak, ezért szánj időt a 4–6. egységre.")

s = d.tartalom("Nyitó eset", "A kód elkészült. A szoftver nem.", """Meséld el szakszavak nélkül: négy hallgató, mindenki elindít egy-egy ágenst, ketten kettőt is. Szerdára hat kész változtatás vár átnézésre, pénteken egyetlen új funkció sem működik a közös változatban: az átnézők nem győzték, két változtatás ugyanazt a fájlt írta át, és a jóváhagyás menetét két ágens kétféleképpen valósította meg. Kérdezd meg: mi volt a szűk keresztmetszet? Tipikus első válasz: „kevés volt az ágens” – a valódi ok a közös leírás és az átnézési kapacitás hiánya.""",
               lead="Ahol a kódírás olcsó, ott a közös szándék, az ellenőrzés és a visszacsatolás lesz drága.")
d.nagyszamok(s, [("6", "változtatás vár átnézésre", "szerdára"), ("0", "új funkció a közös változatban", "a pénteki bemutatón"), ("2", "eltérő jóváhagyási menet", "közös leírás nélkül")], y=2.3, h=2.7)
d.kulcs(s, "A módszertan nem lassít: megmondja, hol a szűk keresztmetszet.", y=5.3)

s = d.tartalom("Napirend", "Hat egység: cél, tartalom, ellenőrzés, gyakorlás", "Mutasd meg az utat: minden egység egy tanulási eredményhez tartozik, a végén ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata. Jelezd előre, hogy az 5. és a 6. egység a könyv közös jelöléseit vezeti be.")
for i, (a, b) in enumerate([("01", "Életciklusmodellek"), ("02", "Agilis ritmus: Scrum és Kanban"), ("03", "TDD, BDD, SDD"), ("04", "DevOps és DORA-mérőszámok"), ("05", "Keretmodell: fázisok, jóváhagyások"), ("06", "Kockázat, indíthatóság, készültség")]):
    y = 1.45 + i * 0.68
    d.doboz(s, 0.87, y, 7.2, 0.55, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.55, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 5.8, 0.55, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Ritmus egységenként", ["olvasd: rövid magyarázat", "ellenőrizd: egy kérdés", "gyakorold: n. feladat", "a végén: összegző feladat, napló"], x=8.4, y=1.45, w=4.0, h=3.9, meret=14)

# --- 1. egység ---------------------------------------------------------------
celdia("01", "Életciklusmodellek", "Milyen sorrendben és milyen visszacsatolással követik egymást a tevékenységek?",
       "Összehasonlítja a fő életciklusmodelleket, és a helyzethez illőt választja.",
       "Kérdezd meg: ki hallott már a vízesésmodellről, és mit gondol róla? A legtöbben Royce-nak tulajdonítják – ez lesz a fordulópont.")

s = d.tartalom("01 · Modellek", "Amit Royce valójában írt – és mikor melyik modell illik", """Royce 1970-es cikkének első ábrája egymást követő lépéseket mutat, a szöveg azonban ezt kockázatosnak nevezi: a hibák csak a tesztelésnél derülnek ki. Visszacsatolást, kétszeri (előbb kísérleti) megvalósítást, tervezett tesztelést és megrendelői bevonást javasolt; a „vízesés” szó nem szerepel a cikkben. V-modell: a bal ág minden szintjéhez ellenőrzés tartozik. Spirál: előbb a legnagyobb kockázat. Agilis kiáltvány: a bal oldali értékeket többre tartjuk, a jobb oldaliaknak is van értéke. Ágenssel a kísérleti változat olcsó lett, a követelmény–teszt pár pedig felértékelődött.""",
               lead="Két kérdés választ modellt: mennyire ismert a cél, és mennyibe kerül egy későn felfedezett hiba?")
d.tablazat(s, ["Helyzet", "Illő modell", "Miért"], [["tanúsítandó, szabályozott rendszer", "V-modell, iteratív elemekkel", "igazolt ellenőrzés minden követelményhez"], ["kutatási prototípus", "rövid kísérleti körök", "a kérdés még nyitott"], ["termékfejlesztés, változó igények", "agilis (Scrum, Kanban)", "a használatból tanulunk"], ["nagy kockázatú új technológia", "spirál", "előbb a legbizonytalanabb rész"]], y=2.15, oszlop=[3.6, 3.4, 4.45], meret=13, sormag=0.55)
d.kulcs(s, "A modellt nem a név választja ki, hanem a cél bizonytalansága és a hiba ára.", y=5.25)

ellenorzo("01 · Ellenőrzés", "Mit javasolt Winston Royce 1970-es, a vízesésmodell forrásaként idézett cikke?",
          ["a lépések szigorú, visszalépés nélküli egymásutániságát, előzetes teljes tervezéssel", "visszacsatolást, kétszeri (előbb kísérleti) megvalósítást és a megrendelő bevonását", "kéthetes iterációkat, napi egyeztetést és rendszeres visszatekintést", "a tesztelés elhagyását a részletes dokumentáció javára"], 1,
          "A lineáris olvasat a cikk első ábrájának későbbi leegyszerűsítése.", "a vízesés Royce javaslata volt.")
gyakorolj(1, "Életciklusmodell választása", ["Három helyzet: kutatási kísérlet, gyógyszeradagoló, rendezvénynaptár", "Saját választás a két döntő kérdéssel", "Az ágens ördögügyvédként érvel az ellenkezője mellett"],
          "Figyelj arra, hogy a hallgató előbb maga döntsön, és csak utána kérdezze az ágenst; a cél a saját érvelés, nem az ágens válaszának átvétele.")

# --- 2. egység ---------------------------------------------------------------
celdia("02", "Agilis ritmus: Scrum és Kanban", "Mit építünk, milyen sorrendben – és hol torlódik a munka?",
       "Alkalmazza a Scrum és a Kanban alapelemeit, felhasználói történetekből backlogot ír, és kijelöli az ágens helyét.",
       "Kérdezd meg: mi a különbség egy feladatlista és egy rendezett backlog között? A válasz: a sorrend és a gazdája.")

s = d.tartalom("02 · Történet, Scrum, Kanban", "Felhasználói történet, backlog, WIP-korlát", """Felhasználói történet: szerepként szeretném …, hogy …; INVEST (független, megtárgyalható, értéket ad, becsülhető, kicsi, tesztelhető). Történettérkép: vízszintesen a felhasználó útja, függőlegesen a kiadások; MoSCoW: kell, kellene, lehetne, most nem. Scrum Guide 2020: három felelősség, öt esemény, három termék három vállalással (termékcél, iterációcél, Definition of Done). A Definition of Ready nem a Scrum Guide része, a gyakorlatban kialakult kiegészítés. Kanban: hat gyakorlat, WIP-korlát. Little törvénye: átfutási idő = folyamatban lévő munka / átbocsátás. A GitHub-projekt korlátja csak jelzés. Futó eset: a rendezvénynaptár térképe hét tevékenységgel, a backlog huszonkét történettel és „Most nem” listával.""")
d.kep(s, str(KEP / "kanban-tabla.png"), x=0.95, y=1.5, w=7.4, h=3.9)
d.oldalkartya(s, "Az ágens a ritmusban", ["történetet bont, kritériumot javasol: igen", "párhuzamos munkamenet: az átnézéshez igazítva", "sorrend, prioritás: nem – a termékgazdáé", "visszatekintés: szabály- és hookjavaslat"], x=8.6, y=1.5, w=3.8, h=3.9, meret=12.5)
d.kulcs(s, "Ágenssel a korlát az átnézési kapacitáshoz igazodik, nem a gépekhez.", y=5.6)

ellenorzo("02 · Ellenőrzés", "Mi történik Little törvénye szerint, ha az átnézés átbocsátása változatlan, de a csapat kétszer annyi munkát indít párhuzamosan?",
          ["az átfutási idő a felére csökken", "az átbocsátás megduplázódik", "az átlagos átfutási idő nagyjából megduplázódik", "semmi nem változik, mert az ágens dolgozik"], 2,
          "Átfutási idő = folyamatban lévő munka / átbocsátás.", "több ágens több kész funkciót jelent.")
gyakorolj(2, "Történettérkép, backlog és tábla", ["Térkép a projektleírásból, az első szelet végigfut", "Backlog MoSCoW-prioritással, független átnézés új munkamenetben", "GitHub-projekt: oszlopok, korlátok, automatizmusok"],
          "A tipikus hiba: a térkép gerince technikai réteg (adatbázis, API, felület) lesz a felhasználói út helyett. Kérdezz rá: mit tud a termékgazda az első szeleten végigpróbálni?")

# --- 3. egység ---------------------------------------------------------------
celdia("03", "TDD, BDD, SDD", "Hogyan rögzítjük előre, mit várunk – lépésre, történetre, funkcióra?",
       "Elhelyezi a tesztvezérelt, a viselkedésvezérelt és a specifikációvezérelt fejlesztést egy változtatás életében.",
       "Kérdezd meg: írt-e már valaki tesztet a kód előtt? Mi volt nehéz benne?")

s = d.tartalom("03 · Egymásba ágyazva", "Funkció – történet – lépés", """SDD: egy funkció elsődleges terméke a specifikáció (Spec Kit: alapelvek, specifikáció, tisztázás, terv, feladatok, megvalósítás); a könyv a spec-anchored szintet követi. BDD (North, 2006): a viselkedés Given–When–Then példákban. TDD (Beck): piros, zöld, átszervezés. Ágenssel a bukó tesztet ember nézi át, és a jóváhagyott tesztet a zöld eredmény kedvéért tilos átírni; ha hibás, az ágens megáll és jelez. Futó eset: a rendezvénynaptár első specifikációja követelményenként Given–When–Then kritériummal, a tesztek nevében a követelmény azonosítója.""")
d.tablazat(s, ["Módszer", "Mit rögzít előre?", "Elsődleges termék", "Lépték"], [["SDD", "mit és miért, nem-célok", "specifikáció, terv, feladatlista", "funkció"], ["BDD", "viselkedés példákon", "Given–When–Then", "történet"], ["TDD", "a következő kis lépést", "bukó teszt", "lépés"]], y=1.6, oszlop=[1.6, 3.6, 4.0, 2.25], meret=13, sormag=0.55)
d.kod(s, "Elfogadási kritérium", ["Adott  egy beküldött rendezvény,", "amikor a jóváhagyó indoklással visszaküldi,", "akkor  nem jelenik meg a nyilvános naptárban,", "és     a szervező látja az indoklást."], y=4.0, w=7.4, h=1.6, meret=12)
d.oldalkartya(s, "Buktató", ["a specifikáció nem új vízesés:", "egy funkcióról szól,", "mélysége a kockázattal arányos"], x=8.6, y=4.0, w=3.8, h=1.6, meret=12.5)

ellenorzo("03 · Ellenőrzés", "Hogyan viszonyul egymáshoz az SDD, a BDD és a TDD?",
          ["versengő módszerek, egy projektben csak egy használható", "egymásba ágyazódnak: funkció – történet – lépés", "mindhárom ugyanazt a dokumentumot állítja elő", "a TDD a legfelső szint, az SDD a legalsó"], 1,
          "Az SDD a mit és miért, a BDD a miből látszik, a TDD a lépésenkénti kikényszerítés.", "választani kell közülük.")
gyakorolj(3, "Elfogadási kritérium és tesztsorrend", ["Három Given–When–Then kritérium: szokásos, szélső, tiltott eset", "Az ágens átnézi, és levezeti a tesztek sorrendjét", "Kód nincs; a nyitott kérdés a termékgazdáé"],
          "Ellenőrizd, hogy minden kritérium egyetlen ellenőrizhető állítás-e; a túl tág kritérium a leggyakoribb hiba.")

# --- 4. egység ---------------------------------------------------------------
celdia("04", "DevOps és DORA-mérőszámok", "Hogyan jut el a változtatás élesbe – és honnan tudjuk, hogy jól megy?",
       "Megmagyarázza a DevOps és a folyamatos szállítás elveit, és a szállítást DORA-mérőszámokkal értékeli.",
       "Kérdezd meg: hogyan mérnéd, hogy az ágens tényleg gyorsít-e? A kódsorok száma a tipikus első ötlet – ezt fogjuk szétszedni.")

s = d.tartalom("04 · DORA", "Öt mérőszám – és amit nem érdemes mérni", """CI: minden változtatáson ugyanaz az automatikus ellenőrzés; folyamatos szállítás: a közös változat mindig kiadható. A DORA-készlet 2024 óta öt mutató két csoportban. DORA 2024: az MI-használat növekedése az átbocsátás 1,5%-os és a stabilitás 7,2%-os becsült csökkenésével járt együtt. DORA 2025 (közel 5000 válaszadó): 90% használ MI-t; az átbocsátással pozitív, a stabilitással negatív a kapcsolat – az MI felerősítő. Thoughtworks Radar 2026: a kódsorok és a pull requestek száma, az MI által írt kód aránya és a tokenszám mint termelékenységi mutató – „tartózkodj tőle” (Hold).""")
d.tablazat(s, ["Csoport", "Mutató", "Mit mér?"], [["Átbocsátás", "változás átfutási ideje", "commit → éles telepítés"], ["", "telepítési gyakoriság", "telepítések egy időszakban"], ["", "helyreállítás hibás telepítés után", "mennyi idő alatt áll helyre"], ["Instabilitás", "változtatási hibaarány", "azonnali beavatkozást igénylő telepítések"], ["", "újramunka aránya (2024)", "nem tervezett, éles hiba miatti telepítések"]], y=1.55, oszlop=[2.2, 3.9, 5.35], meret=13, sormag=0.5)
d.kulcs(s, "Ha egy mutató cél lesz, megszűnik jó mutató lenni (Goodhart).", y=4.85)

ellenorzo("04 · Ellenőrzés", "Mi a DORA 2025-ös jelentésének fő megállapítása az MI-ről?",
          ["az MI minden szervezetben javítja a stabilitást", "az MI-használat nincs kapcsolatban a szállítással", "az MI kiváltja a verziókezelést", "az MI felerősítő: a jól működő szervezet erősségeit és a küszködő gyengeségeit is felnagyítja"], 3,
          "Az átbocsátással pozitív, a stabilitással negatív a kapcsolat.", "az MI önmagában javítja a szállítást.")
gyakorolj(4, "Szállítási mutatók egy valódi tárolóból", ["A mintaprojekt címkéi mint kiadások", "Commitszám, átfutási idő, javítások kiadásonként – csak olvasva", "Egy szám kézi ellenőrzése; a hiányzó adatok listája"],
          "Figyelj arra, hogy az ágens ne becsüljön hiányzó adatot (például éles telepítési időt); a mintaprompt ezt tiltja.")

# --- 5. egység ---------------------------------------------------------------
celdia("05", "Keretmodell: fázisok és jóváhagyások", "Hogyan áll össze a módszertanokból egyetlen munkarend?",
       "A háromrétegű keretmodellt, a fázisokat (F0–F7) és a jóváhagyási pontokat (J1–J5) egy projektre alkalmazza.",
       "Ez a modul legfontosabb egysége: a jelöléseket a könyv végéig használjuk. Kérdezd meg: ki dönt arról nálatok, hogy egy változtatás bekerülhet-e a közös változatba?")

s = d.tartalom("05 · Keretmodell", "Három réteg, nyolc fázis", """Agilis ritmus (hét): mit építünk, milyen sorrendben. Specifikációvezérelt mag (óra, nap): hogyan készül el ellenőrizhetően – F1–F4. DevOps-szállítás (perc): hogyan jut élesbe, mit tanulunk – F5–F7. Az F0 az alapozás, ide tér vissza a tanulság. Az F3 ismétlődő kör: piros teszt, kód, zöld teszt, commit. Vezesd végig az ábrán egy történet útját balról jobbra, majd a visszacsatolást.""")
d.kep(s, str(KEP / "keretmodell.png"), y=1.45, h=4.0)
d.kulcs(s, "F0 alapozás · F1 specifikáció · F2 terv · F3 megvalósítás · F4 átnézés · F5 CI és beolvasztás · F6 kiadás · F7 üzemeltetés", y=5.6)

s = d.tartalom("05 · Jóváhagyások", "Öt emberi döntés – és ami kikényszeríti őket", """Minden pontnál pontosan egy ember felel. A J4 kettős: az átnézés a mag része (ember dönt a helyességről), a beolvasztás a szállítás kapuja (csak zöld CI-vel); egyik sem pótolja a másikat. Tipikus tévképzet: a zöld CI jóváhagyás. Buktató: a jóváhagyás mint pecsét – átolvasatlan szövegre adott igen. Futó eset: a beküldés és jóváhagyás története J1-től J4-ig, majd a közös karbantartásról szóló döntés mindhárom rétegen átfutott.""")
d.tablazat(s, ["Pont", "Lezárja", "Ki dönt", "Mi kényszeríti ki"], [["J1 specifikáció", "F1", "termékgazda", "jóváhagyó és dátum a fejlécben"], ["J2 terv", "F2", "vezető fejlesztő", "megvalósítás csak jóváhagyott tervből"], ["J3 commit", "F3, lépésenként", "a commit szerzője", "hook: piros teszttel nincs „kész”"], ["J4 átnézés és beolvasztás", "F4–F5", "átnéző", "védett fő ág: jóváhagyás + zöld CI"], ["J5 kiadás", "F6", "kiadásért felelős", "kiadást csak ember hoz létre"]], y=1.6, oszlop=[3.0, 1.9, 2.5, 4.05], meret=12.5, sormag=0.52)
d.kulcs(s, "Ami csak kérés, az a határidő szorításában elmarad: minden jóváhagyáshoz kikényszerítő eszköz tartozik.", y=4.95)

ellenorzo("05 · Ellenőrzés", "Miért áll a J4 két fázis (F4 és F5) határán?",
          ["mert két ágens adja egymás után", "mert az átnézés a mag része, a beolvasztás a szállítás kapuja – a kettő együtt adja", "mert a J4 csak felfedező munkánál kötelező", "mert a zöld CI kiváltja az emberi átnézést"], 1,
          "Az ember a helyességről dönt, a CI azt ellenőrzi, amire teszt van.", "zöld CI = jóváhagyás.")
gyakorolj(5, "Egy történet útja a fázisokon", ["Egy backlogtétel útja F1-től F6-ig, három rétegben", "Minden jóváhagyási pontnál: döntéshozó és kikényszerítő eszköz", "Mi változna, ha kétszer annyi ágens futna?"],
          "Kérdezz rá arra a pontra, ahol az ágens nem nevezett meg kikényszerítő eszközt – ez a leggyakoribb hiány.")

# --- 6. egység ---------------------------------------------------------------
celdia("06", "Kockázat, indíthatóság, készültség", "Mennyi folyamat kell egy változtatáshoz – és mikor kezdhető, mikor kész?",
       "Egy feladatot kockázati osztályba (R0–R2) sorol, és megfogalmazza az indíthatóság és a készültség feltételeit.",
       "Az 1. modul munkamódjai (felfedező, standard, kritikus) itt kapnak pontos tartalmat. Kérdezd meg: mi a legrosszabb, ami egy naptáralkalmazásban történhet?")

s = d.tartalom("06 · Osztályok", "R0 felfedező, R1 standard, R2 kritikus", """R0: tanulás, ötletpróba, prototípus; rövid célleírás, külön ág, a fő ágra nem kerül. R1: átlagos funkció, hibajavítás; F1–F6, J1–J5, friss ágens és egy emberi átnéző. R2: jogosultság, hitelesítés, személyes adat, adatszerkezet, külső rendszer, nyilvános végpont; teljes út, két átnéző (egyik biztonsági), biztonsági jóváhagyás a J1-nél, a J2-nél és a J4-nél, kipróbált visszaállítás. Az osztály a feladathoz tartozik; a J1-nél a termékgazda és a vezető fejlesztő rögzíti; bizonytalanságnál a magasabb. Buktató: a túl jól sikerült prototípus.""")
d.kep(s, str(KEP / "kockazati-osztalyok.png"), y=1.45, h=3.55)
d.kulcs(s, "DoR (J1–J2): történet, osztály, elfogadási kritérium, nem-célok, jóváhagyott terv. DoD (J3–J5): teszt, zöld, átnézés, dokumentáció.", y=5.25)

ellenorzo("06 · Ellenőrzés", "Egy változtatás egységgazdák számára szerepkörök kiosztását teszi lehetővé. Melyik osztályba tartozik?",
          ["R0, mert kicsi", "R1, mert csak egy új űrlap", "R2, mert jogosultságot érint", "nem kell osztályba sorolni"], 2,
          "Az osztályt a lehetséges kár dönti el, nem a méret.", "a kis változtatás mindig alacsony kockázatú.")
gyakorolj(6, "Kockázati osztály, indíthatóság, készültség", ["Három tétel besorolása a két döntő kérdéssel", "docs/definition-of-done.md: minden feltétel mellett az ellenőrző", "Mi kerülhet később hookba vagy CI-ba?"],
          "A tipikus hiba az ellenőrizhetetlen feltétel („jó minőségű kód”). Kérdezd: milyen bizonyíték dönti el, hogy teljesült?")

# --- zárás ---------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából. Kérdezd meg: melyik lépés emberi döntés, és kié?")
lep = [("1 Életciklus", "a helyzethez"), ("2 Láthatóvá tenni", "térkép, backlog, tábla"), ("3 WIP-korlát", "az átnézéshez"), ("4 Előbb a szándék", "SDD, BDD, TDD"),
       ("5 Fázisok, jóváhagyások", "F0–F7, J1–J5"), ("6 Arányosítás", "R0–R2"), ("7 Közös feltételek", "DoR, DoD"), ("8 Mérés, tanulság", "DORA, a tanulság beépítése")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.1, meret=12)
d.folyam(s, lep[4:], y=3.4, h_fej=0.62, h_test=1.1, meret=12, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "A kód olcsó lett; a szándék, az ellenőrzés és a tanulás nem.", y=5.5)

s = d.tartalom("Ismétlés", "Amire ez a modul épül", "Négy korábbi szakasz; kérdezz rá röviden mindegyikre. Válaszok: a munkamódot a lehetséges kár választja ki (1); a könyv munkafolyamata szavakban (1); a munkaciklus: felderítés, terv, megvalósítás, ellenőrzés, rögzítés – a terv akkor hagyható el, ha a változás egy mondatban leírható (4); a meggyőző hangvétel nem ellenőrzés, bizonyítékot kérünk (2).")
d.kartyak(s, [("1. fejezet", ["Munkamódok", "Mi választja ki a munkamódot?"]), ("1. fejezet", ["A könyv munkafolyamata", "Milyen lépésekből áll?"]),
              ("4. fejezet", ["A munkaciklus", "Mikor hagyható el a terv?"]), ("2. fejezet", ["Ellenőrizhető kimenet", "Mit kérünk állítás helyett?"])], y=1.6, h=3.0, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=13)

s = d.tartalom("Összegző feladat", "Egy kis saját projekt teljes munkarendje", f"Gyakorlat: {LAB}#sec-labor-05-osszegzo. A tanulási napló kérdései a gyakorlat végén. Leadandó: egy dokumentum az életciklussal, a térképpel és a backloggal, két tétel elfogadási kritériumaival, a DoR- és DoD-listával, egy R2-es tétel útjával és a mérési tervvel.",
               lead="Életciklus, backlog, kritériumok, DoR és DoD, egy R2-es tétel útja, mérés – egy dokumentumban.")
d.oldalkartya(s, "Amiről ember dönt", ["prioritás és sorrend", "kockázati osztály", "WIP-korlát", "minden jóváhagyási pont"], x=0.95, y=2.1, w=11.45, h=2.9, meret=15)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/05.html", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Royce (1970) · Forsberg és Mooz (1991) · Larman és Basili (2003) · Boehm (1988) · Manifesto for Agile Software Development (2001)",
     "Schwaber és Sutherland: The Scrum Guide (2020) · Scrum Guide Expansion Pack (2025) · Cohn (2004) · Wake: INVEST (2003) · Patton (2014) · Clegg és Barker (1994)",
     "Anderson: Kanban (2010) · Kanban University: The Official Kanban Guide · Little (1961)",
     "Beck (2002) · North (2006) · Adzic (2011) · GitHub Spec Kit · Böckeler (2025) · Humble és Farley (2010)",
     "Forsgren, Humble, Kim: Accelerate (2018) · DORA: metrics, history, 2024 és 2025 jelentés, MI-képességmodell · Thoughtworks Radar (2026)",
     "Mintaprojekt: docs/tortenetterkep.md, docs/backlog.md, docs/kanban-tabla.md, docs/definition-of-done.md (m05-kesz)"], meret=13, ter=5)

d.ment(KI / "05-modszertanok.pptx")
print("kész:", len(d.prs.slides), "dia")
