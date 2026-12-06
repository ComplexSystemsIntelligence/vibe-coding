#!/usr/bin/env python3
"""A 18. modul diasora: Felelős működtetés – szabályzat, szerepek, mérés.
Szerkezet: címdia → nyitó eset → napirend → egységenként céldia + tartalom + ellenőrző dia
+ „Most gyakorolj” → módszer → ismétlés → összegző feladat → a könyv tanulságai → források."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LABOR = f"{WEB}/gyakorlat/laborok/18-felelos.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 18. modul")


def napirend(egysegek, eredmenyek):
    s = d.tartalom("Napirend", "Hat egység: olvasd, ellenőrizd, gyakorold",
                   "Mutasd meg a menetet: hat egység, mindegyikben egy tanulási eredmény, rövid magyarázat, ellenőrző kérdés és gyakorlati feladat. A végén a könyv egészének tanulságai jönnek. Kérdezd meg előre: kinek van a munkahelyén írott MI-szabályzata? Ki tudja, mi áll benne?")
    for i, (a, b) in enumerate(egysegek):
        y = 1.45 + i * 0.68
        d.doboz(s, 0.87, y, 6.37, 0.54, SZURKE)
        t = d.tb(s, 1.02, y, 1.2, 0.54, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 2.2, y, 4.9, 0.54, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.oldalkartya(s, "A végére képes leszel…", eredmenyek, x=7.8, y=1.45, w=4.6, h=4.6, meret=13)


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, instrukcio):
    jel = "ABCD"
    jegyzet = (f"Helyes válasz: {jel[helyes]} – {valaszok[helyes]}. {magyarazat} "
               f"Oktatói instrukció: {instrukcio}")
    s = d.tartalom(rovat, "Ellenőrizd magad", jegyzet, lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.78
        d.doboz(s, 0.95, y, 11.45, 0.62, SZURKE)
        d.doboz(s, 0.95, y, 0.62, 0.62, KEK)
        t = d.tb(s, 0.95, y, 0.62, 0.62, jel[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=FEHER, betu=RALEWAY, igazit=PP_ALIGN.CENTER)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.75, y, 10.5, 0.62, v, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.kulcs(s, "Előbb mindenki döntsön egyedül, utána beszéljük meg.", y=5.55)


def gyakorolj(n, cim, lepesek, jegyzet):
    s = d.tartalom(f"Gyakorlat · {n}. feladat", f"Most gyakorolj: {n}. feladat", jegyzet, lead=cim)
    d.folyam(s, lepesek, y=2.15, h_fej=0.62, h_test=1.55, meret=12.5)
    d.kulcs(s, f"Gyakorlati útmutató, 18. gyakorlat, {n}. feladat", y=4.75)


# 1 – címdia
d.cimdia("Felelős működtetés: szabályzat, szerepek, mérés",
         "A vibe codingtól az ágensalapú szoftverfejlesztésig – 18. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/18-felelos.html\nGyakorlat: {LABOR}\nKiindulás és mintamegoldás: rendezvenynaptar, m18-start → m18-kesz (docs/mi-szabalyzat.md, docs/meresi-terv.md). A jogi és szabványadatok 2026. decemberi állapot szerint; a fejezet jogi tartalma tájékoztató, nem jogi tanácsadás.")

# 2 – nyitó eset
s = d.tartalom("Nyitó eset", "Rend a tárolóban, rendetlenség körülötte", """Mondd el a történetet: a csapat programja dokumentált, tesztelt, átnézett – a tárolón kívül viszont egy kolléga a névsort magáncélú csevegőfiókba másolta, egy másik „kétszer gyorsabb”, de senki sem mérte, a költség egy hónap alatt megduplázódott, és nem tudni, ki felel mindezért. Kérdezd meg: melyik a legsúlyosabb a három közül, és miért? Vezesd át: egyik sem fejlesztési hiba – a működtetés hiánya.""",
               lead="Kinek a dolga mindezt rendben tartani?")
d.kartyak(s, [("Adat", ["névsor egy", "magáncélú fiókban", "", "**Nincs adatszabály.**"]),
              ("Hatás", ["„kétszer gyorsabb”", "– de senki sem mérte", "", "**Nincs mérés.**"]),
              ("Költség", ["egy hónap alatt", "a duplájára nőtt", "", "**Nincs gazdája.**"])], y=2.55, h=2.6, szin=[PIROS, NARANCS, TURKIZ], meret=13)
d.kulcs(s, "Kevés, világos szabály – amit a beállítások és a folyamat kikényszerítenek.", y=5.45)

# 3 – napirend
napirend([("01", "Miért kell szervezeti keret?"), ("02", "Szerepek és jóváhagyás"), ("03", "A szabályzat és kikényszerítése"), ("04", "Jog és szabványok"), ("05", "Mérés"), ("06", "Költség és képzés")],
         ["megindokolja a keretet, felismeri az árnyék-MI-t", "RACI-t készít a jóváhagyásokra", "egyoldalas szabályzatot ír és kikényszerít", "értelmezi a jogot, elhelyezi a szabványokat", "jó mérőszámot választ", "kezeli a költséget és a tudást"])

# ---- 1. egység
d.szakasz("01", "Miért kell szervezeti keret?", "Miért nem elég az egyéni fegyelem?",
          ["Megérti, miért erősítő az MI", "Felismeri az árnyék-MI-t", "Tudja, miért kell mérni"],
          "Célmondat: e szakasz után a résztvevő megindokolja, miért kell az ágenses fejlesztéshez szervezeti keret, és felismeri az árnyék-MI-t.")

s = d.tartalom("01 · Kutatás", "Az MI erősítő: a jót és a rosszat is felnagyítja", """A DORA 2025 szerint a szoftverfejlesztők 90%-a használ MI-t; a fő megállapítás, hogy a jól szervezett csapatokat gyorsítja, a széttagolt szervezetek gyengeségeit felnagyítja. A hét felerősítő képesség közül az első a világos és ismert MI-álláspont. A Microsoft–LinkedIn 2024-es felmérésében az MI-t használók 78%-a saját eszközt vitt be: ez az árnyék-MI. A METR kísérletében a fejlesztők gyorsulást éreztek, miközben 19%-kal lassabbak voltak. Tévképzet: „tiltsuk be, és kész” – a tiltás csak láthatatlanná teszi a használatot.""")
d.nagyszamok(s, [("90%", "használ MI-t a szoftverfejlesztésben", "DORA 2025"), ("78%", "saját MI-eszközt visz be a munkahelyére", "Microsoft–LinkedIn, 2024"), ("+19%", "megoldási idő – miközben gyorsulást éreztek", "METR 2025")], y=1.9, h=2.9)
d.kulcs(s, "Árnyék-MI ellen nem a tiltás hat, hanem a jóváhagyott, kényelmes eszköz és a világos adatszabály.", y=5.2)

ellenorzo("01 · Ellenőrzés", "Miért nem elég az árnyék-MI ellen az MI-eszközök tiltása?",
          ["mert a tiltás nem szünteti meg a használatot, csak láthatatlanná teszi", "mert a tiltás jogilag nem lehetséges", "mert az árnyék-MI nem jelent kockázatot", "mert a tiltás drágább, mint az előfizetés"], 0,
          "A kockázat a feltételekben van: magáncélú fióknál más az adatkezelés. A jóváhagyott, kényelmes eszköz és a világos adatszabály váltja ki a megkerülést.",
          "Kérdezd meg, ki használt már munkára magáncélú MI-fiókot. Ne ítélkezz: a cél annak megértése, miért kényelmesebb.")

gyakorolj(1, "Helyzetkép: mi éri el a projektet?",
          [("Leltár", "beállítások, MCP, munkafolyamatok"), ("Kérdezés", "fiókok, eszközök a tárolón kívül"), ("Besorolás", "nyilvános … titok"), ("Bővítő", "halálos hármas a leltárban?")],
          "A tárolóból sok minden kiderül, az árnyék-MI viszont nem: ezt csak kérdezéssel lehet megtudni. Párban dolgozzanak: az egyik kérdez, a másik a „kolléga”.")

# ---- 2. egység
d.szakasz("02", "Szerepek és jóváhagyás", "Ki dönt, és mi kényszeríti ki a döntést?",
          ["Kijelöli a szerepeket", "RACI-t készít a J1–J5 pontokra", "Technikai támaszt rendel minden jóváhagyáshoz"],
          "Célmondat: e szakasz után a résztvevő kijelöli a szerepeket és a jóváhagyási felelősséget. Idézd fel az 5. fejezet jóváhagyási pontjait.")

s = d.tartalom("02 · RACI", "Döntésenként pontosan egy jóváhagyó", """R végrehajtja, A jóváhagyja és felel érte, C-vel egyeztetni kell, I-t tájékoztatni kell. Ha egy sorban két A van, egyik sem felel igazán. Minden jóváhagyáshoz technikai támasz kell: a beolvasztáshoz ágvédelem és kötelező CI, a specifikációhoz a fejléc és a jóváhagyó pull request. A CI-ben futó ágensátnézés tanácsot ad, nem kapu. A szervezeti döntések (eszköz, beállítások, költségkeret) nem a csapat táblájába, hanem a szabályzatba tartoznak.""")
d.tablazat(s, ["Döntés", "Fejlesztő", "Vez. fejl.", "Termékgazda", "Átnéző", "Biztonság"],
           [["J1 specifikáció", "C", "C", "A/R", "I", "C (R2: A)"], ["J2 terv, döntésnapló", "R", "A", "C", "I", "C (R2: A)"], ["J3 commit", "A/R", "I", "–", "–", "–"],
            ["J4 átnézés, fő ág", "R", "C", "–", "A", "C (R2: A)"], ["J5 kiadás", "I", "A/R", "I", "–", "C"]], y=1.6, oszlop=[2.6, 1.6, 1.7, 1.9, 1.5, 2.15], meret=12.5, sormag=0.46)
d.kulcs(s, "Buktató: a jóváhagyás, amely csak papíron létezik. Ágvédelem nélkül a szabály nem létezik.", y=5.0)

ellenorzo("02 · Ellenőrzés", "Hány A (jóváhagyó, elszámoltatható) szerepelhet egy RACI-táblázat egy sorában?",
          ["pontosan egy", "legalább kettő, a biztonság kedvéért", "bármennyi, ha egyetértenek", "egy sem, ha van R"], 0,
          "Ha kettő van, mindkettő a másikra hagyatkozik, és végül senki sem felel.",
          "Kérj egy példát a csoport saját munkahelyéről, ahol egy döntésnek két „gazdája” volt. Mi lett belőle?")

gyakorolj(2, "Szerepek és RACI a mintaprojektre",
          [("RACI", "J1–J5, öt szerep"), ("Ellenőrzés", "soronként egy A"), ("Támasz", "mi kényszeríti ki?"), ("Kérdés", "az ágensátnézés betűje")],
          "Mire figyelj: az ágens hajlamos két A-t adni a specifikációhoz (termékgazda és vezető fejlesztő). Ez jó vitaindító.")

# ---- 3. egység
d.szakasz("03", "A szabályzat és kikényszerítése", "Mit mond ki egy oldal, és mit kényszerítenek ki a beállítások?",
          ["Egyoldalas szabályzatot ír", "Besorolja az adatokat", "Szervezeti beállításokkal kikényszerít"],
          "Célmondat: e szakasz után a résztvevő megfogalmazza a szabályzat fő elemeit, és beállításokkal kikényszeríti a betartását.")

s = d.tartalom("03 · Kikényszerítés", "Egy oldal – és amit a felhasználó nem írhat felül", """A szabályzat nyolc pontja: hatály; eszközök és fiókok; adatbesorolás; munkamód kockázati osztály szerint; felelősség és jelölés; külső kapcsolatok; incidens; képzés és felülvizsgálat. Minden szabály mellett: mi kényszeríti ki, vagy „csak megállapodás”. A managed beállításokat a szervezet minden gépre telepíti, semmi sem írja felül; Linuxon /etc/claude-code/managed-settings.json, a /status mutatja. Az átiratok alapértelmezés szerint 30 napig titkosítatlanul maradnak a gépen. Futó eset: a mintaprojekt docs/mi-szabalyzat.md fájlja.""")
d.kod(s, "managed-settings.json (részlet)", ['"forceLoginMethod": "claudeai",', '"availableModels": ["sonnet", "opus", "haiku"],', '"permissions": {', '  "deny": ["Read(./.env)", "Read(./.env.*)"],', '  "disableBypassPermissionsMode": "disable" },', '"allowManagedMcpServersOnly": true,', '"strictKnownMarketplaces": [ … ],', '"cleanupPeriodDays": 14'], h=3.6, meret=12)
d.oldalkartya(s, "Adatbesorolás", ["nyilvános: igen", "belső: szervezeti fiókkal", "bizalmas: hozzájárulással", "személyes: csak mintaadat", "titok: soha"], h=3.6)
d.kulcs(s, "Ami csak megállapodás, azt a képzés és az átnézés tartja életben.", y=5.75)

ellenorzo("03 · Ellenőrzés", "Mi különbözteti meg a managed beállításokat a projekt .claude/settings.json fájljától?",
          ["semmilyen felhasználói, projekt- vagy parancssori beállítás nem írja felül őket", "csak a CI-ban érvényesek", "csak tanácsok, a projektbeállítás kötelező", "nincs különbség, csak a fájl helye más"], 0,
          "A projektbeállítást a felhasználó kiegészítheti; a szervezeti beállítás a legfelső szint.",
          "Ha van idő, mutasd meg a konténerben a /status kimenetét a beállítás előtt és után.")

gyakorolj(3, "Egyoldalas szabályzat és szervezeti beállítások",
          [("Tervezet", "nyolc pont, kikényszerítéssel"), ("Felolvasás", "egy nem fejlesztő társnak"), ("Beállítás", "a konténerben, /etc alatt"), ("Próba", ".env, MCP, megkerülő mód – elakad?")],
          "Mire figyelj: a forceLoginMethod és forceLoginOrgUUID sort hagyják ki, ha nem szervezeti fiókkal dolgoznak. A gyakorlat végén a fájlt törölni kell. Saját gépen ezt a részt ne végezzék el.")

# ---- 4. egység
d.szakasz("04", "Jog és szabványok", "Minek kell megfelelni, és mihez mérjük magunkat?",
          ["Alkalmazó vagy szolgáltató?", "Ismeri a GDPR fejlesztői cikkeit", "Elhelyezi a munkát az SSDF, az ISO/IEC 42001 és az OWASP keretében"],
          "Célmondat: e szakasz után a résztvevő értelmezi az MI-rendelet és a GDPR fejlesztői vonatkozásait, és elhelyezi a munkát a fő szabványok keretében. Hangsúlyozd: ez értelmezés, nem jogi tanácsadás.")

s = d.tartalom("04 · Jog", "Alkalmazó vagy szolgáltató – és a módosított határidők", """Alkalmazó: a saját felelősségére használ MI-rendszert (a kódoló ágens használója). Szolgáltató: MI-rendszert fejleszt, és a saját nevén üzembe helyezi (például egy saját csevegőt). Az (EU) 2026/1744 rendelet 2026. július 27-én lépett hatályba, és elhalasztotta a nagy kockázatú rendszerek határidejét. Oktatási célú rendszer – felvétel, tanulási eredmények értékelése – a III. melléklet szerint nagy kockázatú. GDPR: 5. cikk alapelvek, 25. cikk beépített adatvédelem, 32. cikk biztonság. Futó eset: a rendezvénynaptár nem MI-rendszer; a szervezet alkalmazóként a 4. cikk alá tartozik.""")
d.tablazat(s, ["Rendelkezés", "Alkalmazandó"], [["tiltások, MI-jártasság (4. cikk)", "2025. február 2. óta"], ["átláthatóság (50. cikk)", "2026. augusztus 2. óta"], ["nagy kockázatú, III. melléklet", "2027. december 2-ától"], ["nagy kockázatú, termékbe építve", "2028. augusztus 2-ától"]], y=1.6, oszlop=[7.0, 4.45], meret=13, sormag=0.5)
d.kartyak(s, [("GDPR 5. cikk", ["adattakarékosság, elszámoltathatóság"]), ("GDPR 25. cikk", ["beépített, alapértelmezett adatvédelem"]), ("GDPR 32. cikk", ["biztonság, visszaállíthatóság, tesztelés"])], y=4.25, h=1.25, szin=[KEK, KEK, KEK], meret=12.5, cimmeret=13.5)

s = d.tartalom("04 · Szabványok", "Négy keret az ágenses fejlesztéshez", """NIST SSDF (SP 800-218, 1.1-es változat, 2022): a biztonságos fejlesztés gyakorlatai négy csoportban – a szervezet felkészítése, a szoftver védelme, jól védett szoftver előállítása, válasz a sebezhetőségekre; az 1.2-es változat 2025 decemberében tervezetként jelent meg. SP 800-218A (2024): kiegészítés, ha a termék maga tartalmaz MI-t. ISO/IEC 42001:2023: MI-irányítási rendszer bármely MI-t nyújtó vagy használó szervezetnek – ebbe illeszkedik a szabályzat, a RACI és a mérés. OWASP: Top 10 for LLM Applications 2025 és Top 10 for Agentic Applications 2026 – a fenyegetésmodell kiindulópontja; a kódoló ágens maga is ágensalapú alkalmazás. Halálos hármas (Willison 2025): privát adat + nem megbízható tartalom + kifelé kommunikálás egy munkamenetben.""")
d.tablazat(s, ["Keret", "Kinek", "Mire használjuk"], [["NIST SSDF (SP 800-218)", "szoftvert előállítók", "a fejlesztési folyamat gyakorlatai"], ["NIST SP 800-218A", "MI-t fejlesztők, beszerzők", "ha a termék MI-t tartalmaz"], ["ISO/IEC 42001:2023", "MI-t nyújtó vagy használó szervezet", "irányítási rendszer: szabályzat, szerep, mérés"], ["OWASP LLM 2025, Agentic 2026", "LLM- és ágensalapú rendszerek", "fenyegetésmodell"]], y=1.6, oszlop=[3.6, 3.6, 4.25], meret=12.5, sormag=0.55)
d.kulcs(s, "Halálos hármas: privát adat, nem megbízható tartalom és kifelé kommunikálás ne legyen együtt.", y=4.6)

ellenorzo("04 · Ellenőrzés", "Mikor válik egy szervezet az MI-rendelet szerint szolgáltatóvá?",
          ["ha MI-rendszert fejleszt, és a saját nevén forgalomba hozza vagy üzembe helyezi", "ha a fejlesztői munkához kódoló ágenst használ", "ha a fejlesztett szoftver adatbázist használ", "ha a munkatársai MI-képzésen vesznek részt"], 0,
          "A kódoló ágens használója alkalmazó; szolgáltatóvá az válik, aki saját MI-funkciót épít a termékébe.",
          "Tévképzet: „mivel ágenssel fejlesztünk, a szoftverünk MI-rendszer”. Nem: a fejlesztett szoftver rendeltetése dönt.")

gyakorolj(4, "Jog, szabványok és fenyegetésmodell",
          [("Jogi lista", "kérdések, felelősök, nem minősítés"), ("Fenyegetésmodell", "OWASP ágenslista, tíz pont"), ("Hiány", "hol nincs kontroll?"), ("Bővítő", "kutatási szoftver reprodukálhatósága")],
          "Mire figyelj: az ágens hajlamos emlékezetből cikkszámot idézni – kérd, hogy minden hivatkozás mellett álljon az „ellenőrizendő” jelölés, és ellenőrizzék a forrásban.")

# ---- 5. egység
d.szakasz("05", "Mérés", "Honnan tudjuk, hogy az ágens tényleg javít?",
          ["A DORA öt mérőszámát együtt nézi", "Minőséget és elégedettséget mér (SPACE)", "Kerüli a félrevezető mérőszámokat"],
          "Célmondat: e szakasz után a résztvevő kiválasztja a megfelelő mérőszámokat, és elkerüli a félrevezetőket. A DORA-mérőszámokat az 5. fejezet már bevezette.")

s = d.tartalom("05 · Mérés", "Mit mérünk – és mit soha célként", """DORA: átbocsátás (átfutási idő, telepítési gyakoriság, helyreállítás) és instabilitás (hibaarány, újramunka) – együtt, mert a DORA 2025 szerint az MI az átbocsátást javítja, az instabilitást nem. SPACE: legalább három dimenzió; az aktivitás önmagában soha. Szabályok: alapmérés, becsült és tényleges idő egy mintán, csapatszintű értelmezés, olcsó mérés. Futó eset: a rendezvénynaptár mérési terve meglévő adatból dolgozik; a legfontosabb mérőszám üzleti, a termékgazda méri.""",
               lead="Goodhart: ha egy mutatóból cél lesz, megszűnik jó mutató lenni.")
d.kartyak(s, [("Mérjük", ["DORA öt mérőszáma együtt", "élesben talált hibák", "PR-méret, átnézési idő", "elégedettségi kérdőív", "**az üzleti célt**"]),
              ("Nem mérjük célként", ["kódsorok, pull requestek", "generált kód aránya", "elhasznált tokenek", "elfogadott javaslatok", "**egyéni rangsor: soha**"])], y=2.0, h=3.0, szin=[ZOLD, NARANCS], meret=13)
d.kulcs(s, "Az érzet és a mért hatás eltérhet: alapmérés nélkül nincs következtetés.", y=5.3)

ellenorzo("05 · Ellenőrzés", "Miért kell a DORA átbocsátási és instabilitási mérőszámait együtt nézni?",
          ["mert a gyorsabb szállítás csak akkor érték, ha nem jár több hibás kiadással", "mert külön-külön nem számíthatók ki", "mert az instabilitás mindig az átbocsátás fordítottja", "mert a DORA csak egy összesített számot közöl"], 0,
          "A DORA 2025 szerint az MI az átbocsátást már javítja, az instabilitást nem.",
          "Kérdezd meg: mit mutatna egy olyan csapat, amely kétszer annyit telepít, de minden második telepítés után vissza kell állni?")

gyakorolj(5, "Mérési terv a DORA-mérőszámokkal",
          [("Szkript", "scripts/dora.py, teszttel"), ("Alapmérés", "a saját tárolón"), ("Kiegészítés", "minőség, folyamat, SPACE"), ("Kizárás", "amit nem mérünk célként")],
          "Mire figyelj: kevés adatból a mérőszámok egy része értelmetlen – ez maga is tanulság. A szkript jelölje a közelítéseket, és ne becsüljön.")

# ---- 6. egység
d.szakasz("06", "Költség és képzés", "Mennyibe kerül, és hogyan marad meg a tudás?",
          ["Érti, mi hajtja a költséget", "Takarékos szokásokat alakít ki", "Képzéssel és átnézéssel őrzi a tudást"],
          "Célmondat: e szakasz után a résztvevő kezeli a költséget, és megőrzi a tudást a csapatban.")

s = d.tartalom("06 · Költség és tudás", "A kontextus a költség – a megértés a tőke", """A Claude Code tokenalapon számláz; minden kérés a teljes addigi beszélgetést elküldi. A dokumentáció szerint nagyvállalati átlag kb. 13 dollár fejlesztőnként és aktív naponként; a saját igényt kísérleti csoporttal érdemes felmérni. A költség jelzés, nem mérce. A nagyobb kockázat szakmai: ha a fejlesztő nem érti a beolvasztott kódot, a csapat tudása elsorvad. Ellenszer: kis lépések, a szerző felelőssége, a „miért így?” kérdés, kezdőknél mentorálás. A képzés egyben az MI-rendelet 4. cikkének teljesítése. Gyorsítótár: munka közben a modellváltás, a gyors mód, a tömörítés és az eszközlista változása drága kört okoz; a módváltás, a skill, az alágens és a /rewind nem – a /usage a találati arányt is mutatja. A szakértelem nem pótolható: az Anthropic 2026-os, mintegy 400 000 munkamenetet elemző vizsgálatában a kezdőnek ítélt felhasználók munkamenetei 15%-ban, a legalább középhaladóké 28–33%-ban zárultak igazolt sikerrel, és az ágens terelése inkább a szakterület ismeretéből fakadt, mint a kódírás készségéből.""")
d.kartyak(s, [("Hol látszik?", ["/usage a munkamenetben", "szervezeti költésjelentés", "költéskorlát: szervezet,", "csoport, egyén"]),
              ("Mi csökkenti?", ["/clear a feladatok között", "illő modell, kímélt gyorsítótár", "rövid CLAUDE.md, skillek", "pontos prompt"]),
              ("Mi őrzi a tudást?", ["képzés a hozzáférés előtt", "kis, érthető commitok", "„miért így?” az átnézésen", "időnként MI nélkül"])], y=1.6, h=3.2, szin=[KEK, ZOLD, TURKIZ], meret=12.5)
d.kulcs(s, "Az ágenscsapatok nagyjából hétszer annyi tokent használnak – óvatosan a párhuzamossággal.", y=5.1)

ellenorzo("06 · Ellenőrzés", "Mi határozza meg leginkább a Claude Code tokenhasználatát?",
          ["a kontextus mérete, mert minden kérés a teljes addigi beszélgetést elküldi", "egyedül a gépelt prompt hossza", "a fejlesztő gépének teljesítménye", "a tároló fájljainak száma, beolvasás nélkül is"], 0,
          "Ezért a /clear a feladatok között az egyik leghatásosabb takarékossági szokás.",
          "Kösd össze a 2. fejezet kontextusablakról tanultakkal: ugyanaz a mechanizmus okozza a minőségromlást és a költséget.")

gyakorolj(6, "Költség: homályos és pontos prompt",
          [("Homályos", "„nézd át és javítsd fel”"), ("Visszavonás", "git restore ."), ("Pontos", "fájl, függvény, elvárás, teszt"), ("Összevetés", "/usage, /context")],
          "Mire figyelj: a két munkamenet legyen friss (/clear), különben az összevetés értelmetlen. A tanulság nem csak a költség: a pontos prompt kevesebb fájlt olvas, és jobb eredményt ad.")

# ---- zárás
s = d.tartalom("Összefoglalás", "A módszer nyolc lépésben", "Kérd meg a csoportot, hogy mindenki nevezze meg, melyik lépés hiányzik leginkább a saját szervezetéből.")
lep = [("1 Álláspont", "egy oldalon"), ("2 Jóváhagyott eszköz", "szervezeti fiók"), ("3 Adatbesorolás", "titok és éles adat soha"), ("4 Felelősök", "RACI, egy A"),
       ("5 Kikényszerítés", "beállítás, hook, ágvédelem"), ("6 Jog és szabvány", "MI-rendelet, GDPR, SSDF, OWASP"), ("7 Mérés", "DORA, SPACE"), ("8 Költség, tudás", "keret, képzés")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "Kevés, világos szabály – amit a technika is kikényszerít.", y=5.5)

s = d.tartalom("Ismétlés", "Korábbi fejezetekből", """Kevert ismétlés. Válaszok: 1. Az 5. fejezet jóváhagyási pontjai: J1 specifikáció, J2 terv, J3 commit, J4 átnézés és beolvasztás, J5 kiadás. 2. A DORA-mérőszámok átbocsátást és instabilitást mérnek. 3. A promptinjektálás: idegen szöveg utasításként hat; minden olvasott szöveg adat. 4. A hook a Claude Code által végrehajtott, determinisztikus kikényszerítés (4. fejezet).""")
d.oldalkartya(s, "Emlékszel még?", ["5. fejezet: melyik jóváhagyási pont mit zár le?", "5. fejezet: mit mérnek a DORA-mérőszámok?", "14. fejezet: mi a promptinjektálás, és mi véd ellene?", "4. fejezet: miért hook, és nem CLAUDE.md-sor?"], x=0.95, y=1.45, w=11.45, h=3.9, meret=14.5)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/18.html", y=5.6)

s = d.tartalom("Összegző feladat", "Szervezeti keret egy mappában", f"Az összegző feladat a teljes fejezetet átfogja: szabályzat, RACI, beállítások, fenyegetésmodell és mérési terv egy választott csapatra, egymásra hivatkozva, a „csak megállapodás” listával. A bemutatón a társ a vezető, aki az előfizetésről dönt. Gyakorlat: {LABOR}#sec-labor-18-osszegzo",
               lead="Egy csapat, öt dokumentum, amelyek egymásra hivatkoznak.")
d.folyam(s, [("Szabályzat", "egy oldal"), ("RACI", "egy A soronként"), ("Beállítások", "managed tervezet"), ("Fenyegetések", "OWASP ágenslista"), ("Mérés", "DORA, SPACE")], y=2.3, h_fej=0.62, h_test=1.3, meret=12.5)
d.kulcs(s, "Találd meg a hibát: két A, papíron létező jóváhagyás, kódsor-rangsor, éles adat a munkamenetben.", y=4.75)

# ---- a könyv tanulságai
s = d.tartalom("A könyv tanulságai", "Amit érdemes megtartani", """Ez a dia a könyv egészét zárja, összhangban a kézikönyv Zárszavával. Ne olvasd fel: kérd meg a résztvevőket, hogy előbb maguk írjanak fel három elvet, amelyet a félévből megtartanának, aztán vessétek össze a listával. A tíz mondat a Zárszó „Amit érdemes megtartani” listája. Mindegyiknél kérdezd meg: hol találkoztunk vele? (1. – 1., 2. – 1. és 2., 3. – 2., 4. – 3., 5. – 7., 6. – 8., 7. – 6. és 13., 8. – 14., 9. – 15. és 16., 10. – 4. és 18. fejezet.)""")
d.kartyak(s, [("Munkamód és ellenőrzés", ["**1** A munkamódot a feladat kockázata választja, nem az eszköz.",
                           "**2** A magabiztos válasz nem bizonyíték.",
                           "**3** Amit a modell nem lát, azt kitalálja.",
                           "**4** A tilalom jogosultság, nem kérés.",
                           "**5** A specifikáció az elsődleges termék."]),
              ("Folyamat és felelősség", ["**6** Előbb a terv, aztán a kód.",
                           "**7** Ellenőrizhetőség nélkül nincs kész.",
                           "**8** Aki írta, nem lehet az egyetlen ellenőr.",
                           "**9** Ami gépre bízható, az gépre kerül; a visszafordíthatatlan döntés emberé.",
                           "**10** Minden hiba csak egyszer forduljon elő."])], y=1.45, h=4.2, szin=[KEK, TURKIZ], meret=16.5)
d.kulcs(s, "Az eszközök cserélődnek, ezek az elvek maradnak.", y=5.85)

s = d.tartalom("A könyv tanulságai", "Mi változik, mi marad – és hogyan tovább", """Zárógondolat: a modellek és az eszközök hónapról hónapra változnak; a könyv parancsai és beállításai is elavulnak majd. Ami marad: a specifikáció, az ellenőrizhetőség, az emberi jóváhagyás, a kontextus gondozása, a biztonság és a felelősség. Naprakész maradni a hivatalos dokumentációval és a könyv változásnaplójával lehet. Hogyan tovább: vizsgaprojekt a felelős-MI-nyilatkozattal, első saját projekt egy szabállyal az első commitban, a módszer bevitele a csapatba, hozzájárulás a nyílt tananyaghoz. Az utolsó mondat a Zárszó záró gondolata: a kód egyre kevésbé az ember keze munkája, a felelősség viszont teljes egészében az emberé marad.""",
               lead="A kód egyre kevésbé az ember keze munkája – a felelősség teljes egészében az emberé marad.")
d.kartyak(s, [("Változik", ["modellek és változatok", "parancsok, beállítások", "árak és csomagok", "szabályozási határidők"]),
              ("Marad", ["specifikáció, ellenőrizhetőség", "emberi jóváhagyás", "kontextus, biztonság", "felelősség"]),
              ("Hogyan tovább", ["vizsgaprojekt és nyilatkozat", "első saját projekt", "a módszer a csapatban", "hozzájárulás a tananyaghoz"])], y=2.2, h=2.8, szin=[NARANCS, ZOLD, KEK], meret=13)
d.kulcs(s, f"Zárszó: {WEB}/kezikonyv/zarszo.html", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["DORA: 2025 State of AI-assisted Software Development; AI Capabilities Model; DORA metrics guide",
     "Forsgren et al.: The SPACE of Developer Productivity, ACM Queue 19(1), 2021 · Becker et al.: METR, arXiv:2507.09089 (2025)",
     "Thoughtworks Technology Radar (2026) · Microsoft–LinkedIn: Work Trend Index (2024) · Willison: The lethal trifecta (2025)",
     "Anthropic: Claude Code Docs – Manage costs; Managed settings; Data usage (2026)",
     "(EU) 2024/1689 és (EU) 2026/1744 · (EU) 2016/679 (GDPR) 5., 25., 32. cikk",
     "NIST SP 800-218 (2022), SP 800-218A (2024), SP 800-218 Rev. 1 tervezet (2025) · ISO/IEC 42001:2023 · OWASP Top 10 for LLM Applications 2025; Top 10 for Agentic Applications 2026",
     "Barker et al.: Introducing the FAIR Principles for research software, Scientific Data 9, 622 (2022)"], meret=12.5, ter=5)

d.ment(KI / "18-felelos.pptx")
print("kész:", len(d.prs.slides), "dia")
