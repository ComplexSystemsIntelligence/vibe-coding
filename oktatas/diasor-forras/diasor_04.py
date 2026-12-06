#!/usr/bin/env python3
"""A 4. modul diasora: Szoftverfejlesztési módszertanok ágenssel."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 4. modul")

d.cimdia("Szoftverfejlesztési módszertanok ágenssel", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 4. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/04-modszertanok.html\nGyakorlat: {WEB}/gyakorlat/laborok/04-modszertanok.html\nMintamegoldás: rendezvenynaptar, m04-start → m04-kesz; docs/tortenetterkep.md, docs/backlog.md, docs/kanban-tabla.md, docs/definition-of-done.md.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár történettérképet, backlogot, Kanban-táblát és közös készültségi meghatározást kap, és egy történet útját végigkövetjük a keretmodellen.")
for i, (a, b) in enumerate([("01", "Életciklusmodellek"), ("02", "Agilis ritmus: Scrum és Kanban"), ("03", "TDD, BDD, SDD"), ("04", "DevOps és DORA-mérőszámok"), ("05", "A háromrétegű keretmodell")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["életciklusmodellt választ a helyzethez", "Scrumot és Kanbant alkalmaz ágenssel", "elhelyezi a TDD-t, a BDD-t és az SDD-t", "érti a DORA-mérőszámokat", "a keretmodellt projektre alkalmazza"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A kód elkészült. A szoftver nem.", """Egy négyfős csapat hétfőn mindenkinek elindít egy ágenst, kettőnek kettőt is. Szerdára hat pull request vár átnézésre. Pénteken egyetlen funkció sincs a fő ágon: az átnézők nem győzték, két ág ugyanazt a fájlt írta át, és a jóváhagyás menetét két ágens kétféleképpen valósította meg, mert senki nem rögzítette, hogyan kell működnie. Nem kevés kód készült, hanem túl sok egyszerre, közös szándék és átnézési kapacitás nélkül.""",
               lead="Ahol a kódírás olcsó, ott a specifikáció, az ellenőrzés és a visszacsatolás lesz drága.")
d.nagyszamok(s, [("6", "pull request vár átnézésre", "szerdára"), ("0", "funkció a fő ágon", "a pénteki bemutatón"), ("2", "eltérő jóváhagyási menet", "közös specifikáció nélkül")], y=2.3, h=2.7)
d.kulcs(s, "A módszertan nem lassít: megmondja, hol a szűk keresztmetszet.", y=5.3)

d.szakasz("01", "Életciklusmodellek", "Milyen sorrendben és milyen visszacsatolással követik egymást a tevékenységek?",
          ["Összehasonlítja a vízesést, a V-modellt, az iteratív és az agilis fejlesztést", "Tudja, mit írt valójában Royce", "A helyzethez választ modellt"], "Szakasznyitó.")

s = d.tartalom("01 · Vízesés", "Amit Royce valójában írt (1970)", """Royce cikkének első ábrája egymást követő lépéseket mutat – ebből lett a vízesés. A szöveg azonban ezt a megvalósítást kockázatosnak nevezi, mert a hibák csak a tesztelésnél derülnek ki, amikor a javítás a tervezésig nyúlik vissza. Royce visszacsatolást, kétszeri (előbb kísérleti) megvalósítást, gondosan tervezett tesztelést és a megrendelő bevonását javasolta. A „vízesés” szó a cikkben nem szerepel.""")
d.kartyak(s, [("A szokásos olvasat", ["követelmény → terv → kód → teszt → átadás", "visszalépés nincs", "a megrendelő az elején és a végén", "", "**Royce szerint kockázatos.**"]),
              ("Royce javaslata", ["visszacsatolás a lépések között", "„csináld meg kétszer”: előbb kísérleti változat", "tervezett tesztelés, bevont megrendelő", "", "**Ágenssel a kísérleti változat olcsó.**"])], y=2.0, h=3.2, szin=[NARANCS, ZOLD], meret=13)
d.kulcs(s, "A V-modell öröksége: a bal ág minden eleméhez ellenőrzés tartozik – ma a követelmény–teszt pár.", y=5.45)

s = d.tartalom("01 · Választás", "Melyik modell mikor illik?", """V-modell: a bal ág bontja a rendszert, a jobb ág ellenőriz, minden szint párban (Forsberg és Mooz, 1991). Iteratív és inkrementális fejlesztés: jóval régebbi az agilisnál (Larman és Basili). Spirál: minden kör a legnagyobb kockázattal kezd (Boehm, 1988). Agilis kiáltvány (2001): a bal oldali értékeket többre tartjuk – a jobb oldaliaknak is van értéke.""")
d.tablazat(s, ["Helyzet", "Illő modell", "Miért"], [["tanúsítandó, szabályozott rendszer", "V-modell, iteratív elemekkel", "igazolt ellenőrzés minden követelményhez"], ["kutatási prototípus", "rövid kísérleti körök", "a kérdés még nyitott"], ["termékfejlesztés, változó igények", "agilis (Scrum, Kanban)", "a használatból tanulunk"], ["nagy kockázatú új technológia", "spirál", "előbb a legbizonytalanabb rész"]], y=2.0, oszlop=[3.6, 3.4, 4.45], meret=13, sormag=0.55)

d.szakasz("02", "Agilis ritmus: Scrum és Kanban", "Mit építünk, milyen sorrendben – és hol torlódik a munka?",
          ["Alkalmazza a Scrum és a Kanban alapelemeit", "A WIP-korlátot a szűk keresztmetszethez teszi", "Kijelöli az ágens helyét a ritmusban"], "Szakasznyitó.")

s = d.tartalom("02 · Scrum", "Scrum Guide 2020: három, öt, három", """Könnyűsúlyú keretrendszer összetett problémákhoz. A csapat jellemzően legfeljebb tíz fő. Az iteráció legfeljebb egy hónap, a napi egyeztetés tizenöt perc. Minden termékhez egy vállalás tartozik. 2025-ben megjelent egy kiegészítő anyag (Scrum Guide Expansion Pack), amely kíséri, nem váltja fel a 2020-as útmutatót, és külön foglalkozik az MI-vel.""")
d.kartyak(s, [("Felelősségek", ["termékgazda: érték, backlog", "fejlesztők: növekmény", "Scrum Master: a keret működése"]),
              ("Események", ["iteráció (sprint)", "iterációtervezés", "napi egyeztetés", "áttekintés", "visszatekintés"]),
              ("Termékek és vállalások", ["termékbacklog – termékcél", "iterációs backlog – iterációcél", "növekmény – Definition of Done"])], y=2.0, h=3.2, szin=[KEK, TURKIZ, ZOLD], meret=13)

s = d.tartalom("02 · Kanban", "WIP-korlát ott, ahol a szűk keresztmetszet van", """Anderson Kanban-módszere a meglévő folyamatból indul; hat általános gyakorlata: láthatóvá tenni, korlátozni a folyamatban lévő munkát, kezelni az áramlást, kimondani a szabályokat, visszacsatolni, közösen fejleszteni. Little törvénye: átfutási idő = folyamatban lévő munka / átbocsátás. Ha az átnézés nem gyorsul, több párhuzamos ág csak hosszabb átfutást ad. A GitHub-projekt oszlopkorlátja csak jelzés – a betartás csapatszabály.""")
d.kep(s, str(KEP / "kanban-tabla.png"), y=1.95, h=3.6)
d.kulcs(s, "Ágenssel a korlát az átnézési kapacitáshoz igazodik, nem a gépekhez.", y=5.75)

s = d.tartalom("02 · Ágens", "Mit tesz az ágens a ritmusba – és mit nem", """Backlogfinomítás: történetbontás a felhasználói út mentén, elfogadási kritérium javaslata. Becslés: a kódolás rövidül, az átnézés nem – a kapacitást az átnézésre is tervezni kell. Párhuzamos munka: külön munkapéldány (claude --worktree), de a határ az átnézés. Visszatekintés: a visszatérő hibából szabály, skill vagy hook.""")
d.tablazat(s, ["Az agilis ritmusban az ágens…", "Szabad?"], [["történetet bont, elfogadási kritériumot javasol", "igen"], ["ismétlődést, ellentmondást keres a backlogban", "igen"], ["a visszatekintés adataiból szabályt javasol", "igen, ember dönt"], ["eldönti a sorrendet és a prioritást", "nem"], ["indíthatónak nyilvánít egy tételt (J1)", "nem"]], y=2.6, oszlop=[8.2, 3.25], meret=13, sormag=0.48)

s = d.tartalom("02 · Futó eset", "A rendezvénynaptár backlogja és táblája", """docs/tortenetterkep.md: hét tevékenység a rendezvény útján, kiadásokra szeletelve; az első szelet végigfut a rögzítéstől a nyilvános naptárig. docs/backlog.md: termékcél, huszonkét történet MoSCoW-prioritással és kockázati osztállyal, „Most nem” lista, a végén nyomonkövetési táblázat. docs/kanban-tabla.md: mezők, oszlopok, korlátok, automatizmusok.""",
               lead="A backlog élő: a végén látszik, melyik tételt írta felül egy későbbi döntés.")
d.kod(s, "docs/backlog.md (részlet)", ["| B-01 | Szervezőként rögzíteni szeretném", "|      | a rendezvényt …        | M | R1 |", "| B-04 | Szervezőként be szeretném küldeni", "|      | jóváhagyásra …         | M | R2 |", "| B-06 | Látogatóként lista- és havi", "|      | nézetben böngésznék …  | M | R1 |", "", "Most nem: teremfoglalás · jegy ·", "ismétlődő rendezvény · hírlevél"], y=2.45, h=3.2, meret=12)
d.oldalkartya(s, "Indíthatóság és készültség", ["DoR: kockázati osztály, elfogadási kritérium, R1–R2-nél jóváhagyott SPEC (J1)", "DoD: REQ-hez teszt, zöld ellenőrzés, független átnézés (J4)", "kiadás: ember hozza létre (J5)"], y=2.45, h=3.2, meret=12.5)

d.szakasz("03", "TDD, BDD, SDD", "Hogyan rögzítjük előre, mit várunk – lépésre, történetre, funkcióra?",
          ["Leírja a piros–zöld–átszervezés ciklust ágenssel", "Given–When–Then elfogadási kritériumot ír", "Egymásba ágyazza a három módszert"], "Szakasznyitó.")

s = d.tartalom("03 · Egymásba ágyazva", "Funkció – történet – lépés", """SDD: a funkció elsődleges terméke a specifikáció; a Spec Kit lépései: alapelvek, specifikáció, tisztázás, terv, feladatok, megvalósítás. A könyv a spec-anchored szintet követi: a SPEC a kóddal együtt él. BDD (North, 2006): a viselkedés példákban. TDD (Beck): bukó teszt, emberi átnézés, zöld, átszervezés – a jóváhagyott tesztet a zöldért tilos átírni.""")
d.tablazat(s, ["Módszer", "Mit rögzít előre?", "Elsődleges termék", "A mintaprojektben"], [["SDD", "mit és miért, nem-célok", "SPEC, PLAN, TASKS", "specs/001-rendezvenyek/"], ["BDD", "viselkedés példákon", "Given–When–Then", "AC-001a … a SPEC 001-ben"], ["TDD", "a következő kis lépést", "bukó teszt", "teszt és commit REQ-hivatkozással"]], y=2.6, oszlop=[1.6, 3.2, 3.0, 3.65], meret=13, sormag=0.55)
d.kulcs(s, "A specifikáció nem új vízesés: egy funkcióról szól, és a kockázattal arányos mélységű.", y=5.0)

d.szakasz("04", "DevOps és DORA-mérőszámok", "Hogyan jut el a változtatás élesbe – és honnan tudjuk, hogy jól megy?",
          ["Megmagyarázza a folyamatos integrációt és szállítást", "Ismeri az öt DORA-mérőszámot", "Felismeri a félrevezető mutatókat"], "Szakasznyitó.")

s = d.tartalom("04 · DORA", "Öt mérőszám, két csoport", """Az Accelerate (2018) négy mutatót írt le. 2023-ban a helyreállítás átlagos ideje helyett a hibás telepítés utáni helyreállítás ideje került be; 2024-ben ötödikként az újramunka aránya, és a mutatók átbocsátás és instabilitás szerint csoportosultak (DORA, dora.dev).""")
d.tablazat(s, ["Csoport", "Mutató", "Mit mér?"], [["Átbocsátás", "változás átfutási ideje", "commit → éles telepítés"], ["", "telepítési gyakoriság", "telepítések egy időszakban"], ["", "helyreállítás hibás telepítés után", "mennyi idő alatt áll helyre"], ["Instabilitás", "változtatási hibaarány", "azonnali beavatkozást igénylő telepítések aránya"], ["", "újramunka aránya (2024)", "nem tervezett, éles hiba miatti telepítések aránya"]], y=2.3, oszlop=[2.2, 3.9, 5.35], meret=13, sormag=0.5)

s = d.tartalom("04 · MI", "Az MI felerősít – a jót és a rosszat is", """DORA 2024: az MI-használat növekedése a becslés szerint 1,5%-kal kisebb átbocsátással és 7,2%-kal kisebb stabilitással járt együtt. DORA 2025 (közel 5000 válaszadó): 90% használ MI-t; az átbocsátással már pozitív, a stabilitással továbbra is negatív a kapcsolat. A hét MI-képesség: világos MI-álláspont, egészséges adatkörnyezet, elérhető belső adat, erős verziókezelés, kis lépések, felhasználóközpontúság, minőségi belső platform.""")
d.nagyszamok(s, [("90%", "használ MI-t a munkájában", "DORA 2025"), ("7", "szervezeti képesség fordítja jó irányba az MI hatását", "DORA MI-képességmodell, 2025"), ("Hold", "kódsor, PR-szám, MI-kódarány mint termelékenységi mutató", "Thoughtworks Radar, 2026")], y=2.45, h=2.6)
d.kulcs(s, "Ha egy mutató cél lesz, megszűnik jó mutató lenni (Goodhart).", y=5.3)

d.szakasz("05", "A háromrétegű keretmodell", "Hogyan áll össze a módszertanokból egyetlen munkarend?",
          ["Megnevezi a három réteget és időléptéküket", "Elhelyezi a J1–J5 jóváhagyásokat", "Egy történet útját végigvezeti"], "Szakasznyitó.")

s = d.tartalom("05 · Keretmodell", "Három réteg, három időlépték", """Agilis ritmus (hét): mit építünk, milyen sorrendben. Specifikáció-vezérelt mag (óra, nap): hogyan készül el ellenőrizhetően. DevOps-szállítás (perc): hogyan jut élesbe, mit tanulunk belőle. A rétegeket a specifikáció és a verziókezelés köti össze; a tanulság a backlogba és a projektszabályokba tér vissza.""")
d.kep(s, str(KEP / "keretmodell.png"), y=1.85, h=3.85)

s = d.tartalom("05 · Jóváhagyások", "Öt emberi döntés a szándéktól a kiadásig", """A kockázati osztály dönti el, melyik kötelező: R0-nál a legtöbb elmarad, R2-nél mind kötelező, és két emberi átnéző kell. A J4 a mag és a szállítás határán áll: átnézés és zöld CI együtt.""")
d.tablazat(s, ["Jel", "Átmenet", "Ki dönt", "Mit néz?"], [["J1", "történet → SPEC", "termékgazda", "teljes, tesztelhető, nem-célok"], ["J2", "SPEC → PLAN", "vezető fejlesztő", "megközelítés, kockázat, lépésméret"], ["J3", "lépés → commit", "fejlesztő", "érti, indokolja; zöld tesztek"], ["J4", "PR → fő ág", "átnéző, védett ág", "SPEC szerint, biztonság, zöld CI"], ["J5", "fő ág → kiadás", "kiadásért felelős", "jegyzet, visszaállítás"]], y=2.3, oszlop=[0.9, 2.9, 3.0, 4.65], meret=13, sormag=0.5)

s = d.tartalom("05 · Futó eset", "Egy történet útja – és egy változás", """B-04, B-05 (beküldés, jóváhagyás) → SPEC 001 REQ-020…025, R2 (J1) → terv (J2) → tesztvezérelt lépések, feat(REQ-…) commitok (J3) → kapu (J4). Később a termékgazda a közös karbantartás mellett döntött: a backlogból két tétel kikerült, a SPEC 003 változáskérés felváltotta a követelményeket, a szállításban migráció érkezett, amelynek visszafordítása adatvesztéssel járhat.""",
               lead="A változás mindhárom rétegen átfut – egyiken sem csendben.")
d.folyam(s, [("Agilis", "B-04, B-05 kikerül; új tételek: témák, campusok, dokumentumok"), ("Mag", "SPEC 003 változáskérés, J1; új tesztek"), ("Szállítás", "0006-os migráció; visszaállítás tervezve"), ("Tanulság", "a backlog nyomonkövetési táblája mutatja az utat")], y=2.65, h_fej=0.62, h_test=1.5, meret=12.5, szinek=[KEK, NARANCS, ZOLD, TURKIZ])

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Életciklus", "a helyzethez"), ("2 Láthatóvá tenni", "térkép, backlog, tábla"), ("3 WIP-korlát", "az átnézéshez"), ("4 Előbb a szándék", "SDD, BDD, TDD"),
       ("5 Kapun át", "zöld CI, emberi jóváhagyás"), ("6 DORA-mérés", "nem aktivitás"), ("7 Visszaépíteni", "szabály, skill, hook")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12.5)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A kód olcsó lett; a szándék, az ellenőrzés és a tanulás nem.", y=5.5)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Visszacsatolást, kétszeri megvalósítást, megrendelői bevonást. 2. Minden szinthez ellenőrzés; ma követelmény–teszt pár. 3. Termékcél, iterációcél, Definition of Done. 4. Átfutás = WIP / átbocsátás; korlát az átnézésnél. 5. Funkció – történet – lépés. 6. Átfutás, gyakoriság, helyreállítás; hibaarány, újramunka (2024). 7. Használatot mér, nem értéket. 8. J1 termékgazda, J5 kiadásért felelős.""")
d.oldalkartya(s, "Gondold végig", ["Mit írt valójában Royce?", "Mit párosít a V-modell?", "Mi a Scrum három vállalása?", "Hová kerüljön a WIP-korlát?", "Hogyan ágyazódik az SDD, a BDD és a TDD?", "Melyik az öt DORA-mutató?", "Miért rossz mutató az MI-kódarány?", "Ki adja a J1-et és a J5-öt?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/04.html", y=5.8)

s = d.tartalom("Zárás", "A 4. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/04-modszertanok.html · Kiindulás: m04-start · Minta: m04-kesz", lead="Öt feladat a történettérképtől egy történet útjáig – kód nélkül.")
d.kartyak(s, [("1 Térkép", ["gerinc és szeletek"]), ("2 Backlog", ["MoSCoW, R0–R2, átnézés"]), ("3 Tábla", ["GitHub-projekt, korlátok"]), ("4 DoR, DoD", ["ki vagy mi ellenőrzi"]), ("5 Egy történet útja", ["három réteg, J1–J5"])], y=1.95, h=2.6, meret=12.5, cimmeret=13)
d.kulcs(s, "Leadandó: a négy docs/ fájl, a beállított tábla és a B-06 útjának leírása.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Royce: Managing the Development of Large Software Systems (1970) · Forsberg és Mooz (1991) · Larman és Basili (2003) · Boehm (1988)",
     "Manifesto for Agile Software Development (2001) · Schwaber és Sutherland: The Scrum Guide (2020) · Scrum Guide Expansion Pack (2025)",
     "Anderson: Kanban (2010) · Kanban University: The Official Kanban Guide · Little (1961)",
     "Beck: Test-Driven Development (2002) · North: Introducing BDD (2006) · GitHub Spec Kit · Böckeler (2025)",
     "Forsgren, Humble, Kim: Accelerate (2018) · DORA: metrics, history, 2024 és 2025 jelentés, MI-képességmodell · Thoughtworks Radar (2026)",
     "Mintaprojekt: docs/tortenetterkep.md, docs/backlog.md, docs/kanban-tabla.md, docs/definition-of-done.md (m04-kesz)"], meret=13, ter=5)

d.ment(KI / "04-modszertanok.pptx")
print("kész:", len(d.prs.slides), "dia")
