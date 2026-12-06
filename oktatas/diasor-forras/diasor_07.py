#!/usr/bin/env python3
"""A 7. modul diasora: Követelmény és specifikáció – amit az ágensnek tudnia kell.
Használat:  python3 diasor_07.py  →  ../diasorok/07-specifikacio.pptx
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
LAB = f"{WEB}/gyakorlat/laborok/07-specifikacio.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 7. modul")


def ellenorzo(rovat, kerdes, opciok, helyes, magyarazat, tevkep):
    s = d.tartalom(rovat, "Ellenőrizd magad", f"""Tedd fel a kérdést, adj fél percet, majd kérj kézfeltartást betűnként.
Helyes válasz: {helyes}. {magyarazat}
Tipikus tévképzet: {tevkep}""", lead=kerdes)
    d.kartyak(s, [(b, [t]) for b, t in opciok], y=2.05, h=2.9, szin=[TURKIZ] * len(opciok), meret=14, cimmeret=20)
    d.kulcs(s, "Válaszolj, mielőtt továbblapozunk – a felidézés többet ér az újraolvasásnál.", y=5.35)


def gyakorolj(n, cim, lead, lepesek, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=lead)
    d.kartyak(s, lepesek, y=2.05, h=2.85, meret=13.5, cimmeret=14.5)
    d.kulcs(s, f"Gyakorlati útmutató, 7. gyakorlat, {n}. feladat", y=5.3)


# 1 Címdia --------------------------------------------------------------------
d.cimdia("Követelmény és specifikáció\namit az ágensnek tudnia kell",
         "A vibe codingtól az ágensalapú szoftverfejlesztésig – 7. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""Nyitó dia. A modul központi kérdése: hogyan kerüljük el, hogy az ágens találja ki helyettünk, mit kell építeni. A végére a mintaprojekt első jóváhagyott specifikációja is elkészül.
Kézikönyv: {WEB}/kezikonyv/fejezetek/07-specifikacio.html
Gyakorlat: {LAB}""")

# 2 Nyitó eset ----------------------------------------------------------------
s = d.tartalom("Nyitó eset", "Húsz perc alatt kész – és mégsem az", """Mesélj: egy titkárság munkatársa ennyit kér az ágenstől: „Készíts egy rendezvénynaptárt az egyetemnek.” Húsz perc múlva működő, szép alkalmazás fut. Másnap a kommunikációs iroda három kérdést tesz fel (a három kártya).
Kérdezd meg a teremtől: ki döntött ezekről? A válasz: az ágens – a leggyakoribb minta szerint. Senki nem kérdezett rá.
Átvezetés: a mai alkalom arról szól, hogyan tesszük láthatóvá ezeket a döntéseket, mielőtt a kódban rejtve rögzülnének.""",
               lead="„Készíts egy rendezvénynaptárt az egyetemnek.” – a kérés egy mondat, a ki nem mondott döntés tucatnyi.")
d.kartyak(s, [("Ki hagyja jóvá?", ["„Ki hagyja jóvá, mielőtt kikerül a honlapra?”", "", "Az ágens döntése: **bárki közzétehet.**"]),
              ("Hol a médiaigény?", ["„Hol jelzi a szervező, hogy fotóst kér?”", "", "Az ágens döntése: **sehol.**"]),
              ("Ki láthatja?", ["„Ki láthatja a belső eseményeket?”", "", "Az ágens döntése: **mindenki.**"])],
          y=1.95, h=3.3, szin=[NARANCS, NARANCS, NARANCS])
d.kulcs(s, "Ami a kérésből hiányzik, azt a modell a legvalószínűbb mintával pótolja – magabiztosan, de nem a mi szándékunk szerint.", y=5.45)

# 3 Napirend ------------------------------------------------------------------
s = d.tartalom("Napirend", "Öt egység, egy jóváhagyott specifikáció", """Minden egység ugyanúgy halad: cél, rövid magyarázat, ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata.
A jobb oldali kártya a tanulási eredményeket mutatja; ezekre épül a fejezetteszt is.""")
for i, (a, b) in enumerate([("1", "Miért a specifikáció?"), ("2", "A szándéktól a tesztig"), ("3", "Ellenőrizhető követelmény: EARS"),
                            ("4", "Interjú és független átnézés"), ("5", "A SPEC.md: felépítés, mélység, élet"), ("Zárás", "Módszer, ismétlés, összegző feladat")]):
    y = 1.5 + i * 0.66
    d.doboz(s, 0.87, y, 6.37, 0.52, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.52, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.52, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "A végére képes leszel…", [
    "megindokolni, miért a specifikáció az irányítóeszköz",
    "céltól tesztig levezetni a láncot",
    "EARS-mintás, mérhető követelményt írni",
    "interjút vezettetni és függetlenül átnézetni",
    "kockázattal arányos, élő SPEC.md-t kezelni"], x=7.8, y=1.5, w=4.6, h=4.6, meret=13.5)

# Egység 1 --------------------------------------------------------------------
d.szakasz("1", "Miért a specifikáció?", "Mi változik a követelmények szerepében, amikor a kódot ágens írja?",
          ["Megmagyarázza, miért az ágenses fejlesztés elsődleges irányítóeszköze a specifikáció", "Elhelyezi a munkáját a specifikációvezérelt fejlesztés szintjei között"],
          "Céldia. Kérdés a teremnek: hányan kezdtek már úgy egy feladatot az ágenssel, hogy egyetlen mondatot írtak be? Mi lett az eredmény, és mit kellett utólag kibontani?")

s = d.tartalom("1 · Miért a specifikáció?", "Az ágens kitölti a hézagokat", """A nyelvi modell a kontextusból és a tanult mintákból dolgozik (2. fejezet). Ami nincs a kontextusban, azt a legvalószínűbb folytatással pótolja.
A vibe coding (Karpathy, 2025) felfedezésre jó, de a hiányzó döntésekkel nem tud mit kezdeni.
A Claude Code dokumentációja: ha nem tudjuk pontosan, mit akarunk, az ágens kérdezzen ki minket, amíg meg tudja írni a SPEC.md-t; az építés új munkamenetben induljon; ugyanez a fájl lesz az átnézés mércéje.
Tipikus tévképzet: „ha nem tudja, majd megkérdezi”. Nem kérdez, ha nem kérjük.""",
               lead="A kódírás olcsó lett; a szándék pontos megfogalmazása és az eredmény ellenőrzése nem.")
d.folyam(s, [("Rövid kérés", "Egy mondat, tucatnyi kimondatlan döntés."),
             ("Hiányzó döntés", "Szerepkörök, jóváhagyás, láthatóság, ütközés."),
             ("Legvalószínűbb minta", "A modell a tanult mintákból választ – nem kérdez, ha nem kérjük."),
             ("Rejtett döntés a kódban", "Magabiztos, következetes, de nem a miénk.")],
         szinek=[KEK, KEK, NARANCS, PIROS], h_test=1.9)
d.kulcs(s, "Specifikáció: az ember és az ágens közös szerződése – mit kell elkészíteni, mit nem, és miből látszik, hogy kész.", y=5.2)

s = d.tartalom("1 · Miért a specifikáció?", "Spec-first, spec-anchored, spec-as-source", """Böckeler (Thoughtworks, 2025) három szintet különböztet meg: a spec-first a feladat előtt irányít, utána elavulhat; a spec-anchored megmarad és együtt változik a funkcióval; a spec-as-source esetén az ember csak a specifikációt szerkeszti.
A könyv a spec-anchored szintet ajánlja. Mutasd meg a három dokumentum szerepét is: CLAUDE.md (mindig érvényes parancsok, buktatók), alapelvek (nem alku tárgya), SPEC.md (egy funkció). A szétválogató kérdés: mindig érvényes, vagy csak erre a feladatra?
A tapasztalat (Radar, 2025. nov.): túl hosszú specifikációk, figyelmen kívül hagyott részek – ezért kockázattal arányos mélység és ellenőrzött betartás.""",
               lead="A specifikáció akkor ér valamit, ha a kóddal együtt él – és tesztek kötik össze a kettőt.")
d.kep(s, str(KEP / "sdd-spektrum.png"), y=1.9, h=2.55)
d.kartyak(s, [("CLAUDE.md", ["mindig betöltődik: parancsok, buktatók"]), ("Alapelvek", ["nem alku tárgya: „személyes adat nem kerül naplóba”"]),
              ("SPEC.md", ["egyetlen funkció viselkedése"])], y=4.6, h=1.35, szin=[KEK, TURKIZ, NARANCS], meret=12.5, cimmeret=14)

ellenorzo("1 · Miért a specifikáció?", "Mi történik jellemzően, ha a kérésből hiányzik egy üzleti döntés?",
          [("A", "az ágens magabiztosan dönt helyettünk"), ("B", "az ágens mindig megáll, és rákérdez"), ("C", "kihagyja a funkciót"), ("D", "hibaüzenettel leáll")],
          "A", "A modell a kontextusból és a tanult mintákból dolgozik; ami hiányzik, azt a legvalószínűbb folytatással pótolja.",
          "sokan a B-t választják, mert emberi kollégától ezt várnák. Az ágens csak akkor kérdez, ha kérjük, vagy ha a feladat kifejezetten interjút kér.")

gyakorolj(1, "mit döntene el helyetted az ágens?", "Plan módban kérd meg az ágenst, hogy kód nélkül sorolja fel a rejtett döntéseket.",
          [("Kérd", ["„Készíts egy rendezvénynaptárt” – milyen döntések kellenének?"]), ("Jelöld", ["melyik üzleti, és mire adna magától alapértelmezést"]),
           ("Vesd össze", ["a projektleírással: mi mond ellent neki?"])],
          "Átvezetés a gyakorlathoz. Elvárt eredmény: legalább tíz döntés, köztük négy üzleti, és legalább egy alapértelmezés, amely ellentmond a projektleírásnak. Ha valaki nem plan módban indítja, az ágens elkezdhet kódot írni – ezért a plan mód.")

# Egység 2 --------------------------------------------------------------------
d.szakasz("2", "A szándéktól a tesztig", "Hogyan lesz az üzleti célból ellenőrizhető követelmény és teszt?",
          ["Célból történetet, elfogadási kritériumot és azonosítóval ellátott követelményt vezet le", "A láncot a tesztekig nyomon követi"],
          "Céldia. A történetet és az INVEST-et az 5. fejezetben láttuk; itt az a cél, hogy a lánc minden szeme meglegyen, és mindkét irányban követhető legyen.")

s = d.tartalom("2 · A lánc", "Öt szint, két irány", """Üzleti cél → felhasználói történet → elfogadási kritérium (Given–When–Then) → rendszerkövetelmény azonosítóval → ellenőrzés.
Nyomon követhetőség: egy tesztről kideríthető, melyik követelményt igazolja; egy követelményről, hogy van-e tesztje. Feltétele az állandó azonosító (REQ-012) a tesztben és a commitüzenetben.
Mutasd meg a várólista-példát: a hibátlan lefutás mellett a hibás és a tiltott utat is le kell írni – az ágens ezeket kérés nélkül ritkán fogalmazza meg.""")
d.kep(s, str(KEP / "spec-szintek.png"), x=0.95, y=1.5, w=6.4, h=3.7)
d.kod(s, "Példa · kurzus-várólista", ["Történet: hallgatóként várólistára", "iratkoznék egy megtelt kurzusra.", "",
      "Adott  megtelt kurzus, jogosult hallgató", "amikor feliratkozik", "akkor  a lista végére kerül", "",
      "Adott  a lista első tagja ütköző", "       kurzust vett fel", "amikor felszabadul egy hely", "akkor  a következő jogosult kerül be,", "       az átugrott értesítést kap"],
      x=7.55, y=1.5, w=4.85, h=3.7, meret=11.5)
d.kulcs(s, "Azonosító nélkül nincs nyomon követés; nyomon követés nélkül nincs „minden követelmény kész”.", y=5.45)

ellenorzo("2 · A lánc", "Mi teszi lehetővé, hogy a követelmények lánca mindkét irányban követhető legyen?",
          [("A", "állandó azonosító a tesztben és a commitban"), ("B", "a hosszú, részletes specifikáció"), ("C", "a sok felhasználói történet"), ("D", "az ágens emlékezete")],
          "A", "A nyomon követhetőséghez az kell, hogy a követelmény azonosítója megjelenjen a teszt nevében és a commitüzenetben.",
          "a D: az ágens nem emlékszik a korábbi munkamenetekre; ami nincs leírva, az elvész.")

gyakorolj(2, "a céltól az elfogadási kritériumig", "Vezesd le a láncot két történetre, és kerestesd meg a hiányzó utakat.",
          [("Cél", ["egy bekezdés a projektleírásból"]), ("Történetek", ["kettő, „szerepként szeretném …, hogy …”"]),
           ("Kritériumok", ["hibátlan lefutás, hibás bemenet, tiltott művelet"]), ("Ágens", ["INVEST-ellenőrzés, hiányzó utak – kérdésként"])],
          "Elvárt eredmény: történetenként legalább három kritérium, és az ágens válaszában legalább egy kérdés, amelyre csak a termékgazda felelhet. Figyelmeztesd a hallgatókat: az ágens ne írjon új üzleti szabályt.")

# Egység 3 --------------------------------------------------------------------
d.szakasz("3", "Ellenőrizhető követelmény", "Mitől lesz egy követelmény egyértelmű, egyetlen állítású és tesztelhető?",
          ["EARS-mintával fogalmaz", "Számszerű minőségi követelményt ír", "Felismeri a homályos, nem tesztelhető megfogalmazást"],
          "Céldia. Kérdés: mi a baj azzal a mondattal, hogy „a rendszer legyen gyors”? Gyűjts válaszokat: nincs mérce, nincs terhelés, nincs percentilis.")

s = d.tartalom("3 · EARS", "Öt mondatsablon", """Az EARS-t a Rolls-Royce-nál dolgozták ki (Mavin és mtsai, RE’09): minden követelmény az öt sablon egyikébe illeszthető, és ez kiszűri a kétértelműség, a túlzott összetettség és a homályosság nagy részét.
A kötelező erőt a jelen idejű kijelentő mód hordozza („a rendszer rögzíti”); a „kellene”, „lehetőleg” óhajt csinál a követelményből.""")
d.tablazat(s, ["Minta", "Sablon", "Példa (kurzus-várólista)"], [
    ["Általános", "A rendszer …", "A rendszer minden bejegyzéshez rögzíti a feliratkozás időpontját."],
    ["Eseményvezérelt", "Amikor …, a rendszer …", "Amikor egy hely felszabadul, a rendszer egy percen belül beiratkoztatja az első jogosultat."],
    ["Állapotvezérelt", "Amíg …, a rendszer …", "Amíg a beiratkozási időszak tart, a rendszer engedi a leiratkozást."],
    ["Nem kívánt", "Ha …, akkor a rendszer …", "Ha órarendi ütközés van, akkor a rendszer a következő jogosultat választja."],
    ["Opcionális", "Ahol …, a rendszer …", "Ahol előfeltétel van, a rendszer csak a teljesítőt veszi fel."]],
    y=1.5, oszlop=[1.9, 2.75, 6.8], meret=12.5, sormag=0.62)
d.kulcs(s, "Egy követelmény = egy sablon = egy állítás = legalább egy teszt.", y=5.45)

s = d.tartalom("3 · Ismérvek", "Három kérdés és a homályos szavak", """Az ISO/IEC/IEEE 29148 ismérvei közül három kérdés szűri ki a hibák többségét (kártyák).
A minőségi követelmény csak számszerűen ellenőrizhető: „legyen gyors” helyett percentilis, terhelés, határidő; „akadálymentes” helyett WCAG 2.2 AA. A számot az ágens javasolhatja, de javaslatként jelölve – a termékgazda dönt.
Gyakori buktató (óhaj a követelmény helyén): „lehetőleg gyorsan értesítse az érintetteket” – nincs esemény, címzett, mérce, kötelező erő.""")
d.kartyak(s, [("Ellenőrizhető?", ["Le tudnád írni a tesztet?", "Ha nem: **homályos.**"]),
              ("Egyetlen állítás?", ["„és”, „valamint” két viselkedést köt össze?", "Ha igen: **bontsd ketté.**"]),
              ("Megoldás-semleges?", ["Viselkedést ír le, nem megvalósítást?", "Ha nem: **tervezési döntés** (8. fejezet)."])],
          y=1.5, h=2.4, szin=[ZOLD, ZOLD, ZOLD], meret=13.5)
d.tablazat(s, ["Homályos", "Mérhető (javaslat, a termékgazda dönt)"], [
    ["„Legyen gyors.”", "A havi nézet 2000 tétel mellett a kérések 95%-ában 500 ms alatt töltődik be."],
    ["„Legyen akadálymentes.”", "A nyilvános felület megfelel a WCAG 2.2 AA szintnek."]],
    y=4.1, oszlop=[3.2, 8.25], meret=12.5, sormag=0.42)
d.kulcs(s, "Gyanús szavak: gyors, egyszerű, felhasználóbarát, megfelelő, szükség szerint, lehetőleg, érintettek.", y=5.6)

ellenorzo("3 · EARS", "Mit tegyél, ha egy követelményben „és” köt össze két viselkedést?",
          [("A", "bontsd két követelményre, külön azonosítóval és teszttel"), ("B", "hagyd így, mert rövidebb"), ("C", "írj egy összefoglaló harmadikat"), ("D", "töröld az egyiket")],
          "A", "Az ISO/IEC/IEEE 29148 szerint a jó követelmény egyetlen állítást tartalmaz; így külön tesztelhető és nyomon követhető.",
          "a B: a rövidség csábító, de az összevont követelmény félig teljesülhet, és ezt egyetlen teszt nem mutatja meg.")

gyakorolj(3, "követelményműhely", "Javíts ki egy szándékosan hibás követelménylistát a böngészőben futó alkalmazásban.",
          [("Javítsd", ["a „javítandó” sorokat EARS-mintára"]), ("Bontsd", ["az összevont követelményt kettőbe"]),
           ("Mérd", ["a homályos minőségi elvárást számmal, javaslatként"]), ("Fedd le", ["minden követelményt kritériummal – 100%"])],
          f"Az alkalmazás: {WEB}/gyakorlat/alkalmazasok/kovetelmenymuhely.html. Elvárt eredmény: nincs „javítandó” sor, a lefedettség 100%. Tipikus elakadás: a hírlevél – nem cél vagy nyitott kérdés? (Ha a termékgazda még nem döntött: nyitott kérdés.)")

# Egység 4 --------------------------------------------------------------------
d.szakasz("4", "Interjú és független átnézés", "Hogyan készíttessünk specifikációt az ágenssel úgy, hogy a döntés a miénk maradjon?",
          ["Interjúmódszerrel specifikációt készíttet", "Megszervezi a vázlat független átnézését"],
          "Céldia. A kutatások (Zadenoori és mtsai, 2025: 74 tanulmány; Krishna és mtsai, 2024) szerint a modell jó kérdező, gyors vázlatíró és figyelmes hibakereső – de nem ismeri a szervezet valós szabályait. Kérdés: kinél írt már az ágens olyan szabályt a kódba, amelyet senki nem kért?")

s = d.tartalom("4 · Interjú", "Az interjúmódszer és a jó kérdés", """Lila: az ágens dolgozik (felderítés csak olvasva, interjú, vázlat, átnézés). Narancs: emberi döntés. Zöld: jóváhagyás (J1).
A Claude Code AskUserQuestion eszköze feleletválasztós kérdéseket tesz fel; saját válasz is írható. Körönként legfeljebb 3–4 kérdés.
A jó kérdés választás elé állít, és következménye van a tervre. Gyakorlat a teremben: fogalmazz meg egy erős kérdést a várólista adatvédelméről.
Négy munkamód: interjú után az ágens ír (alapértelmezett), az ember ír és az ágens hiányt keres, jegyből tervezet, prototípusból visszafejtett specifikáció.""")
d.kep(s, str(KEP / "spec-interju-folyamat.png"), y=1.45, h=2.75)
d.tablazat(s, ["Gyenge kérdés", "Erős kérdés"], [
    ["Fontos a biztonság?", "Látja-e a hallgató, hányadik a listán, és láthatja-e a többiek nevét?"],
    ["Mi legyen, ha felszabadul egy hely?", "Az első (a) automatikusan bekerül, (b) egy napig elfogadhatja, (c) az osztály dönt?"]],
    y=4.35, oszlop=[3.4, 8.05], meret=12.5, sormag=0.42)
d.kulcs(s, "Ne találj ki üzleti szabályt: amire nincs válasz, az nyitott kérdés lesz.", y=5.75)

s = d.tartalom("4 · Átnézés", "Friss szem, csak helyesség", """Aki írta, nehezen látja a saját hiányait – az ágens is, mert a kontextusában ott vannak a korábbi feltevései. A független átnéző nem azért jobb, mert okosabb, hanem mert nem látta a gondolatmenetet (Claude Code dokumentáció).
„A stílust hagyd ki”: a hibakeresésre kért bíráló mindig talál valamit; minden megjegyzés elfogadása fölösleges absztrakciókat szül.
A legsúlyosabb hiba a kitalált üzleti szabály: „legkésőbb 14 nappal a kezdés előtt”. Ki mondta? Ha senki: nyitott kérdés felelőssel.
A fejlesztői készletben: /fejlesztoi-keszlet:spec-review – minden jelzésről ember dönt.""")
d.kod(s, "Mintaprompt · átnézés friss kontextusban", ["Egy alágenssel nézesd át a @specs/[id]/SPEC.md", "fájlt; csak ezt és a sablont lássa. Ellenőrizze:", "",
      "1. minden REQ azonosított, egyetlen állítás;", "2. minden REQ-hez van elfogadási kritérium;", "3. a minőségi követelmények számszerűek;",
      "4. szerepelnek a nem-célok és a szélső esetek;", "5. van-e kitaláltnak tűnő üzleti szabály.", "", "Csak a helyességet érintő hiányokat jelezze,", "a stílust ne. Kimenet: hely, probléma, javaslat."], h=4.1, meret=11.5, y=1.5)
d.oldalkartya(s, "Kitalált szabály?", ["szám, határidő, jogosultság, kivétel", "honnan jön: interjú vagy sehonnan?", "forrás nélkül: nyitott kérdés", "megelőzés: „Ne találj ki üzleti szabályt.”"], y=1.5, h=4.1)
d.kulcs(s, "Minden jelzésről ember dönt: elfogadja, elveti, vagy nyitott kérdéssé teszi.", y=5.75)

ellenorzo("4 · Átnézés", "Miért kell a specifikációt friss kontextusú átnézővel ellenőriztetni?",
          [("A", "az író munkamenetben ott vannak a saját feltevései"), ("B", "a friss átnéző okosabb modellt használ"), ("C", "az átnéző kódot is ír"), ("D", "így olcsóbb")],
          "A", "A független átnéző nem látta, hogyan született a szöveg, ezért nem igazolja vissza a szerző gondolatmenetét.",
          "a B: ugyanaz a modell ugyanazt a feladatot nem oldja meg jobban csak attól, hogy máshol fut; a függetlenség a lényeg.")

gyakorolj(4, "specifikációs interjú és független átnézés", "Készíttesd el a rendezvénynaptár első specifikációját interjúban, majd nézesd át friss kontextusban.",
          [("Interjú", ["/fejlesztoi-keszlet:spec-interview 001 …"]), ("Válaszolj", ["döntéssel; ha nem tudod: nyitott kérdés, felelőssel"]),
           ("Átnézés", ["/fejlesztoi-keszlet:spec-review"]), ("Dönts", ["minden jelzésről: elfogad, elvet, nyitott kérdés"])],
          "Elvárt eredmény: SPEC.md vázlat nyitott kérdésekkel és egy döntési táblázat. Tipikus elakadás: a hallgató udvariasan válaszol („mindkettő jó”), így az ágens dönt helyette – kérd, hogy válasszon, vagy mondja ki, hogy nyitott kérdés.")

# Egység 5 --------------------------------------------------------------------
d.szakasz("5", "A SPEC.md", "Mit tartalmazzon a specifikáció, mekkora legyen, és hogyan él együtt a kóddal?",
          ["A sablon szerint, önmagában megálló SPEC.md-t készít", "A kockázati osztályhoz illeszti a mélységet", "Jóváhagyatja és élő dokumentumként kezeli"],
          "Céldia. Kérdés: mi a különbség a nem cél és a nyitott kérdés között? A nem cél döntés; a nyitott kérdés még eldöntetlen, ezért felelőse van.")

s = d.tartalom("5 · SPEC.md", "Tíz szakasz, arányos mélység, élő dokumentum", """Tíz szakasz: cél; hatókör és nem cél; szereplők; funkcionális követelmények (REQ, EARS, MoSCoW); elfogadási kritériumok; számszerű minőségi követelmények; érintett komponensek; nyitott kérdések; végponttól végpontig tartó ellenőrzés. Ez utóbbi teszi a „késznek látszik” helyébe a „kész” fogalmát.
A mélység a kockázati osztálytól függ (5. fejezet). A rendezvény-jóváhagyás R2: szerepkör, jogosultság, személyes adat.
Élő specifikáció: ha valami nem tartható, nem az ágens dönt csendben – a SPEC.md pull requestben módosul, a jóváhagyó újra ránéz. Három szokás: REQ a commitban, REQ a teszt nevében, követelmény–teszt táblázat a pull requestben.""")
d.tablazat(s, ["Osztály", "Jellemző példa", "A specifikáció mélysége"], [
    ["R0 – felfedező", "prototípus, egyszeri szkript", "rövid célleírás a jegyben; külön ágon"],
    ["R1 – standard", "új szűrő, naptárexport", "rövid SPEC.md: cél, nem-célok, 3–8 REQ, kritériumok"],
    ["R2 – kritikus", "jogosultság, személyes adat, sémamódosítás", "teljes SPEC.md, döntések rögzítése, biztonsági átnézés"]],
    y=1.5, w=6.6, oszlop=[1.6, 2.3, 2.7], meret=11.5, sormag=0.75)
d.kod(s, "SPEC 001 (részlet)", ["REQ-022 [M] Amíg a rendezvény", "  „beküldött”, a rendszer a szervezőnek", "  csak a megjegyzés módosítását és a", "  beküldés visszavonását engedi.", "",
      "REQ-026 [S] Ha N munkanapon belül nincs", "  döntés, akkor emlékeztetőt küld.", "  (N: K-03)", "",
      "K-03 Hány munkanap után? — felelős:", "  a jóváhagyók képviselője"], x=7.75, y=1.5, w=4.65, h=3.9, meret=11)
d.kulcs(s, "Annyi specifikáció, amennyi a kockázathoz kell – és az eltérés a specifikációba kerül vissza, nem a kódba.", y=5.6)

ellenorzo("5 · SPEC.md", "Mi a teendő, ha megvalósítás közben kiderül, hogy egy jóváhagyott követelmény nem tartható?",
          [("A", "a SPEC.md pull requestben módosul, a jóváhagyó újra ránéz"), ("B", "az ágens csendben eltér a kódban"), ("C", "töröljük a követelményt a tesztekkel"), ("D", "új projektet indítunk")],
          "A", "Ez a spec-anchored munkamód lényege: a specifikáció és a kód együtt változik, verziókezelve.",
          "a B gyorsnak tűnik, de a specifikáció ettől elavul, és a következő átnézés hibásnak látja a kódot.")

gyakorolj(5, "csiszolás, jóváhagyás és pull request", "Csiszold a specifikációt az ellenőrző lista szerint, hagyd jóvá, és tedd pull requestbe.",
          [("Csiszold", ["minőségi követelmények számmal; forrás nélküli szabály → nyitott kérdés"]), ("Ellenőrizd", ["nem-célok, kockázati osztály, 10. szakasz"]),
           ("Hagyd jóvá", ["Állapot: jóváhagyva (J1), név, dátum"]), ("PR", ["docs(spec): …, nyitott kérdések a leírásban"])],
          "Elvárt eredmény: egy pull request, amely csak a SPEC.md-t tartalmazza, a jóváhagyás nyomával. Összevetés: git diff m07-kesz -- specs/001-rendezvenyek/SPEC.md. Tipikus hiba: a jóváhagyott állapotot az ágenssel íratják be – ezt csak ember állíthatja be.")

# Zárás -----------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából. Ezt a hét lépést követi a 7. gyakorlat és a /spec-interview parancs is.")
lep = [("1 Cél és osztály", "probléma, érték; R0–R2"), ("2 Felderítés", "az ágens csak olvas"), ("3 Interjú", "szerepkör, állapot, szélső eset, adat, minőség, hatókör"),
       ("4 Vázlat", "REQ + EARS, kritériumok, minőség, nem cél, nyitott kérdés"), ("5 Átnézés", "friss kontextus, csak helyesség"), ("6 Jóváhagyás", "termékgazda, J1"), ("7 Építés, élet", "új munkamenet; eltérés → SPEC")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.25, meret=12.5)
d.folyam(s, lep[4:], y=3.55, h_fej=0.62, h_test=1.25, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Előbb a „mit és miért” – írásban, azonosítóval, jóváhagyva; utána a kód, új munkamenetben.", y=5.75)

s = d.tartalom("Zárás", "Ismétlés: amire ez a modul épült", """Kérdezd vissza a korábbi fejezetekből (térközös ismétlés):
1. Miért nem lát az ágens egy döntést, amely nincs a kontextusában? (2. fejezet, kontextus) – Mert csak a kontextusból és a tanult mintákból dolgozik.
2. Hogyan ágyazódik egymásba a specifikációvezérelt, a viselkedésvezérelt és a tesztvezérelt fejlesztés? (5. fejezet) – SDD: mit és miért; BDD: Given–When–Then példák; TDD: lépésenként bukó teszt.
3. Ki adja a J1 jóváhagyást, és mit jelent? (5. fejezet, keretmodell) – A termékgazda; a specifikáció indítható.
4. Miért csak olvasó eszközöket kap az átnéző alágens? (4. fejezet) – Mert a dolga a jelzés; a szűk eszközkört a Claude Code kényszeríti ki, ezért a feladatleírásnak önállónak kell lennie.""")
d.oldalkartya(s, "Gondold végig", ["Mit tesz a modell azzal, ami nincs a kontextusában?", "Hogyan ágyazódik egymásba az SDD, a BDD és a TDD?", "Ki adja a J1 jóváhagyást, és mit jelent?", "Miért csak olvas az átnéző alágens?"],
              x=0.95, y=1.45, w=11.45, h=3.7, meret=16)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/07.html", y=5.4)

s = d.tartalom("Zárás", "Összegző feladat és napló", f"""Az összegző feladat egy R1-es funkció teljes, rövid köre. A végén a hallgató összeveti az R1-es és az R2-es funkció dokumentációs terhét.
Napló: melyik üzleti döntést hozta volna meg helyettem az ágens? Melyik átnézési jelzést vetettem el, és miért?
Gyakorlat: {LAB}""", lead="Egy R1-es funkció a céltól a pull requestig – és egy bekezdés arról, mennyi specifikáció volt elég.")
d.kartyak(s, [("Összegző feladat", ["naptárexport vagy karszűrés: cél, történet, interjú, rövid SPEC.md, átnézés, J1, PR"]),
              ("Találd meg a hibát", ["hiányzó nem-cél, összevont REQ, kitalált 14 nap, óhaj, rossz hivatkozás"]),
              ("Napló", ["mit kértem, hol tévedett az ágens, mit csinálnék másképp"])], y=2.05, h=2.9, meret=13.5)
d.kulcs(s, "Kiindulás: m07-start · mintamegoldás: m07-kesz", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, [
    "Anthropic (2026): Best practices for Claude Code; Tools reference. code.claude.com/docs",
    "Böckeler, B. (2025): Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl. martinfowler.com",
    "Thoughtworks (2025): Technology Radar – Spec-driven development (Assess), nov. · GitHub (2026): Spec Kit",
    "Mavin, A. és mtsai (2009): Easy Approach to Requirements Syntax (EARS). IEEE RE’09",
    "ISO/IEC/IEEE 29148:2018 – Requirements engineering · Pohl, K., Rupp, C. (2015): Requirements Engineering Fundamentals",
    "Cohn, M. (2004): User Stories Applied · Wake, B. (2003): INVEST · Patton, J. (2014): User Story Mapping",
    "North, D. (2006): Introducing BDD · Adzic, G. (2011): Specification by Example",
    "Zadenoori, M. A. és mtsai (2025): LLMs for Requirements Engineering: A Systematic Literature Review. arXiv:2509.11446",
    "Krishna, M. és mtsai (2024): Using LLMs in Software Requirements Specifications. arXiv:2404.17842",
    "Mintaprojekt: specs/001-rendezvenyek/SPEC.md (m07-kesz)"], meret=12.5, ter=4)

d.ment(KI / "07-specifikacio.pptx")
print("kész:", KI / "07-specifikacio.pptx", len(d.prs.slides), "dia")
