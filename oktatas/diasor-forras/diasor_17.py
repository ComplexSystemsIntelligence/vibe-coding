#!/usr/bin/env python3
"""A 17. modul diasora: Felelős működtetés – szabályzat, szerepek, mérés."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 17. modul")

d.cimdia("Felelős működtetés: szabályzat, szerepek, mérés", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 17. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/17-felelos.html\nGyakorlat: {WEB}/gyakorlat/laborok/17-felelos.html\nMintamegoldás: rendezvenynaptar, m17-start → m17-kesz; docs/mi-szabalyzat.md, docs/meresi-terv.md.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár csapata egyoldalas szabályzatot, RACI-táblázatot, szervezeti beállításokat és mérési tervet kap.")
for i, (a, b) in enumerate([("01", "Miért kell szervezeti keret?"), ("02", "Szerepek és jóváhagyás"), ("03", "Szabályzat és jog"), ("04", "Mérés"), ("05", "Költség és képzés")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["megfogalmazza a szabályzat fő elemeit", "kijelöli a szerepeket (RACI)", "értelmezi az MI-rendeletet és a GDPR-t", "jó mérőszámot választ", "kezeli a költséget és az árnyék-MI-t"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A tároló rendben van – a szervezet nincs", """A rendezvénynaptár tárolójában minden megvan: specifikáció, tesztek, CI, üzemeltetési kézikönyv, titoktiltás. A tárolón kívül viszont egy kolléga a résztvevői listát a magáncélú csevegőfiókjába másolta; egy másik szerint az ágenssel kétszer gyorsabb, de senki sem mérte; a költség egy hónap alatt megduplázódott, és nem tudni, miért. Ezek nem fejlesztési hibák, hanem a működtetés hiányai.""",
               lead="Kinek a dolga mindezt rendben tartani?")
d.kartyak(s, [("Adat", ["résztvevői lista egy", "magáncélú fiókban", "", "**Nincs adatszabály.**"]),
              ("Hatás", ["„kétszer gyorsabb”", "– de senki sem mérte", "", "**Nincs mérés.**"]),
              ("Költség", ["egy hónap alatt", "a duplájára nőtt", "", "**Nincs költségkeret.**"])], y=2.55, h=2.6, szin=[PIROS, NARANCS, TURKIZ], meret=13)
d.kulcs(s, "Kevés, világos szabály – amit a beállítások és a folyamat kikényszerítenek.", y=5.45)

d.szakasz("01", "Miért kell szervezeti keret?", "Miért nem elég az egyéni fegyelem?",
          ["Megérti, miért erősítő az MI", "Felismeri az árnyék-MI-t", "Tudja, miért kell mérni"], "Szakasznyitó.")

s = d.tartalom("01 · Kutatás", "Az MI erősítő: a jót és a rosszat is felnagyítja", """A DORA 2025-ös felmérése szerint a szoftverfejlesztők 90%-a használ MI-t, és több mint 80%-uk szerint nőtt a termelékenysége. A fő megállapítás: a jól szervezett csapatokat gyorsítja, a széttagolt szervezetek gyengeségeit felnagyítja. A hét felerősítő képesség közül az első a világos és ismert MI-álláspont. A METR randomizált kísérletében a tapasztalt fejlesztők 20%-os gyorsulást éreztek, miközben 19%-kal lassabbak voltak. Árnyék-MI: munkára használt MI-eszköz a szervezet tudta és jóváhagyása nélkül, jellemzően magáncélú fiókkal; a kockázat a feltételekben van, mert magáncélú csomagnál a modelltanítás a felhasználó beállításán múlik. A tiltás nem szünteti meg, csak láthatatlanná teszi; a jóváhagyott, kényelmes eszköz és a világos adatszabály váltja ki.""")
d.nagyszamok(s, [("90%", "használ MI-t", "DORA 2025"), ("78%", "saját eszközt visz be", "Microsoft–LinkedIn, 2024"), ("+19%", "megoldási idő", "METR 2025 – az érzet: −20%")], y=2.1, h=2.8)
d.kulcs(s, "Árnyék-MI ellen nem a tiltás hat, hanem a jóváhagyott, kényelmes eszköz és a világos adatszabály.", y=5.3)

d.szakasz("02", "Szerepek és jóváhagyás", "Ki dönt, és mi kényszeríti ki a döntést?",
          ["Kijelöli a szerepeket", "RACI-t készít a J1–J5 pontokra", "Technikai támaszt rendel minden jóváhagyáshoz"], "Szakasznyitó.")

s = d.tartalom("02 · Jóváhagyások", "A jóváhagyási pontok sora", """J0 a projekt bekapcsolása, J1 a SPEC, J2 a terv, J3 a commit, J4 az átnézés és a beolvasztás, J5 a kiadás, J6 a tanulság beépítése. Mindegyiknél egy ember dönt, és mindegyikhez tartozik technikai támasz – e nélkül a jóváhagyás csak szándék.""")
d.kep(s, str(KEP / "jovahagyasok.png"), y=1.9, h=3.75)
d.kulcs(s, "R2 (kritikus) változásnál a biztonsági felelős is jóváhagy: J1, J2, J4.", y=5.8)

s = d.tartalom("02 · RACI", "Döntésenként pontosan egy jóváhagyó", """R végrehajtja, A jóváhagyja és felel érte, C konzultál, I tájékoztatják. Ha egy sorban két A van, egyik sem felel igazán. A szervezeti döntések – eszköz, szervezeti beállítások, költségkeret – nem a csapat táblájába tartoznak, hanem a szabályzatba.""")
d.tablazat(s, ["Döntés", "Fejlesztő", "Vez. fejl.", "Termékgazda", "Átnéző", "Biztonság"],
           [["J1 SPEC", "C", "C", "A/R", "I", "C (R2: A)"], ["J2 terv, ADR", "R", "A", "C", "I", "C (R2: A)"], ["J3 commit", "A/R", "I", "–", "–", "–"],
            ["J4 átnézés, fő ág", "R", "C", "–", "A", "C (R2: A)"], ["J5 kiadás", "I", "A/R", "I", "–", "C"]], y=2.55, oszlop=[2.6, 1.6, 1.7, 1.9, 1.5, 2.15], meret=12.5, sormag=0.46)
d.kulcs(s, "Buktató: a jóváhagyás, amely csak papíron létezik. Ágvédelem nélkül a szabály nem létezik.", y=5.6)

d.szakasz("03", "Szabályzat és jog", "Mit mond ki egy oldal, és mit kényszerítenek ki a beállítások?",
          ["Egyoldalas szabályzatot ír", "Besorolja az adatokat", "Értelmezi az MI-rendeletet és a GDPR-t"], "Szakasznyitó.")

s = d.tartalom("03 · Szabályzat", "Egy oldal – és három szint, amely kikényszeríti", """A szabályzat nyolc pontja: hatály; eszközök és fiókok; adatbesorolás; munkamód kockázati osztály szerint; felelősség és jelölés; külső kapcsolatok; incidens; képzés és felülvizsgálat. Minden szabály mellett ott áll, mi kényszeríti ki – vagy hogy csak megállapodás.""")
d.kep(s, str(KEP / "szabalyzat-felepites.png"), y=1.9, h=3.75)
d.kulcs(s, "A mérés eredménye pull requestben módosítja a szabályzatot.", y=5.8)

s = d.tartalom("03 · Adatok", "Mi kerülhet a munkamenetbe?", """A munkamenet mindaz, amit az ágens lát: beolvasott fájl, parancskimenet, beillesztett szöveg. A Claude Code a munkameneteket alapértelmezés szerint 30 napig, titkosítatlanul tárolja a gépen – a beillesztett személyes adat ott marad. A szervezeti beállítás ezt rövidítheti.""")
d.tablazat(s, ["Adat", "Kerülhet?", "Feltétel"], [["nyilvános", "igen", "–"], ["belső kód és dokumentáció", "igen", "szervezeti fiók"], ["bizalmas", "korlátozottan", "hozzájárulás"], ["személyes", "csak mintaadatként", "éles adat nem"], ["titok", "nem", "bekerült: azonnali csere"]], y=2.55, oszlop=[4.0, 3.0, 4.45], meret=12.5, sormag=0.46)

s = d.tartalom("03 · Beállítások", "Amit a felhasználó nem írhat felül", """A managed beállításokat a szervezet minden gépre telepíti; semmilyen felhasználói, projekt- vagy parancssori beállítás nem írja felül. Linuxon a /etc/claude-code/managed-settings.json hordozza; a /status „Setting sources” sora mutatja, hogy érvényben van-e.""")
d.kod(s, "managed-settings.json (részlet)", ['"forceLoginMethod": "claudeai",', '"availableModels": ["sonnet", "opus", "haiku"],', '"permissions": {', '  "deny": ["Read(./.env)", "Read(./.env.*)"],', '  "disableBypassPermissionsMode": "disable" },', '"allowManagedMcpServersOnly": true,', '"strictKnownMarketplaces": [ … ],', '"cleanupPeriodDays": 14'], h=3.6, meret=12)
d.oldalkartya(s, "Mit ér el?", ["csak szervezeti fiók", "rögzített modellek", "titok nem olvasható", "megkerülő mód tiltva", "MCP és plugin csak listáról", "rövidebb átirat-megőrzés"], h=3.6)

s = d.tartalom("03 · MI-rendelet", "Alkalmazó vagy szolgáltató – és a módosított határidők", """Az alkalmazó a saját felelősségére használ MI-rendszert (a kódoló ágens használója); a szolgáltató MI-rendszert fejleszt és saját nevén üzembe helyez (például egy saját csevegőt). Az (EU) 2026/1744 rendelet („digitális omnibusz”) 2026. július 27-én lépett hatályba, és a nagy kockázatú rendszerek határidejét elhalasztotta. Oktatási célú rendszer – felvétel, tanulási eredmények értékelése – a III. melléklet szerint nagy kockázatú.""")
d.tablazat(s, ["Rendelkezés", "Alkalmazandó"], [["tiltások, MI-jártasság (4. cikk)", "2025. február 2. óta"], ["átláthatóság (50. cikk)", "2026. augusztus 2. óta"], ["jelölés a korábban piacra vitt generatív rendszereknél", "2026. december 2-ától"], ["nagy kockázatú, III. melléklet", "2027. december 2-ától"], ["nagy kockázatú, termékbe építve", "2028. augusztus 2-ától"]], y=2.85, oszlop=[7.0, 4.45], meret=12.5, sormag=0.44)

s = d.tartalom("03 · Rendezvénynaptár", "Hol érint minket a jog?", """A rendezvénynaptár nem MI-rendszer; az MCP-szervere csak nyilvános adatot ad, írási eszköz nélkül. A szervezet a Claude Code alkalmazójaként a 4. cikk alá tartozik: képzés kell. MI-vel írt, automatikusan közzétett leírásnál az 50. cikk is megszólalna. GDPR: 5. cikk – adattakarékosság, korlátozott tárolhatóság, elszámoltathatóság; 25. cikk – beépített és alapértelmezett adatvédelem; 32. cikk – biztonság, visszaállíthatóság, rendszeres tesztelés.""")
d.kartyak(s, [("5. cikk", ["nincs név a naplóban", "mentések megőrzése: K-18", "az adatvédelmi tisztviselő dönt"]),
              ("25. cikk", ["a nyilvános API", "nem ad ki nevet és e-mailt", "alapelvek, 5. pont"]),
              ("32. cikk", ["kipróbált visszaállítás", "teszt a naplóra", "mintaadat a fejlesztéshez"])], y=2.95, h=2.3, szin=[KEK, KEK, KEK], meret=13)
d.kulcs(s, "Ez értelmezés, nem jogi minősítés: MI-funkció csak a jogi terület bevonásával.", y=5.45)

d.szakasz("04", "Mérés", "Honnan tudjuk, hogy az ágens tényleg javít?",
          ["A DORA öt mérőszámát együtt nézi", "Minőséget és elégedettséget mér (SPACE)", "Kerüli a félrevezető mérőszámokat"], "Szakasznyitó.")

s = d.tartalom("04 · DORA", "Öt mérőszám, két csoport", """Átbocsátás: átfutási idő, telepítési gyakoriság, helyreállítási idő. Instabilitás: változtatási hibaarány, újramunka-arány. A DORA 2025 szerint az MI az átbocsátást már javítja, az instabilitást nem – ezért együtt kell nézni őket. A DORA óv: a mérőszám ne legyen cél, ne egyetlen számra figyeljünk, és ne hasonlítsunk össze eltérő rendszereket.""")
d.folyam(s, [("Átfutási idő", "commit → éles"), ("Gyakoriság", "telepítések száma"), ("Helyreállítás", "hibás telepítés után"), ("Hibaarány", "azonnali beavatkozás"), ("Újramunka", "nem tervezett telepítés")], y=2.75, h_fej=0.62, h_test=1.25, meret=12, szinek=[KEK, KEK, KEK, NARANCS, NARANCS])
d.kulcs(s, "Kék: átbocsátás. Narancs: instabilitás.", y=4.9)

s = d.tartalom("04 · SPACE", "Minőség és elégedettség", """Forsgren és szerzőtársai (2021) öt dimenziója: elégedettség és jóllét, teljesítmény, aktivitás, kommunikáció és együttműködés, hatékonyság és zavartalan munka. Legalább hármat érdemes együtt mérni; az aktivitás önmagában soha nem használható. A rendezvénynaptár mérési terve (docs/meresi-terv.md) szinte csak meglévő adatból dolgozik: GitHub Release-ek, telepítési napló, incidenssablon, mutációs futás, pull requestek; alapmérés a tároló előzményéből. A legfontosabb mérőszám üzleti: a nyilvános rendezvények mekkora része jelenik meg a rendszeren keresztül (SPEC 001, K-01) – ezt a termékgazda méri.""",
               lead="Félrevezető, ha cél lesz belőle: kódsor, PR-szám, generált arány, token, elfogadott javaslat.")
d.kartyak(s, [("Mérjük", ["DORA öt mérőszáma", "élesben talált hibák", "PR-méret, átnézési idő", "félévi elégedettségi kérdőív", "**üzleti cél: K-01**"]),
              ("Nem mérjük célként", ["kódsorok, pull requestek száma", "generált kód aránya", "elhasznált tokenek", "elfogadott javaslatok aránya", "**egyéni rangsor: soha**"])], y=2.6, h=2.8, szin=[ZOLD, NARANCS], meret=13)

d.szakasz("05", "Költség és képzés", "Mennyibe kerül, és hogyan marad meg a tudás?",
          ["Érti, mi hajtja a költséget", "Takarékos szokásokat alakít ki", "Képzéssel és átnézéssel őrzi a tudást"], "Szakasznyitó.")

s = d.tartalom("05 · Költség", "A kontextus a költség", """A Claude Code tokenalapon számláz; minden kérés a teljes addigi beszélgetést elküldi, gyorsítótárazással. A dokumentáció szerint nagyvállalati telepítésekben az átlag kb. 13 dollár fejlesztőnként és aktív naponként (havonta 150–250 dollár), és a felhasználók 90%-ánál 30 dollár alatt marad. A saját igényt kísérleti csoporttal érdemes felmérni.""")
d.kartyak(s, [("Hol látszik?", ["/usage a munkamenetben", "szervezeti költésjelentés", "költéskorlát: szervezet,", "csoport, egyén"]),
              ("Mi csökkenti?", ["/clear a feladatok között", "a feladathoz illő modell", "rövid CLAUDE.md, skillek", "kevesebb MCP, hookos szűrés"]),
              ("Mire figyeljünk?", ["ágenscsapatok: kb. 7× token", "pontatlan prompt: széles felderítés", "költség jelzés, nem mérce"])], y=2.75, h=2.5, szin=[KEK, ZOLD, NARANCS], meret=12.5)

s = d.tartalom("05 · Képzés", "A tudás megtartása", """A hozzáférés feltétele egy rövid képzés: az eszköz működése és korlátai, adatbesorolás, jóváhagyási pontok, incidens. Ez a 4. cikk dokumentált teljesítése is. A nagyobb kockázat szakmai: ha a fejlesztő nem érti a beolvasztott kódot, a csapat tudása elsorvad. Ellenszere: kis lépések, a commit szerzőjének felelőssége, és a „miért így?” kérdés az átnézésen.""",
               lead="Az árnyék-MI ellen is ez a legjobb válasz: kényelmes eszköz, érthető szabály, van kitől kérdezni.")
d.folyam(s, [("Képzés", "hozzáférés előtt"), ("Kis lépések", "érthető commitok"), ("Átnézés", "„miért így?”"), ("Vizsgaprojekt", "megvédett döntések")], y=2.95, h_fej=0.62, h_test=1.2, meret=12.5)

s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Álláspont", "egy oldalon"), ("2 Jóváhagyott eszköz", "szervezeti fiók"), ("3 Adatbesorolás", "titok és éles adat soha"), ("4 Felelősök", "RACI, egy A"),
       ("5 Kikényszerítés", "beállítás, hook, ágvédelem"), ("6 Jogi keret", "MI-rendelet, GDPR"), ("7 Kiegyensúlyozott mérés", "DORA, SPACE"), ("8 Költség és tudás", "keret, képzés")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "Kevés, világos szabály – amit a technika is kikényszerít.", y=5.5)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A jót és a rosszat is felnagyítja. 2. Engedély nélküli használat; a tiltás láthatatlanná teszi. 3. Két A esetén senki sem felel; J2: vezető fejlesztő. 4. A managed beállítás felülírhatatlan. 5. Szolgáltató: saját nevén üzembe helyezett MI; alkalmazó: használó. 6. A nagy kockázatúakét; 4. és 50. cikk már alkalmazandó. 7. A nyilvános API nem ad ki nevet. 8. Gyorsabb, de stabil-e? 9. Nőnek, de nem mutatnak értéket.""")
d.oldalkartya(s, "Gondold végig", ["Mit jelent, hogy az MI erősítő?", "Mi az árnyék-MI, és mi hat ellene?", "Miért csak egy A egy sorban?", "Projekt- vagy managed beállítás?", "Alkalmazó vagy szolgáltató?", "Mit halasztott el a 2026/1744?", "Hol a GDPR 25. cikke a mintában?", "Miért együtt a DORA két csoportja?", "Miért félrevezető a kódsorok száma?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/17.html", y=5.8)

s = d.tartalom("Zárás", "A 17. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/17-felelos.html · Kiindulás: m17-start · Minta: m17-kesz", lead="Hét feladat a helyzetképtől a költségkísérletig.")
d.kartyak(s, [("1 Helyzetkép", ["leltár, adatbesorolás"]), ("2 RACI", ["J1–J5, technikai támasz"]), ("3 Szabályzat", ["egy oldal"]), ("4 Beállítások", ["managed, a konténerben"]),
              ("5 Jog", ["MI-rendelet, GDPR"]), ("6 Mérés", ["DORA-szkript, SPACE"]), ("7 Költség", ["homályos vs. pontos prompt"])], y=1.95, h=2.6, meret=11.5, cimmeret=12.5)
d.kulcs(s, "Leadandó: docs/mi-szabalyzat.md, docs/meresi-terv.md, az alapmérés eredménye.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["DORA: 2025 State of AI-assisted Software Development; AI Capabilities Model; DORA metrics guide (2025–2026)",
     "Forsgren et al.: The SPACE of Developer Productivity. ACM Queue 19(1), 2021 · Becker et al.: METR, arXiv:2507.09089 (2025)",
     "Thoughtworks Technology Radar: Coding throughput as a measure of productivity (2026) · Microsoft–LinkedIn: Work Trend Index (2024)",
     "Anthropic: Claude Code Docs – Manage costs; Deploy managed settings; Data usage (2026)",
     "(EU) 2024/1689 (MI-rendelet) és (EU) 2026/1744 (digitális omnibusz) · (EU) 2016/679 (GDPR) 5., 25., 32. cikk",
     "Mintaprojekt: docs/mi-szabalyzat.md, docs/meresi-terv.md, docs/alapelvek.md, .github/pull_request_template.md (m17-kesz)"], meret=13, ter=5)

d.ment(KI / "17-felelos.pptx")
print("kész:", len(d.prs.slides), "dia")
