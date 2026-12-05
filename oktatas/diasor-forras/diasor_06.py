#!/usr/bin/env python3
"""A 6. modul diasora: Követelmény és specifikáció – amit az ágensnek tudnia kell.
Használat:  python3 diasor_06.py  →  ../diasorok/06-specifikacio.pptx
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 6. modul")

# 1 ------------------------------------------------------------------------
d.cimdia("Követelmény és specifikáció\namit az ágensnek tudnia kell",
         "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 6. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""Nyitó dia. A modul a könyv II. részének központi fejezete: itt születik meg a mintaprojekt (rendezvénynaptár) első specifikációja, amelyre a további modulok épülnek.
Időkeret: 90 perces előadás + a 6. gyakorlat (2–4 óra).
Kézikönyv: {WEB}/kezikonyv/fejezetek/06-specifikacio.html
Gyakorlat: {WEB}/gyakorlat/laborok/06-specifikacio.html""")

# 2 ------------------------------------------------------------------------
s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", """Az alkalom öt szakaszból áll, a kézikönyv fejezetének szerkezetét követve. A jobb oldalon a tanulási eredmények: ezekre épülnek az ellenőrző kérdések a szakaszok végén és az önellenőrző teszt.
Módszer: minden fogalomhoz definíció, példa a rendezvénynaptárból és egy kipróbált mintaprompt.""")
for i, (a, b) in enumerate([("01", "Miért a specifikáció?"), ("02", "A követelménymérnökség eszköztára"), ("03", "Specifikáció MI-ágenssel"),
                            ("04", "A SPEC.md: felépítés, mélység, élet"), ("05", "Futó eset: a rendezvénynaptár"), ("Zárás", "Módszer, kérdések, gyakorlat")]):
    y = 1.5 + i * 0.66
    d.doboz(s, 0.87, y, 6.37, 0.52, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.52, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.52, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", [
    "elhelyezi a saját munkáját a vibe coding és a spec-vezérelt fejlesztés skáláján",
    "célból történetet, kritériumot, EARS-követelményt és tesztet vezet le",
    "interjúval specifikációt készíttet az ágenssel, és függetlenül átnézeti",
    "kockázattal arányos, élő SPEC.md-t kezel"], x=7.8, y=1.5, w=4.6, h=4.6, meret=13.5)

# 3 ------------------------------------------------------------------------
s = d.tartalom("Nyitó eset", "Húsz perc alatt kész – és mégsem az", """Mesélj: egy titkárság munkatársa ennyit kér az ágenstől: „Készíts egy rendezvénynaptárt az egyetemnek.” Húsz perc múlva működő, szép alkalmazás fut. Másnap a kommunikációs iroda három kérdést tesz fel (a három kártya).
A lényeg: az ágens nem hagyta nyitva a kérdéseket, hanem eldöntötte őket – a leggyakoribb minta szerint. Bárki közzétehet, nincs médiaigény, minden nyilvános. Kérdezd meg a hallgatóságot: ki döntött volna így?
Átvezetés: a modul arról szól, hogyan kerüljük el, hogy az ágens találja ki, mit kell építeni.""",
               lead="„Készíts egy rendezvénynaptárt az egyetemnek.” – a kérés egy mondat, a ki nem mondott döntés tucatnyi.")
d.kartyak(s, [("Ki hagyja jóvá?", ["„És ki hagyja jóvá, mielőtt kikerül a honlapra?”", "", "Az ágens döntése: **bárki közzétehet.**"]),
              ("Hol a médiaigény?", ["„Hol jelzi a szervező, hogy fotóst és sajtóközleményt kér?”", "", "Az ágens döntése: **sehol.**"]),
              ("Ki láthatja?", ["„Ki láthatja a belső, csak munkatársaknak szóló eseményeket?”", "", "Az ágens döntése: **mindenki.**"])],
          y=1.95, h=3.4, szin=[NARANCS, NARANCS, NARANCS])
d.kulcs(s, "Ami a kérésből hiányzik, azt a modell a legvalószínűbb mintával pótolja – magabiztosan, de nem a mi szándékunk szerint.")

# 4 ------------------------------------------------------------------------
d.szakasz("01", "Miért a specifikáció?", "Mi változott a követelmények szerepében, amikor a kódot egyre nagyobb részben ágens írja?",
          ["Megmagyarázza, miért az ágens irányítóeszköze a specifikáció", "Elhelyezi a munkáját a spec-first – spec-anchored – spec-as-source skálán", "Megkülönbözteti a specifikációt és az állandó projektkontextust"],
          "Szakasznyitó. Kérdés a teremnek: hányan kezdtek már úgy egy feladatot az ágenssel, hogy egy mondatot írtak be? Mi lett az eredmény?")

# 5 ------------------------------------------------------------------------
s = d.tartalom("01 · Miért a specifikáció?", "Az ágens kitölti a hézagokat", """A nyelvi modell a kontextusból és a tanult mintákból dolgozik (2. modul). Ami nincs a kontextusban, azt a legvalószínűbb folytatással pótolja. A specifikáció ezért a döntéseket teszi láthatóvá, mielőtt a kódban rejtve rögzülnének.
Karpathy 2025. februári bejegyzése nevezte el a vibe codingot: a kódot nem olvassuk, hiba esetén újrapróbáljuk. Felfedezésre jó – a hiányzó döntésekkel azonban nem tud mit kezdeni.
A Claude Code dokumentációja (Best practices): ha nem tudjuk pontosan, mit akarunk, az ágens kérdezzen ki minket, amíg meg tudja írni a SPEC.md-t; az építés új munkamenetben induljon; ugyanez a fájl lesz az átnézés mércéje.""",
               lead="A kódírás olcsó lett; a szándék pontos megfogalmazása és az eredmény ellenőrzése nem.")
d.folyam(s, [("Rövid kérés", "„Rendezvénynaptár.” Egy mondat, tucatnyi kimondatlan döntés."),
             ("Hiányzó döntés", "Szerepkörök, jóváhagyás, láthatóság, ütközés, közzététel."),
             ("Legvalószínűbb minta", "A modell a tanult mintákból választ – nem kérdez, ha nem kérjük."),
             ("Rejtett döntés a kódban", "Magabiztos, következetes, de nem a miénk; később drága kibontani.")],
         szinek=[KEK, KEK, NARANCS, PIROS], h_test=2.1)
d.kulcs(s, "Specifikáció: az ember és az ágens közös szerződése – mit kell elkészíteni, mit nem, és miből látszik, hogy kész.", y=5.35)

# 6 ------------------------------------------------------------------------
s = d.tartalom("01 · Miért a specifikáció?", "Spec-first, spec-anchored, spec-as-source", """Birgitta Böckeler (Thoughtworks, martinfowler.com, 2025. október 15.) három eszközt (Kiro, Spec Kit, Tessl) vizsgálva három szintet különböztetett meg:
– spec-first: a specifikáció a feladat előtt irányít, utána elavulhat;
– spec-anchored: megmarad, a funkcióval együtt változik;
– spec-as-source: az ember csak a specifikációt szerkeszti, a kód generált (ma kísérleti cél).
A könyv a spec-anchored szintet ajánlja: a specifikáció a kóddal együtt él, a teszteket a REQ-azonosítók kötik hozzá.
A Thoughtworks Technology Radar 2025 novemberében „Assess” kategóriába sorolta a megközelítést.""",
               lead="A szándék rögzítésének skálája – a könyv ajánlása a spec-anchored munkamód.")
d.kep(s, str(KEP / "sdd-spektrum.png"), y=1.95, h=3.35)
d.kulcs(s, "A specifikáció akkor ér valamit, ha a kóddal együtt él – és tesztek kötik össze a kettőt.", y=5.5)

# 7 ------------------------------------------------------------------------
s = d.tartalom("01 · Miért a specifikáció?", "Három dokumentum, három szerep", """Gyakori hiba, hogy a funkcióleírás a CLAUDE.md-be kerül, vagy a mindig érvényes parancsok a SPEC.md-be. Böckeler megkülönbözteti a specifikációt (egy funkció viselkedése) és az állandó projektkontextust (memory bank: szabályfájlok, architektúra, termékleírás).
A Spec Kit „alkotmánynak” hívja a projekt nem alku tárgyát képező alapelveit.
A kérdés mindig ugyanaz: mindig érvényes, vagy csak erre a feladatra?""",
               lead="Mindig érvényes, vagy csak erre a feladatra?")
d.kartyak(s, [("CLAUDE.md", ["Minden munkamenetbe betöltődik.", "**Parancsok, eltérő konvenciók, buktatók.**", "Rövid: minden sora minden feladatnál figyelmet köt le."]),
              ("Alapelvek", ["A projekt nem alku tárgyát képező döntései.", "**„Minden végponthoz integrációs teszt.”**", "**„Személyes adat nem kerül naplóba.”**"]),
              ("SPEC.md", ["Egyetlen funkció viselkedése.", "**Cél, hatókör, nem-cél, REQ, elfogadás, NFR, nyitott kérdések, ellenőrzés.**", "A funkcióval együtt változik."])],
          y=1.95, h=3.35, szin=[KEK, TURKIZ, NARANCS])
d.kulcs(s, "A CLAUDE.md-be nem kerül funkcióleírás; a SPEC.md-be nem kerülnek a mindig érvényes parancsok.", y=5.5)

# 8 ------------------------------------------------------------------------
s = d.tartalom("01 · Miért a specifikáció?", "Mit tanultunk az első eszközökből?", """Böckeler tapasztalatai: az egyik eszköz egy kis hibajavításból négy felhasználói történetet és tizenhat elfogadási kritériumot generált; a hosszú, ismétlődő Markdown-fájlok átnézése fárasztó; az ágens időnként figyelmen kívül hagyta a specifikáció egyes részeit (például újra létrehozott egy már meglévő osztályt).
Két következtetés: (1) a mélység a kockázattal arányos (4. szakasz); (2) a specifikáció betartását ellenőrizni kell – tesztekkel és független átnézéssel.""",
               lead="A specifikáció nem biztosíték – a betartását ellenőrizni kell.")
d.kartyak(s, [("Túl sok papír", ["Kis hibajavításból 4 történet és 16 elfogadási kritérium.", "", "**Ellenszer:** a mélység a kockázattal arányos (R0–R2)."]),
              ("Nehéz átnézni", ["Hosszú, ismétlődő, generált Markdown-fájlok.", "", "**Ellenszer:** rövid sablon, azonosítók, nem-célok."]),
              ("Hamis biztonságérzet", ["Az ágens a specifikáció egyes részeit figyelmen kívül hagyta.", "", "**Ellenszer:** tesztek a REQ-ekre, átnézés a SPEC ellen."])],
          y=1.95, h=3.35, szin=[PIROS, PIROS, PIROS])
d.kulcs(s, "Specifikáció + futtatható ellenőrzés + független átnézés – a három együtt ad kontrollt.", y=5.5)

# 9 ------------------------------------------------------------------------
d.szakasz("02", "A követelmény-mérnökség eszköztára", "Milyen bevált formák teszik a szándékot egyértelművé és ellenőrizhetővé?",
          ["Célból történetet, kritériumot, követelményt és tesztet vezet le", "EARS-mintával és Given–When–Then formában fogalmaz", "Felismeri a homályos, nem tesztelhető követelményt"],
          "Szakasznyitó. A követelménymérnökség eszközei évtizedes tapasztalatból csiszolódtak; az MI-ágens korában is ezek adják a jó specifikáció alapját.")

# 10 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "A szándéktól a tesztig – nyomon követhetően", """Öt szint: üzleti cél → user story → elfogadási kritérium → EARS-követelmény → automatikus teszt.
A nyomon követhetőség (traceability) kétirányú: egy tesztről kideríthető, melyik követelményt igazolja; egy követelményről, hogy van-e tesztje. Ehhez kellenek az azonosítók (REQ-012), a commitüzenetben és a teszt nevében is.
Az ágenses munkában ezért értékes: az átnézésnél az ágens és az ember is végig tudja járni, hogy minden követelménynek van-e megvalósítása és tesztje.""",
               lead="Minden állítás visszavezethető egy célra, és előre vezethető egy ellenőrzésig.")
d.kep(s, str(KEP / "spec-szintek.png"), y=1.9, h=3.45)
d.kulcs(s, "Azonosító nélkül nincs nyomon követés; nyomon követés nélkül nincs „minden követelmény kész”.", y=5.5)

# 11 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "User story és INVEST", """User story: „szerepként szeretném a képességet, hogy az érték” (Cohn, 2004). Nem a teljes követelmény, hanem egy beszélgetés kiindulópontja.
INVEST (Bill Wake, 2003): független, megtárgyalható, értéket adó, becsülhető, kicsi, tesztelhető.
Jeff Patton történettérképe (2014) a felhasználó útja mentén rendezi a sok kis történetet, és a prioritás szerint vág belőle kiadásokat. A 4. modulban a rendezvénynaptár történettérképét is elkészítjük.""",
               lead="„Szervezőként be szeretném küldeni a rendezvényemet jóváhagyásra, hogy megjelenjen az egyetemi naptárban.”")
d.kartyak(s, [("I", ["**Független**", "más történettől nem függ"]), ("N", ["**Megtárgyalható**", "nem szerződés, hanem beszélgetés"]),
              ("V", ["**Értéket ad**", "a felhasználónak vagy a megrendelőnek"]), ("E", ["**Becsülhető**", "a csapat meg tudja ítélni a méretét"]),
              ("S", ["**Kicsi**", "egy iterációba belefér"]), ("T", ["**Tesztelhető**", "van elfogadási kritériuma"])],
          y=2.05, h=2.5, cimmeret=24, meret=13)
d.kulcs(s, "A történet a „miért”-et őrzi meg – a kritérium és a követelmény a „mit” pontosítja.", y=4.95)

# 12 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "Elfogadási kritérium: Given–When–Then", """A viselkedésvezérelt fejlesztés (BDD, Dan North, 2006) háromrészes formája: adott kiinduló állapot, egy esemény, a várt eredmény. Gojko Adzic (2011): a csapat konkrét példákon egyezik meg, és a példákból automatikus tesztek lesznek.
Mutasd meg: a második és harmadik kritérium a hibás és a tiltott utat írja le – ezeket hagyja ki leggyakrabban az ágens, ha nem kérjük.""")
d.kod(s, "Példa · a beküldés elfogadási kritériumai", [
    "AC-020a (REQ-020, REQ-021)", "  Adott  egy teljes piszkozat,", "  amikor a szervező beküldi,", "  akkor  az állapot „beküldött”,", "         és a jóváhagyók értesítést kapnak.", "",
    "AC-002a (REQ-002)", "  Adott  egy piszkozat helyszín nélkül,", "  amikor a szervező beküldi,", "  akkor  a rendszer nem fogadja el,", "         és megnevezi a hiányzó mezőt.", "",
    "AC-022a (REQ-022)", "  Adott  egy beküldött rendezvény,", "  amikor a szervező módosítja az időpontot,", "  akkor  a rendszer ezt nem engedi."], h=4.35, meret=11.5)
d.oldalkartya(s, "Mi ez, mikor használd?", ["Minden funkcionális követelményhez legalább egy", "A hibás és tiltott utat is írd le", "Egy kritérium = egy forgatókönyv", "Hivatkozzon REQ-azonosítóra", "Ebből lesz az automatikus teszt"], h=4.35)

# 13 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "EARS: öt mondatsablon a követelményekhez", """Az EARS-t (Easy Approach to Requirements Syntax) a Rolls-Royce-nál dolgozták ki hajtóműszabályozó rendszerek követelményeihez (Mavin és mtsai, IEEE RE’09). Kis szabálykészlet, amely a kétértelműséget, a túlzott összetettséget és a homályosságot szűri ki: minden követelmény az öt sablon egyikébe illeszthető.
Magyarul a kötőszavak jól visszaadják a mintákat. A kötelező erőt a jelen idejű kijelentő mód hordozza („a rendszer rögzíti”); a „kellene”, „lehetőleg” óhajt csinál a követelményből.
A Big EARS (2010) a minták kombinálását is leírja (például állapot + esemény).""")
d.tablazat(s, ["Minta", "Sablon", "Példa a rendezvénynaptárból"], [
    ["Általános", "A rendszer …", "A rendszer minden rendezvényhez rögzíti a szervező egységet és legalább egy felelőst."],
    ["Eseményvezérelt", "Amikor …, a rendszer …", "Amikor a szervező beküldi a rendezvényt, a rendszer „beküldött” állapotba teszi."],
    ["Állapotvezérelt", "Amíg …, a rendszer …", "Amíg a rendezvény beküldött, a rendszer a szervezőnek csak a megjegyzés módosítását engedi."],
    ["Nem kívánt", "Ha …, akkor a rendszer …", "Ha a jóváhagyó N munkanapon belül nem dönt, akkor a rendszer emlékeztetőt küld."],
    ["Opcionális", "Ahol …, a rendszer …", "Ahol médiamegjelenést igényeltek, a rendszer felveszi az igényt a kommunikációs feladatok közé."]],
    y=1.55, oszlop=[1.9, 2.75, 6.8], meret=12.5, sormag=0.6)
d.kulcs(s, "Egy követelmény = egy sablon = egy állítás = egy (vagy több) teszt.", y=5.55)

# 14 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "Mitől jó egy követelmény?", """Az ISO/IEC/IEEE 29148:2018 a jó egyedi követelmény ismérvei: szükséges, megfelelő szintű, egyértelmű, teljes, egyetlen állítás, megvalósítható, ellenőrizhető, helyes, szabálykövető. A halmaz: teljes, ellentmondásmentes, megvalósítható, érthető, validálható.
A gyakorlatban három kérdés szűri ki a hibák többségét (a három kártya).
Példa a harmadikra: „A rendszer Redis-gyorsítótárat használ” – ez tervezési döntés, a helye a PLAN.md vagy egy ADR (7. modul).""",
               lead="ISO/IEC/IEEE 29148: szükséges, egyértelmű, egyetlen állítás, megvalósítható, ellenőrizhető …")
d.kartyak(s, [("Ellenőrizhető?", ["Le tudnád írni a tesztet, amely eldönti, teljesül-e?", "", "Ha nem: **homályos.**"]),
              ("Egyetlen állítás?", ["„és”, „valamint” köt össze két viselkedést?", "", "Ha igen: **bontsd ketté** – külön azonosító, külön teszt."]),
              ("Megoldás-semleges?", ["A viselkedést írja le, nem a megvalósítást?", "", "Ha nem: **tervezési döntés** – PLAN.md vagy ADR."])],
          y=1.95, h=3.35, szin=[ZOLD, ZOLD, ZOLD])
d.kulcs(s, "A követelmény azt mondja meg, MIT tegyen a rendszer – a HOGYAN a terv dolga.", y=5.5)

# 15 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "Homályosból mérhető", """A nem funkcionális követelményeket hagyják ki az ágensek a leggyakrabban, mert a kérésben ritkán szerepelnek, és a kód nélkülük is „működik”.
A számok kezdetben becslések lehetnek – a lényeg, hogy legyen mihez mérni, és a termékgazda tudatosan döntsön. A követelményműhely-alkalmazás (6. gyakorlat) a homályos kifejezések listáját automatikusan jelöli.
Pohl és Rupp (2015) tankönyve részletesen tárgyalja az átalakítás technikáit.""")
d.tablazat(s, ["Homályos", "Mérhető (javaslat, a termékgazda dönt)"], [
    ["„Legyen gyors.”", "NFR-01 A nyilvános havi nézet 2000 rendezvény mellett a 95. percentilisben 500 ms alatt töltődik be."],
    ["„Legyen akadálymentes.”", "NFR-02 A nyilvános felület megfelel a WCAG 2.2 AA szintnek; az automatikus ellenőrzés nem jelez súlyos hibát."],
    ["„Legyen biztonságos.”", "NFR-04 Minden módosító végpont ellenőrzi a szerepkört és a szervezeti egységet; a nyilvános API csak olvasható."],
    ["„Értesítse az érintetteket.”", "REQ-021 Amikor a rendezvény beküldött állapotba kerül, a rendszer e-mailt küld az egység minden jóváhagyójának."],
    ["„Szükség esetén jelezze az ütközést.”", "REQ-005 Amikor … ugyanazon a napon ugyanannak a karnak kiemelt rendezvénye van, a rendszer figyelmeztet, de nem tilt."]],
    y=1.5, oszlop=[3.4, 8.05], meret=12.5, sormag=0.66)
d.kulcs(s, "Gyanús szavak: gyors, egyszerű, felhasználóbarát, megfelelő, szükség szerint, stb., érintettek, lehetőleg.", y=5.6)

# 16 -----------------------------------------------------------------------
s = d.tartalom("02 · Eszköztár", "Prioritás és nem-célok: MoSCoW", """MoSCoW (Clegg és Barker, 1994): must, should, could, won’t (this time). Az első kiadásba csak a „must” kerül.
A won’t lista a specifikáció Nem cél szakasza: ez véd a hatókör-kúszás ellen, amelyre az ágensek hajlamosak („ha már ott vagyunk…”), és az átnézésnél mérce.
Rendezvénynaptár: a teremfoglalás, a résztvevői regisztráció, az ismétlődő rendezvények és a hírlevél ebben a körben nem cél.""")
d.kartyak(s, [("[M] Must", ["Nélküle nincs kiadás.", "", "Beküldés, jóváhagyás, közzététel, jogosultság."]),
              ("[S] Should", ["Fontos, de átmenetileg kiváltható.", "", "Emlékeztető, ütközésfigyelmeztetés."]),
              ("[C] Could", ["Ha belefér.", "", "Szűrés több szempont szerint, exportok."]),
              ("Won’t – Nem cél", ["Most szándékosan nem.", "", "Teremfoglalás, regisztráció, hírlevél."])],
          y=1.55, h=3.6, szin=[KEK, TURKIZ, TURKIZ2, NARANCS])
d.kulcs(s, "A kimondott nem-cél a legolcsóbb védekezés a hatókör-kúszás ellen.", y=5.4)

# 17 -----------------------------------------------------------------------
d.szakasz("03", "Specifikáció MI-ágenssel", "Mire jó a nyelvi modell a követelmények feltárásában, és hogyan kérdezzünk, illetve kérdeztessünk?",
          ["Értelmezi a kutatási eredményeket az LLM-ek követelménymérnöki szerepéről", "Kiválasztja a feladathoz illő munkamódot", "Interjút vezettet és függetlenül átnézeti a specifikációt"],
          "Szakasznyitó. Kérdés: kinél fordult már elő, hogy az ágens olyan szabályt írt a kódba, amelyet senki nem kért?")

# 18 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Mit mutatnak a kutatások?", """Zadenoori és mtsai (arXiv 2509.11446, 2025): 74, 2023–2024 között megjelent elsődleges tanulmány; a kutatások többsége a feltárásra és validálásra használja a modelleket – szemben a korábbi korszakkal, amikor a hibakeresés és az osztályozás dominált.
Cheng és mtsai (arXiv 2409.06741): 105 cikk 2019–2024 között; a korai fázisok túlsúlya; kihívás a megbízhatóság és a szakterületi tudás.
Krishna és mtsai (RE@Next! 2024): GPT-4 és CodeLlama egy egyetemi klubkezelő rendszer követelményspecifikációját kezdő mérnök szintjén, teljes és következetes vázlatként készítette el, érdemi időmegtakarítással.
Következtetés: jó kérdező, gyors vázlatíró, figyelmes hibakereső – de nem ismeri a szervezet valós szabályait.""")
d.nagyszamok(s, [("74", "elsődleges tanulmány (2023–2024): a fő alkalmazás a követelmények feltárása és validálása", "Zadenoori és mtsai, 2025"),
                 ("105", "cikk (2019–2024): a korai fázisok túlsúlya; kihívás a megbízhatóság és a szakterületi tudás", "Cheng és mtsai, 2024"),
                 ("kezdő", "mérnök szintjén teljes, következetes SRS-vázlat, érdemi időmegtakarítással", "Krishna és mtsai, RE@Next! 2024"),
                 ("0", "üzleti szabályt ismer a modell a szervezetünkről – amit nem mondtunk el, azt kitalálja", "a gyakorlati tapasztalat")],
             y=1.5, h=3.75)
d.kulcs(s, "Jó kérdező, gyors vázlatíró, figyelmes hibakereső – a döntés és a szervezeti tudás az emberé.", y=5.5)

# 19 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Négy bevált munkamód", """1. Interjú után az ágens ír – az alapértelmezett: nagyobb vagy kevéssé ismert funkció.
2. Az ember ír, az ágens hiányt keres – jól ismert terület, gyorsabb így.
3. Jegyből tervezet – kisebb feladat; a hiányt kérdésként gyűjti, nem találja ki.
4. Prototípusból visszafejtett specifikáció – a vibe coding prototípusból csak specifikációval lesz termék; a prototípus kódja legfeljebb minta.""")
d.kartyak(s, [("Interjú → SPEC", ["Az ágens kérdez, mi válaszolunk, ő ír a sablon szerint.", "", "**Nagy vagy új funkció.**"]),
              ("Ember ír, ágens keres", ["Vázlat tőlünk; az ágens szélső esetet, ellentmondást, homályt keres.", "", "**Ismert terület.**"]),
              ("Jegyből tervezet", ["gh issue view → elfogadási kritériumok; hiány = kérdés.", "", "**Kis funkció, R1.**"]),
              ("Prototípusból spec", ["A vibe-prototípus viselkedéséből spec-vázlat; kimondatlan döntések listája.", "", "**Felfedezés után.**"])],
          y=1.55, h=3.6)
d.kulcs(s, "Bármelyik úton: a specifikációt ember hagyja jóvá (J1), és a megvalósítás új munkamenetben indul.", y=5.4)

# 20 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Az interjúmódszer folyamata", """Lila: az ágens dolgozik (felderítés csak olvasva, interjú, vázlat, független átnézés). Narancs: emberi szerkesztés és döntés. Zöld: jóváhagyási pont (J1, Definition of Ready).
Az AskUserQuestion feleletválasztós kérdéseket tesz fel, saját válasz mindig írható. Körönként legfeljebb 3–4 kérdés, a nyilvánvalókat kihagyva.
Az új munkamenet azért fontos, mert az interjú kontextusa tele van elvetett változatokkal és feltevésekkel.""",
               lead="Az ágens felderít, kérdez és vázlatot ír – a döntés és a jóváhagyás az emberé.")
d.kep(s, str(KEP / "spec-interju-folyamat.png"), y=1.95, h=3.5)
d.kulcs(s, "Új kérdés vagy ellentmondás? Vissza az interjúhoz – nem a kódban dől el.", y=5.6)

# 21 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Jó kérdés, rossz kérdés", """A rossz kérdésre mindig ugyanaz a válasz („Fontos a biztonság?” – „Igen.”). A jó kérdés választás elé állít, és következménye van a tervre.
Gyakorlat a teremben: fogalmazz meg egy erős kérdést a lemondásról vagy a jóváhagyás utáni módosításról.""")
d.tablazat(s, ["Terület", "Gyenge kérdés", "Erős kérdés"], [
    ["Szerepkörök", "Kik használják?", "Ki teheti közzé: (a) bármely szervező, (b) az egység jóváhagyója, (c) a kommunikációs iroda?"],
    ["Állapotok", "Kell jóváhagyás?", "Elutasításkor a rendezvény (a) törlődik, (b) indoklással piszkozatba kerül, (c) archiválódik?"],
    ["Szélső eset", "Mi van ütközéskor?", "Két rendezvény ugyanarra a napra: (a) tiltjuk, (b) figyelmeztetünk, (c) nem kezeljük?"],
    ["Adatvédelem", "Kell GDPR?", "A felelős neve és e-mail-címe megjelenhet a nyilvános naptárban?"],
    ["Hatókör", "Mi legyen még benne?", "A teremfoglalás ebben a körben nem cél. Egyetértesz?"]],
    y=1.45, oszlop=[1.8, 2.6, 7.05], meret=12.5, sormag=0.66)
d.kulcs(s, "Jó kérdés: választás elé állít, és a válasznak következménye van.", y=5.6)

# 22 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Mintaprompt: specifikációs interjú", """A prompt négy eleme: hatókör (mit specifikálunk), forrás (sablon, projektleírás), minta (EARS, Given–When–Then), ellenőrzés (nyitott kérdések, nincs kód).
A „Ne találj ki üzleti szabályt” mondat a legfontosabb: ez tereli a bizonytalanságot a Nyitott kérdések közé.
A fejlesztői készlet pluginban ugyanez skillként: /fejlesztoi-keszlet:spec-interview.""")
d.kod(s, "Mintaprompt · interjú → SPEC.md", [
    "Szeretném elkészíteni: [rövid leírás, jegyszám].", "Interjúztass végig az AskUserQuestion eszközzel,", "egyszerre legfeljebb négy kérdéssel.", "",
    "Kérdezz a szerepkörökről, az állapotokról, a szélső", "esetekről, az adatokról és az adatvédelemről, a minőségi", "elvárásokról, és arról, mi nem tartozik a hatókörbe.", "",
    "Ha mindent lefedtünk, írd meg a specs/[id]/SPEC.md", "fájlt a @docs/templates/SPEC.md sablon szerint.", "Ne találj ki üzleti szabályt: amire nem kaptál", "választ, az a Nyitott kérdések közé kerüljön.", "Ne írj kódot."], h=4.4, meret=12)
d.oldalkartya(s, "Miért így?", ["Hatókör + forrás + minta + ellenőrzés", "Kérdésszám-korlát: átlátható körök", "Sablon: összevethető, átnézhető kimenet", "Nyitott kérdés kitalált szabály helyett", "Kód tilos: a döntés előbb"], h=4.4)

# 23 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Független átnézés friss kontextusban", """Aki írta, nehezen látja a saját hiányait – az ágens is, mert a munkamenetben ott vannak a korábbi feltevései. Ezért alágens nézi át, amely csak a SPEC.md-t és a sablont látja.
A Claude Code dokumentációja ugyanezt javasolja a megvalósítás ellenőrzésére: minden követelmény megvalósult-e, a szélső eseteknek van-e tesztje – és „skip style”.
A „stílust hagyd ki” kitétel lényeges: a hibakeresésre kért bíráló mindig talál valamit; ha minden megjegyzést elfogadunk, a specifikáció és a kód fölöslegesen bonyolult lesz.""")
d.kod(s, "Mintaprompt · átnézés alágenssel", [
    "Egy alágenssel nézesd át a @specs/[id]/SPEC.md", "fájlt. Csak ezt és a sablont lássa. Ellenőrizze:", "",
    "1. minden REQ azonosított, egyetlen ellenőrizhető", "   állítás;", "2. minden REQ-hez van elfogadási kritérium;", "3. az NFR-ek számszerűek;", "4. szerepelnek a nem-célok;",
    "5. van-e ellentmondó vagy kitaláltnak tűnő", "   üzleti szabály.", "", "Csak a helyességet és a teljességet érintő", "hiányokat jelezze, a stílust ne.", "Kimenet: táblázat – hely, probléma, javaslat."], h=4.4, meret=11.5)
d.oldalkartya(s, "A pluginban", ["/fejlesztoi-keszlet:spec-review", "spec-reviewer alágens: csak olvas", "Minden jelzésről ember dönt: elfogad, elvet, nyitott kérdés", "Ugyanez kódra: code-reviewer a SPEC ellen"], h=4.4)

# 24 -----------------------------------------------------------------------
s = d.tartalom("03 · Ágenssel", "Gyakori buktató: a kitalált üzleti szabály", """Az ágens vázlatában ilyen mondat áll: „A rendezvényt legkésőbb 14 nappal a kezdés előtt be kell küldeni.” Senki nem mondta. Lehet, hogy jó szabály – de nem a modell dönti el.
Minden szám, határidő, jogosultsági szabály és kivétel, amelyet nem az érintettektől kaptunk: vagy a Nyitott kérdések közé kerül felelőssel, vagy forrást kap. Az átnézésnél ezeket kell elsőként keresni.""",
               lead="„A rendezvényt legkésőbb 14 nappal a kezdés előtt be kell küldeni.” – Ki mondta?")
d.kartyak(s, [("Felismerés", ["Szám, határidő, jogosultság, kivétel a vázlatban.", "", "**Honnan jön?** Interjúválasz, dokumentum – vagy sehonnan?"]),
              ("Kezelés", ["Forrás nélkül: **Nyitott kérdés**, felelőssel.", "", "K-03 Hány munkanap után menjen emlékeztető? – felelős: jóváhagyók"]),
              ("Megelőzés", ["Promptban: **„Ne találj ki üzleti szabályt.”**", "", "CLAUDE.md-ben szabály; átnézésnél első szempont."])],
          y=1.95, h=3.35, szin=[PIROS, NARANCS, ZOLD])
d.kulcs(s, "A legsúlyosabb specifikációs hiba nem a hiányzó szabály, hanem a csendben kitalált.", y=5.5)

# 25 -----------------------------------------------------------------------
d.szakasz("04", "A SPEC.md: felépítés, mélység, élet", "Mit tartalmazzon a specifikáció, mekkora legyen, és hogyan él együtt a kóddal?",
          ["A sablon szerint, önmagában megálló SPEC.md-t készít", "A kockázati osztályhoz illeszti a mélységet", "Élő dokumentumként kezeli a jóváhagyás után"],
          "Szakasznyitó. A SPEC.md a könyv munkafolyamatának első dokumentuma; a PLAN.md és a TASKS.md erre épül (7–8. modul).")

# 26 -----------------------------------------------------------------------
s = d.tartalom("04 · SPEC.md", "A SPEC.md tíz szakasza", """A Claude Code dokumentációja szerint a jól használható specifikáció önmagában megáll: megnevezi az érintett fájlokat és interfészeket, kimondja, mi esik a hatókörön kívül, és végponttól végpontig tartó ellenőrzési lépéssel zárul.
Az utolsó szakasz teszi a „késznek látszik” helyébe a „kész”-t: ha az ágens tudja, mit kell lefuttatnia, a saját munkáját is ellenőrizni tudja.
A sablon a kézikönyv A. függelékében és a plugin templates/ mappájában található.""")
d.tablazat(s, ["#", "Szakasz", "Mire válaszol?"], [
    ["1", "Cél és üzleti indoklás", "Mi a probléma, kinek, mi javul?"], ["2–3", "Hatókör, Nem cél", "Mit szállítunk most, és mit szándékosan nem?"],
    ["4", "Szereplők, forgatókönyvek", "Kik, milyen úton?"], ["5", "Funkcionális követelmények", "REQ-azonosító, EARS, MoSCoW"],
    ["6", "Elfogadási kritériumok", "Given–When–Then, REQ-hivatkozással"], ["7", "Nem funkcionális követelmények", "Számszerűen: teljesítmény, hozzáférhetőség, adatvédelem"],
    ["8", "Komponensek, interfészek", "Amennyire ismert – a részlet a PLAN.md dolga"], ["9–10", "Nyitott kérdések, ellenőrzés", "Felelőssel; végrehajtható lépések a „kész”-hez"]],
    y=1.45, oszlop=[0.8, 3.9, 6.75], meret=12.5, sormag=0.47)
d.kulcs(s, "Önmagában megálló specifikáció: hatókör, nem-cél, interfészek, és egy lépés, amelyből kiderül: kész.", y=5.85)

# 27 -----------------------------------------------------------------------
s = d.tartalom("04 · SPEC.md", "A mélység a kockázattól függ", """Egy elírás javításához nem kell specifikáció, egy jogosultsági funkcióhoz igen. Az osztályt a J1 jóváhagyáskor a termékgazda és a vezető fejlesztő közösen rögzíti.
A rendezvények jóváhagyási funkciója R2: szerepköröket, jogosultságot és személyes adatot érint.
Ez a válasz a „túl sok papír” kritikára (8. dia).""")
d.tablazat(s, ["Osztály", "Példa a rendezvénynaptárból", "A specifikáció mélysége"], [
    ["R0 – felfedező", "prototípus a havi nézet kinézetére; egyszeri importszkript", "rövid célleírás a jegyben; külön ágon; termékbe csak specifikációval"],
    ["R1 – standard", "új szűrő a nyilvános nézetben; iCal-export", "rövid SPEC.md: cél, nem-célok, 3–8 REQ, elfogadási kritériumok"],
    ["R2 – kritikus", "szerepkörök és jogosultság; személyes adat; migráció", "teljes SPEC.md, adatvédelmi és biztonsági NFR, ADR, biztonsági átnézés"]],
    y=1.6, oszlop=[2.1, 4.4, 4.95], meret=13, sormag=0.85)
d.kulcs(s, "Annyi specifikáció, amennyi a kockázathoz kell – se több, se kevesebb.", y=5.3)

# 28 -----------------------------------------------------------------------
s = d.tartalom("04 · SPEC.md", "Jóváhagyás és élő specifikáció", """J1: a termékgazda jóváhagyja a SPEC.md-t (Definition of Ready). J2: a vezető fejlesztő a PLAN.md-t. J3: a fejlesztő a commitot. J4: az átnéző a változtatást – a SPEC ellen.
Ha megvalósítás közben kiderül, hogy valami nem tartható, nem az ágens dönt csendben: a SPEC.md módosul pull requestben, és a jóváhagyó újra ránéz.
Három szokás elég: commitüzenet REQ-hivatkozással (feat(REQ-012): …), REQ-azonosító a teszt nevében, követelmény–teszt táblázat a PR-ban.""",
               lead="Az eltérés a specifikációba kerül vissza, nem a kódban dől el.")
d.kep(s, str(KEP / "spec-eletciklus.png"), y=1.95, h=3.45)
d.kulcs(s, "feat(REQ-012): … · test_req_012 · követelmény–teszt táblázat a PR-ban – ennyi a nyomon követés.", y=5.6)

# 29 -----------------------------------------------------------------------
s = d.tartalom("04 · SPEC.md", "Ellenőrző lista a jóváhagyás előtt", """Ezt a listát használja a termékgazda (J1), a spec-reviewer alágens és a gyakorlat értékelése is.
Tipp: a lista nyomtatva a jóváhagyói megbeszélésen is jól működik.""")
d.oldalkartya(s, "A SPEC.md kész a jóváhagyásra, ha…", [
    "minden követelménynek van azonosítója, és egyetlen, ellenőrizhető állítás",
    "minden funkcionális követelményhez van elfogadási kritérium, és minden kritérium létező REQ-re hivatkozik",
    "a nem-célok kifejezetten szerepelnek",
    "a nem funkcionális követelmények számszerűek, és a termékgazda döntött róluk",
    "nincs homályos kifejezés",
    "nincs forrás nélküli üzleti szabály; a bizonytalan pontok felelőssel ellátott nyitott kérdések",
    "a végponttól végpontig tartó ellenőrzés lépései végrehajthatók"], x=0.95, y=1.45, w=11.45, h=4.45, meret=15)
d.kulcs(s, "Hét pont – ha mind teljesül, a funkció indítható (Definition of Ready).", y=6.05)

# 30 -----------------------------------------------------------------------
d.szakasz("05", "Futó eset: a rendezvény-naptár", "Hogyan születik meg a mintaprojekt első specifikációja?",
          ["Rögzíti a szereplőket és a rendszerhatárt", "Az interjú döntéseiből követelményeket ír", "Felismeri a nyitott kérdéseket és felelőseiket"],
          "Szakasznyitó. A mintaprojekt a könyv minden modulján végigfut; itt kapja meg az első jóváhagyott dokumentumát (m06-kesz címke).")

# 31 -----------------------------------------------------------------------
s = d.tartalom("05 · Rendezvénynaptár", "Szereplők és rendszerhatár", """Kiinduló helyzet: több szervezeti egység rendezvényei e-mailekben, táblázatokban, a honlapszerkesztők postafiókjában. Ütközések, késve érkező média- és szervezési igények, elavult honlapi adatok.
Szerepkörök: szervező, egységgazda, jóváhagyó, kommunikációs munkatárs, látogató (és munkatárs a belső rendezvényekhez). Külső rendszerek: egyetemi SSO, honlap, értesítési csatornák.
A rendszerhatár rögzítése az első lépés a nem-célok kimondása felé: a teremfoglalás például kívül esik.""",
               lead="Több egység, több szerepkör, egy közös naptár – honlapon és mobilon.")
d.kep(s, str(KEP / "rendezveny-kontextus.png"), y=1.9, h=3.6)
d.kulcs(s, "Ami a dobozon kívül van (teremfoglalás, regisztráció), az ebben a körben nem cél.", y=5.6)

# 32 -----------------------------------------------------------------------
s = d.tartalom("05 · Rendezvénynaptár", "Négy döntés, amely nélkülünk az ágensre maradt volna", """Egy ilyen méretű funkciónál az első interjú jellemzően három-négy körben tíz-tizenöt kérdést tesz fel. A mintaprojekt kiinduló specifikációjához ez a négy döntés született (a kézikönyv 6.5. szakasza).
Hasonlítsd össze a nyitó eset három kérdésével: most mindegyikre van emberi válasz.""")
d.kartyak(s, [("Közzététel", ["Csak az egység jóváhagyójának döntése után.", "", "A kommunikációs iroda nem hagy jóvá, de a médiaigényt ő fogadja be."]),
              ("Láthatóság", ["Három szint:", "**nyilvános**, **egyetemi belső** (bejelentkezés után), **egységen belüli**."]),
              ("Ütközés", ["Ugyanaz a kar, ugyanaz a nap, két kiemelt rendezvény:", "**figyelmeztetés, nem tiltás.**", "Teremfoglalás: nem cél."]),
              ("Médiaigény", ["Fotós, videós, sajtóközlemény, közösségi média – **határidővel**,", "a rendezvénnyel együtt rögzítve."])],
          y=1.45, h=3.75, szin=[ZOLD, ZOLD, ZOLD, ZOLD])
d.kulcs(s, "A nyitó eset három kérdésére most emberi döntés felel – írásban, azonosítóval.", y=5.45)

# 33 -----------------------------------------------------------------------
s = d.tartalom("05 · Rendezvénynaptár", "Részlet a specifikációból", """Figyeld meg: a REQ-026 tartalmaz egy nyitott paramétert (N), amely a K-03 kérdésre hivatkozik – az azonosító és a szerkezet már most stabil.
A MoSCoW-betű szögletes zárójelben áll. Az NFR-03 egy adatvédelmi döntést tesz ellenőrizhetővé.
A teljes mintamegoldás a rendezvenynaptar tároló m06-kesz címkéjén: specs/001-rendezvenyek/SPEC.md (24 REQ, 20 elfogadási kritérium, 5 NFR, 7 nyitott kérdés).""")
d.kod(s, "specs/001-rendezvenyek/SPEC.md (részlet)", [
    "Kockázati osztály: R2 (szerepkörök, személyes adat)", "",
    "REQ-020 [M] Amikor a szervező beküldi a piszkozatot,", "  a rendszer „beküldött” állapotba teszi.",
    "REQ-022 [M] Amíg a rendezvény „beküldött” állapotú, a", "  rendszer a szervezőnek csak a megjegyzés módosítását", "  és a beküldés visszavonását engedi.",
    "REQ-026 [S] Ha egy beküldött rendezvényről N munkanapon", "  belül nem születik döntés, akkor a rendszer", "  emlékeztetőt küld.  (N: K-03)", "",
    "NFR-03 A felelősök neve és e-mail-címe a nyilvános", "  felületen és API-ban nem jelenik meg.", "",
    "K-03 Hány munkanap után menjen emlékeztető?", "  — felelős: a jóváhagyók képviselője"], h=4.5, meret=11)
d.oldalkartya(s, "Mit mutat?", ["Azonosító + prioritás + EARS", "Nyitott paraméter hivatkozással", "Adatvédelem mint ellenőrizhető NFR", "Nyitott kérdés felelőssel"], h=4.5)

# 34 -----------------------------------------------------------------------
s = d.tartalom("05 · Rendezvénynaptár", "A módszer csomagban: a /spec-interview skill", """A fejlesztői készlet plugin skillje a modul módszerét csomagolja: felderítés csak olvasva, interjú legfeljebb négy kérdéssel körönként, kockázati osztály javaslata, SPEC.md a sablon szerint, és zárásként a spec-review és az új munkamenet javaslata.
disable-model-invocation: true – csak kézzel indítható, mert a specifikáció elindítása emberi döntés.
Telepítés: claude plugin marketplace add ComplexSystemsIntelligence/vibe-coding; claude plugin install fejlesztoi-keszlet@vibe-coding""")
d.kod(s, "eszkoztar/fejlesztoi-keszlet/skills/spec-interview/SKILL.md", [
    "---", "name: spec-interview", "description: Specifikációs interjú egy új funkcióhoz,", "  amelynek eredménye a specs/<azonosító>/SPEC.md …",
    "argument-hint: \"[azonosító] [rövid leírás]\"", "disable-model-invocation: true", "allowed-tools: Read, Grep, Glob, Bash(gh issue view *)", "---", "",
    "1. Bemenet: jegy, projektleírás, alapelvek", "2. Felderítés, csak olvasva", "3. Interjú: ≤ 4 kérdés körönként, területenként",
    "4. Kockázati osztály javaslata (R0–R2)", "5. SPEC.md a sablon szerint – ne találj ki", "   üzleti szabályt", "6. Zárás: nyitott kérdések, J1, spec-review"], h=4.5, meret=11)
d.oldalkartya(s, "Skill vagy prompt?", ["Ismétlődő munkafolyamat → skill", "Egy helyen javítható, verziózott", "Az egész csapat ugyanúgy dolgozik", "Kézi indítás: az ember dönt", "Részletek: 16. modul"], h=4.5)

# 35 -----------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hét lépésben", """Összefoglaló a kézikönyv összefoglaló dobozából. Ezt a hét lépést követi a 6. gyakorlat és a /spec-interview skill is.""")
lep = [("1 Cél és osztály", "probléma, érték; R0–R2"), ("2 Felderítés", "csak olvasva"), ("3 Interjú", "szerepkör, állapot, szélső eset, adat, minőség, hatókör"),
       ("4 Vázlat", "REQ + EARS, GWT, NFR, nem-cél, nyitott kérdés"), ("5 Átnézés", "friss alágens, csak helyesség"), ("6 Jóváhagyás", "termékgazda, J1"), ("7 Építés, élet", "új munkamenet; eltérés → SPEC")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.25, meret=12.5)
d.folyam(s, lep[4:], y=3.55, h_fej=0.62, h_test=1.25, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Előbb a „mit és miért” – írásban, azonosítóval, jóváhagyva; utána a kód, új munkamenetben.", y=5.75)

# 36 -----------------------------------------------------------------------
s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások:
1. Spec-first: a feladat előtt irányít, utána elavulhat. Spec-anchored: megmarad, együtt változik a funkcióval, tesztek kötik a kódhoz. Hosszú életű rendszernél csak ez őrzi meg, miért olyan a kód.
2. Két követelmény, számszerűen: NFR-01 (betöltési idő percentilisben, adott terhelésnél) és egy eseményvezérelt értesítési követelmény megnevezett eseménnyel, címzettel és határidővel. A számokról a termékgazda dönt.
3. Az ágensek kiterjesztik a hatókört; a kimondott nem-cél ezt megakadályozza, és az átnézés mércéje.
4. A hibakereső bíráló mindig talál valamit; minden stílusmegjegyzés elfogadása fölöslegesen bonyolít.
5. Az alapelvek közé (vagy röviden a CLAUDE.md-be): minden funkcióra érvényes; a SPEC.md egy funkcióról szól.""")
d.oldalkartya(s, "Gondold végig", [
    "Mi a különbség a spec-first és a spec-anchored munkamód között, és miért az utóbbit ajánljuk?",
    "Alakítsd EARS-mintás követelménnyé: „A rendszer legyen gyors, és értesítse az érintetteket, ha valami változik.”",
    "Miért lényeges a nem-célok kimondása ágenses fejlesztésben?",
    "Mi a szerepe a „stílust hagyd ki” kitételnek az átnézésben?",
    "Hova kerül: „minden új végponthoz integrációs teszt tartozik” – SPEC.md, CLAUDE.md vagy alapelvek?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt (12 sorsolt kérdés): {WEB}/oktatas/tesztek/06.html", y=5.8)

# 37 -----------------------------------------------------------------------
s = d.tartalom("Zárás", "A 6. gyakorlat: a rendezvénynaptár specifikációja", f"""Gyakorlat: {WEB}/gyakorlat/laborok/06-specifikacio.html
0 Előkészítés: tároló m06-start, plugin telepítése. 1 Bemelegítés a követelményműhellyel (szándékosan hibás részlet javítása). 2 Interjú: /fejlesztoi-keszlet:spec-interview. 3 Csiszolás: EARS, GWT, NFR, nem-cél, forrás nélküli szabályok. 4 Átnézés: /fejlesztoi-keszlet:spec-review. 5 Jóváhagyás, pull request, összevetés az m06-kesz címkével. 6 (haladó) Jegyből kritériumok egy R1-es funkcióhoz.
Követelményműhely: {WEB}/gyakorlat/alkalmazasok/kovetelmenymuhely.html""",
               lead="Hat lépés a kiinduló tárolótól a jóváhagyott SPEC.md-ig.")
d.kep(s, str(KEP / "labor06-folyamat.png"), y=1.95, h=2.35)
d.kartyak(s, [("Eszközök", ["VS Code + Claude Code-bővítmény vagy terminál; fejlesztői készlet plugin; követelményműhely a böngészőben."]),
              ("Leadandó", ["Jóváhagyott specs/001-rendezvenyek/SPEC.md pull requestben; átnézési döntések táblázata."]),
              ("Időigény", ["Bemelegítés + interjú kb. 2 óra; csiszolás és átnézés további 1–2 óra."])], y=4.45, h=1.7, meret=12.5, cimmeret=14)

# 38 -----------------------------------------------------------------------
s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében, DOI-kkal és webcímekkel.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, [
    "Anthropic (2026): Best practices for Claude Code. code.claude.com/docs/en/best-practices",
    "Böckeler, B. (2025): Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl. martinfowler.com, okt. 15.",
    "Thoughtworks (2025): Technology Radar – Spec-driven development (Assess), nov.",
    "GitHub (2026): Spec Kit – Agentic SDD command overview.",
    "Mavin, A. és mtsai (2009): Easy Approach to Requirements Syntax (EARS). IEEE RE’09, 317–322. doi:10.1109/RE.2009.9",
    "ISO/IEC/IEEE 29148:2018 – Requirements engineering.",
    "Pohl, K., Rupp, C. (2015): Requirements Engineering Fundamentals. 2. kiad. Rocky Nook.",
    "Cohn, M. (2004): User Stories Applied. Addison-Wesley. · Wake, B. (2003): INVEST in Good Stories.",
    "North, D. (2006): Introducing BDD. · Adzic, G. (2011): Specification by Example. Manning.",
    "Zadenoori, M. A. és mtsai (2025): LLMs for Requirements Engineering: A Systematic Literature Review. arXiv:2509.11446",
    "Cheng, H. és mtsai (2024): Generative AI for Requirements Engineering: A SLR. arXiv:2409.06741",
    "Krishna, M. és mtsai (2024): Using LLMs in Software Requirements Specifications. RE@Next! 2024, arXiv:2404.17842",
    "Karpathy, A. (2025): „vibe coding” bejegyzés, X, febr. 2."], meret=12, ter=3)

d.ment(KI / "06-specifikacio.pptx")
print("kész:", KI / "06-specifikacio.pptx", len(d.prs.slides), "dia")
