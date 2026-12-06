#!/usr/bin/env python3
"""A 17. modul diasora: Ágensmunka csapatban – több ágens, munkafolyamatok, terjesztés.
Szerkezet: címdia → nyitó eset → napirend → egységenként céldia + tartalom + ellenőrző dia
+ „Most gyakorolj” → módszer → ismétlés → összegző feladat → források."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LABOR = f"{WEB}/gyakorlat/laborok/17-halado.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 17. modul")


def napirend(egysegek, eredmenyek):
    s = d.tartalom("Napirend", "Hat egység: olvasd, ellenőrizd, gyakorold",
                   "Mutasd meg a menetet: minden egység egy tanulási eredmény, egy rövid magyarázat, egy ellenőrző kérdés és egy gyakorlati feladat. Kérdezd meg, ki használt már a 4. gyakorlaton túl alágenst, ágenscsapatot vagy ütemezett feladatot – a válaszok alapján döntsd el, melyik egységen lehet gyorsabban átmenni.")
    for i, (a, b) in enumerate(egysegek):
        y = 1.45 + i * 0.74
        d.doboz(s, 0.87, y, 6.37, 0.58, SZURKE)
        t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.oldalkartya(s, "A végére képes leszel…", eredmenyek, x=7.8, y=1.5, w=4.6, h=4.6, meret=13.5)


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
    d.kulcs(s, f"Gyakorlati útmutató, 17. gyakorlat, {n}. feladat", y=4.75)


# 1 – címdia
d.cimdia("Ágensmunka csapatban",
         "Több ágens, munkafolyamatok, terjesztés – 17. modul\nA vibe codingtól az ágensalapú szoftverfejlesztésig\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/17-halado.html\nGyakorlat: {LABOR}\nKiindulás és mintamegoldás: rendezvenynaptar, m17-start → m17-kesz. Előfeltétel a 4. fejezet és gyakorlat munkarendje (CLAUDE.md, első skill, alágens, egyszerű hook). A Claude Code-funkciók a hivatalos dokumentáció 2026. decemberi állapota szerint; több közülük kísérleti, óra előtt érdemes a változásokat átfutni.")

# 2 – nyitó eset
s = d.tartalom("Nyitó eset", "Öt fejlesztő, öt házirend", """Mondd el a történetet a dia szövege nélkül: öt fejlesztő, mindegyik a maga ágensrendjével; egy kiváló, de csak egy gépen élő ellenőrző utasítás; egy kétszázfájlos átalakítás, amelybe egy munkamenet belezavarodik; egy éjszakai időzített feladat, amely egy szabadságon lévő kolléga nevében küld be módosítást. Kérdezd meg: kinél fordult már elő, hogy ugyanaz az ágens két gépen mást csinált? Vezesd át: a kérdés az, hogyan lesz az egyéni rutinból közös, ellenőrizhető gyakorlat.""",
               lead="Ki mit módosíthat, hogyan jut el mindenkihez ugyanaz, és hogyan osztható szét egy munka több ágens között?")
d.nagyszamok(s, [("5", "fejlesztő, öt saját beállítás", "ugyanattól az ágenstől más eredmény"), ("200", "fájl egy átalakításban", "egy munkamenetnek túl sok"), ("1", "ember fiókjához kötött éjszakai feladat", "a nevében, felügyelet nélkül")], y=2.3, h=2.7)
d.kulcs(s, "Csapatban az ágenskonfiguráció közös infrastruktúra.", y=5.3)

# 3 – napirend
napirend([("01", "Amikor az egyéni munkarend kevés"), ("02", "Haladó skillek és mérésük"), ("03", "Több ágens és az advisor"), ("04", "Összetett, tesztelt hookok"), ("05", "Plugin, marketplace, irányítás"), ("06", "Ágens ember nélkül, ütemezve")],
         ["hatókört és gazdát választ", "skillt mér és hangol", "munkát oszt szét ágensek között", "hookot tesztel, hibára készül", "plugint terjeszt, verzióz", "felügyelet nélkül, korlátok közt futtat"])

# ---- 1. egység
d.szakasz("01", "Amikor az egyéni munkarend kevés", "Kire vonatkozzon, ki módosíthatja, hogyan jut el mindenkihez?",
          ["Hatókört választ: személyes, projekt, plugin, központi", "Ismeri az elsőbbséget és a listák összefésülését", "Gazdát rendel a közös elemekhez"],
          "Célmondat: e szakasz után a résztvevő eldönti, mikor és hogyan válik az egyéni munkarend csapatszintűvé. Előbb kérdezd: mi van a ti ~/.claude mappátokban, amire a csapat is támaszkodik?")

s = d.tartalom("01 · Hatókörök", "Négy hatókör, egy elsőbbségi sor", """Mutasd a négy hatókört: személyes (~/.claude, helyi beállítás), projekt (verziókezelt .claude és CLAUDE.md), plugin (több tároló), központi (szervezet). Elsőbbség: központi > parancssor > helyi > projekt > felhasználói; a listák viszont összeadódnak. A projekt tiltó szabályai azonnal, az engedélyei és hookjai csak a mappa megbízhatónak jelölése után érvényesek. Az ágenskonfiguráció kód: pull request, átnézés, CODEOWNERS-gazda; a kikényszerített szabályok száma maradjon kicsi. Tipikus tévképzet: „ami nálam működik, az a csapatnál is” – a próba egy friss munkapéldány.""")
d.tablazat(s, ["Hatókör", "Hol él?", "Kire hat?"], [["személyes", "~/.claude/, settings.local.json", "csak ránk"], ["projekt", ".claude/, CLAUDE.md (verziókezelt)", "a tárolóban dolgozókra"], ["plugin", "marketplace-ből telepítve", "több tárolón át"], ["központi", "managed beállítás", "a szervezet minden gépére"]], y=1.6, oszlop=[2.6, 5.0, 3.85], meret=13, sormag=0.55)
d.kulcs(s, "Amire a csapat támaszkodik, az nem élhet egy ember gépén.", y=4.7)

ellenorzo("01 · Ellenőrzés", "Ugyanaz a kulcs a közös projektbeállításban és a helyi beállításban is szerepel. Melyik érvényes?",
          ["a helyi, mert magasabb szinten áll", "a projektbeállítás, mert verziókezelt", "mindig a felhasználói beállítás", "egyik sem, a Claude Code hibát jelez"], 0,
          "Az elsőbbség: központi, parancssori, helyi, közös projekt, felhasználói. A listák viszont összeadódnak.",
          "Ha sokan a B-t választják, kérdezd meg: akkor hogyan próbálhatna ki valaki egy beállítást a saját gépén anélkül, hogy a közöset módosítaná?")

gyakorolj(1, "A csapat ágenskonfigurációjának leltára",
          [("Leltár", "elemek hatókör szerint"), ("Forrás", "/hooks, /status"), ("Friss példány", "git worktree, új munkamenet"), ("Gazda", "docs + CODEOWNERS-tervezet")],
          "A hallgatók az m17-start címkéről indulnak. Mire figyelj: sokan nem tudják, mi van a saját ~/.claude mappájukban – a leltár prompt ezt is felderíti. A végén a munkapéldányt töröljék (git worktree remove).")

# ---- 2. egység
d.szakasz("02", "Haladó skillek és mérésük", "Mitől lesz egy skill a csapat megbízható eszköze?",
          ["Argumentumot, dinamikus kontextust, segédszkriptet használ", "A skillel és nélküle mér, több futással", "A leírást mérés alapján hangolja"],
          "Célmondat: e szakasz után a résztvevő haladó skillt ír, és a hatását méri. Az első skillt a 4. fejezetből ismerik; itt a mérésen van a hangsúly.")

s = d.tartalom("02 · Eszközök és mérés", "Valódi adat be, mért eredmény ki", """Argumentumok: $ARGUMENTS, $0…, névvel az arguments mezőből; a hiányzó névvel ellátott argumentum üres. Dinamikus kontextus: !`parancs` a betöltés előtt fut; ha nem nulla kóddal lép ki, az egész meghívás elmarad (|| true). Segédszkript: ${CLAUDE_SKILL_DIR}, ugyanaz az útvonal az allowed-tools-ban. Mérés: viszonyítási futás skill nélkül (skillOverrides: off), friss munkamenet, több futás; a betöltődés és az eredmény két külön kérdés. Eszközök: skill-creator (evals.json, vak összevetés, leíráshangolás), pluginnál claude plugin eval. Futó eset: a spec-ellenorzes skill nélkül az ágens kihagyta a migrációt és a nyitott kérdéseket.""",
               lead="A betöltődés csak annyit mond, hogy a modell megtalálta a skillt.")
d.folyam(s, [("1 Kérések", "5 odaillő, 3 nem"), ("2 Skillel", "friss munkamenetek"), ("3 Nélküle", "skillOverrides: off"), ("4 Több futás", "nem determinisztikus"), ("5 Hangolás", "leírás, újramérés")], y=2.6, h_fej=0.62, h_test=1.2, meret=12.5)
d.kulcs(s, "Ha egy eset skill nélkül is hibátlan, nem a skill tette sikeressé.", y=4.9)

ellenorzo("02 · Ellenőrzés", "Mi a viszonyítási futás szerepe egy skill mérésénél?",
          ["megmutatja, hogy a javulást valóban a skill hozta-e", "felgyorsítja a skill betöltését", "a skill első futását menti el mintaként", "a skill engedélyeit ellenőrzi"], 0,
          "Ugyanazok a kérések skill nélkül is lefutnak; a különbség a skill hozzájárulása.",
          "Kérdezd meg: hány futás kell ahhoz, hogy higgyünk az eredménynek? Vezesd rá őket, hogy az ágens nem determinisztikus.")

gyakorolj(2, "A spec-ellenorzes skill mérése és leíráshangolása",
          [("Olvasás", "argumentum, !`git diff`, allowed-tools"), ("Kérések", "öt odaillő, három nem"), ("Mérés", "skillel és nélküle, kétszer"), ("Hangolás", "leírás, újramérés")],
          "Mire figyelj: mindegyik kéréshez friss munkamenet kell. Ha a skill hiányzik, vegyék át: git checkout m17-kesz -- .claude/skills/spec-ellenorzes. Bővítő: skill-creator plugin.")

# ---- 3. egység
d.szakasz("03", "Több ágens és az advisor", "Ki tartja a kezében a tervet?",
          ["Szervezőként párhuzamos alágenseket indít", "Ágenscsapatot és dynamic workflow-t futtat", "Advisort állít be, és tudja, mikor éri meg"],
          "Célmondat: e szakasz után a résztvevő egy munkát több ágens között összehangol, és kiválasztja a legegyszerűbb elegendő formát. Nyitó kérdés: mi drágább, egy erős modell végig, vagy egy olcsó és egy erős tanácsadó?")

s = d.tartalom("03 · Három forma", "Szervező, csapat, szkript", """Az ábra a három összehangolási formát mutatja. Szervező: a fő munkamenet párhuzamos alágenseket indít, csak az összefoglalók jönnek vissza; az ár token, és nem okosabb, csak párhuzamos vagy friss szemű. Agent team: vezető, közös feladatlista, a társak egymásnak is üzennek; kísérleti, CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1, csak interaktív munkamenetben, 3–5 társ, külön fájlok. Dynamic workflow: a Claude írta szkript tartja a tervet; use a workflow vagy ultracode; /workflows: p, x, s; 16 párhuzamos ágens, futásonként legfeljebb 1000; előbb kis szeleten. A szabály: a legegyszerűbb elegendővel kezdj. Futó eset: a rendezvénynaptár szervezője Explore alágensekkel és a biztonsagi-atnezo átnézővel dolgozik.""")
d.kep(s, str(KEP / "osszehangolas.png"), y=1.45, h=4.2)
d.kulcs(s, "Két ágens ugyanabban a fájlban: az egyik felülírja a másikat.", y=5.8)

s = d.tartalom("03 · Kidolgozott példák", "Ágenscsapat, munkafolyamat, advisor", """Vezesd végig a három beállítást. Ágenscsapat: env blokk a beállításban, majd egy szerepenként tagolt indító kérés; kezelés nyilakkal, Enterrel, Ctrl+T a feladatlista. Dynamic workflow: a kérés megnevezi az elemeket, a vizsgálatot és a cáfolatot; jóváhagyás előtt Ctrl+G a szkript; mentés s-sel a .claude/workflows/ mappába, onnan /név paranccsal fut. Advisor: /advisor opus (mentődik), advisorModel a beállításban, vagy --advisor egy munkamenetre; legalább olyan erős, mint a fő modell – a mai dokumentáció szerint a Haiku 5.5 is lehet tanácsadó bizonyos fő modellek mellett, a Haiku 4.5 nem. Az átiratban Advising sor, Ctrl+O a tanács; kikapcsolás: /advisor off. Mindhárom után /usage: mennyibe került?""")
d.kod(s, "Beállítás és indítás", ["// settings.json – ágenscsapat", '{ "env": { "CLAUDE_CODE_EXPERIMENTAL_', '           AGENT_TEAMS": "1" } }', "", "use a workflow: az igenyek modul minden", "  fájljában bejelentkezés-ellenőrzés;", "  minden találatot cáfoljon egy 2. ágens", "/workflows   # p szünet · x leállít · s ment", "", "/advisor opus   # vagy: claude --advisor opus", "/advisor off"], h=3.9, meret=11.5)
d.oldalkartya(s, "Várt eredmény", ["csapat: 3 feladat, 1 rangsorolt összefoglaló", "workflow: szakaszok jóváhagyás előtt, 1 táblázat", "advisor: Advising sor a döntés előtt", "mindhárom: git status tiszta"], h=3.9, meret=12.5)

ellenorzo("03 · Ellenőrzés", "Miben különbözik a dynamic workflow az alágensektől?",
          ["a tervet egy szkript tartja, és akár több száz alágenst futtat", "egyetlen alágenst futtat, de hosszabb ideig", "a felhasználó gépén kívül, ütemezetten fut", "csak a Plan alágenst használhatja"], 0,
          "Alágensnél és agent teamnél egy ágens dönt lépésenként, a dynamic workflow-ban a szkript; a Claude kontextusába csak a végeredmény kerül.",
          "Tévképzet: „több ágens = jobb eredmény”. Kérdezd meg: melyik formánál tudod megismételni magát az összehangolást?")

gyakorolj(3, "Több ágens és az advisor",
          [("a) Szervező", "3 Explore + átnéző, /context"), ("b) Csapat", "env, 3 társ, Ctrl+T"), ("c) Workflow", "kis szelet, Ctrl+G, s"), ("d) Advisor", "/advisor opus, Ctrl+O")],
          "Az a) rész kötelező, a többiből legalább kettő. Mire figyelj: az ágenscsapat csak interaktív munkamenetben indul; a workflow-t kis mappán futtassák. Minden rész után /usage. Ha nincs elég keret, a b) és c) részt az oktató mutassa be élőben.")

# ---- 4. egység
d.szakasz("04", "Összetett, tesztelt hookok", "Mi véd, ha maga a hook hibázik?",
          ["JSON-döntéssel kikényszerít: deny, ask, allow", "A hook hibájára onFailure-rel készül", "A hookot tesztekkel és /hooks-szal ellenőrzi"],
          "Célmondat: e szakasz után a résztvevő összetett szabályt hookkal kikényszerít, és a hookot teszteli. Az eseményeket és a kilépési kódokat a 4. fejezetből ismerik.")

s = d.tartalom("04 · Döntés és hibatűrés", "Ami csendben mindent átenged", """Több hook döntése közül a deny nyer, aztán az ask, aztán az allow; a hook deny-ja az ellenőrzés nélküli módban is tart. Az if mező egy engedélyezési szabállyal szűr. A hook hibája alapból nem blokkol: elírt útvonal, összeomló szkript – a művelet lefut. Az onFailure: block megfordítja. Kezelőtípusok: command, http, mcp_tool, prompt, agent; a modellel döntő hook ítélet, nem szabály. Tesztelés: minta-JSON, alfolyamatos automatikus teszt minden ágra, /hooks, Ctrl+O, --debug-file. Futó eset: a jovahagyas.py ask döntést ad, ha a SPEC jóváhagyottra változna; saját tesztje a CI-ben fut.""")
d.kep(s, str(KEP / "hook-eletciklus.png"), y=1.45, h=4.2)
d.kulcs(s, "A szabályhook kapjon onFailure: block beállítást és automatikus tesztet.", y=5.8)

ellenorzo("04 · Ellenőrzés", "Egy szabályhook szkriptje hiányzik, onFailure nincs beállítva. Mi történik egy illeszkedő szerkesztésnél?",
          ["a hook hibája nem blokkol, a szerkesztés lefut", "a szerkesztés elmarad", "a Claude Code rákérdez", "a munkamenet leáll"], 0,
          "A legtöbb eseménynél a hook hibája nem blokkoló; az onFailure: block mellett úgy hat, mint a 2-es kód.",
          "Mutasd meg élőben: elírt útvonallal a szerkesztés lefut, onFailure: block mellett elmarad. Ez győzi meg a csoportot.")

gyakorolj(4, "A jóváhagyás hookja tesztekkel",
          [("Hook", "jovahagyas.py, ask"), ("Teszt", "alfolyamat, három eset"), ("Bekötés", "settings.json, /hooks"), ("Hibatűrés", "elírt útvonal, onFailure")],
          "Mire figyelj: PowerShellben a kilépési kód a $LASTEXITCODE. Ha a rákérdezés nem jelenik meg, nézzék meg, nem héjparanccsal írta-e át az ágens a fájlt. A hibatűrés próbáját próbaágon végezzék, és állítsák vissza.")

# ---- 5. egység
d.szakasz("05", "Plugin, marketplace, irányítás", "Hogyan kapja meg minden tároló ugyanazt – ellenőrizve?",
          ["Plugint telepít és telepítés előtt átnéz", "Saját plugint és marketplace-t készít, verzióz", "Ismeri a központi korlátozásokat"],
          "Célmondat: e szakasz után a résztvevő plugint telepít, sajátot készít és terjeszt, és megnevezi a központi irányítás eszközeit.")

s = d.tartalom("05 · Plugin", "Telepítés, csomagolás, verzió", """Telepítés: /plugin Discover, a Will install lista átnézése, /plugin install commit-commands@claude-plugins-official; a névteres parancs megjelenése az ellenőrzés; leállítás Disable-lel. Saját plugin: .claude-plugin/plugin.json (csak a name kötelező), skills/, agents/, hooks/hooks.json, .mcp.json, workflows/; próba telepítés nélkül --plugin-dir, /reload-plugins; claude plugin validate --strict. Verzió: a kitöltött version rögzít, elhagyva a commit a változat; a helyi mappából felvett marketplace mindig az aktuális fájlokat tölti. Terjesztés: extraKnownMarketplaces és enabledPlugins a projektbeállításban, de mindenki telepít. Irányítás: CODEOWNERS a plugin tárolóján; központilag strictKnownMarketplaces, strictPluginOnlyCustomization, allowManagedHooksOnly – a részletek a 18. fejezetben.""")
d.kod(s, "Telepítés és saját plugin", ["/plugin install commit-commands@claude-plugins-official", "/commit-commands:commit     # megjelent?", "", "csapat-review/", "├── .claude-plugin/plugin.json  # name, version", "├── skills/spec-ellenorzes/SKILL.md", "└── agents/biztonsagi-atnezo.md", "", "claude plugin validate --strict ./csapat-review", "claude --plugin-dir ./csapat-review"], h=3.9, meret=11.5)
d.oldalkartya(s, "Mielőtt telepítesz", ["Will install: mit ad hozzá?", "ki a szerző?", "mit futtatnak a hookok?", "mit enged az allowed-tools?"], h=3.9, meret=13)

ellenorzo("05 · Ellenőrzés", "Mit jelent, ha egy plugin jegyzékében ki van töltve a version mező?",
          ["a felhasználók ezen a változaton maradnak, amíg a szerző át nem írja", "a plugin minden commitnál frissül", "nélküle a plugin nem telepíthető", "a Claude Code legkisebb támogatott változata"], 0,
          "Ha elhagyjuk, git-alapú forrásnál a commit azonosítója a változat; a helyi mappából felvett marketplace pluginja mindig az aktuális fájlokból töltődik.",
          "Kérdezd meg: a csapatnak melyik a jobb, a rögzített változat vagy a commitok követése? Vezesd rá: a kiadás tudatos lépés legyen.")

gyakorolj(5, "Plugin telepítése és a csapat marketplace-e",
          [("Telepítés", "Will install, névtér, Disable"), ("Átnézés", "a könyv pluginjának jogai"), ("Csomagolás", "verzió, CHANGELOG, validate"), ("Próba", "--plugin-dir, helyi hatókör")],
          "Mire figyelj: a marketplace.json bejegyzésének neve egyezzen a plugin.json nevével, a forrás relatív útvonal legyen. PowerShellben a ~ helyett $HOME kell. Bővítő: claude plugin eval költségkorláttal.")

# ---- 6. egység
d.szakasz("06", "Ágens ember nélkül, ütemezve", "Mi védi a munkát, ha senki sem figyel?",
          ["Felügyelet nélkül, szűk jogokkal és korláttal futtat", "A feladathoz illő ütemezési módot választ", "Tudja, kinek a nevében fut az ütemezett feladat"],
          "Célmondat: e szakasz után a résztvevő felügyelet nélkül, nem interaktívan vagy ütemezve biztonságosan futtatja az ágenst. A claude -p alapjait a 15. fejezetből ismerik.")

s = d.tartalom("06 · Felügyelet nélkül", "Öt kérdés és három ütemező", """Öt kérdés a futás előtt: mi a kész állapot, ellenőrzi-e magát, mihez nyúlhat, mi állítja meg, hová kerül az eredmény és ki hagyja jóvá. Kapcsolók: --permission-mode dontAsk, --allowedTools, --max-turns, --max-budget-usd, --output-format json; a --bare kihagyja a hookokat és skilleket. Ütemezés: /loop a munkamenetben (1 perc, 30 nap után lejár; a rögzített időközűt kérésre kell törölni); asztali feladat a saját gépen (Code → Scheduled → New task); felhős feladat /schedule-lel (1 óra, friss klón, claude/ ág, automatikus mód; list, update, run). A felhős feladat a létrehozó fiókjáé, az ő nevében dolgozik – a csapat feladata a közös CI-ben fusson. Futó eset: a claude-atnezes.yml tizenkét lépés, csak olvasó eszközök, egy megjegyzés.""")
d.tablazat(s, ["Kérdés", "Felhő (/schedule)", "Asztali", "/loop"], [["gép bekapcsolva?", "nem", "igen", "igen, nyitott munkamenet"], ["helyi fájlok?", "nem, friss klón", "igen", "igen"], ["engedélyezés", "automatikus mód", "feladatonként", "a munkamenettől"], ["legkisebb köz", "1 óra", "1 perc (űrlapon 1 óra)", "1 perc"]], y=1.6, oszlop=[2.7, 2.9, 2.9, 2.95], meret=12.5, sormag=0.52)
d.kulcs(s, "Az első futásokat ember nézi át, és a feladatnak legyen gazdája.", y=4.6)

ellenorzo("06 · Ellenőrzés", "Egy szkriptből indított futás a --bare kapcsolót kapja. Mi a kockázat?",
          ["kihagyja a projekt hookjait, skilljeit és a CLAUDE.md-t", "nem ad kimenetet", "automatikusan a fő ágra tölt fel", "interaktív lesz"], 0,
          "A --bare a gyorsabb indulásért kihagyja az automatikusan felderített elemeket; olyan futáshoz, amelynek hookok kellenek, nem való.",
          "Kösd össze a Találd meg a hibát feladattal: ott a --bare mellett még bypassPermissions és közvetlen feltöltés is szerepel.")

gyakorolj(6, "Felügyelet nélküli és ütemezett futás",
          [("claude -p", "dontAsk, --max-turns, JSON"), ("--bare", "mi tűnt el?"), ("/loop", "CI figyelése, törlés"), ("Terv", "hol fusson, ki a gazda")],
          "Mire figyelj: PowerShellben a sortörés jele a backtick, a JSON-t ConvertFrom-Json olvassa. A /schedule próbát csak saját próbatárolón végezzék, ne a közösön.")

# ---- zárás
s = d.tartalom("Összefoglalás", "A módszer nyolc lépésben", "Kérd meg a csoportot, hogy mindenki válasszon egy lépést, amelyet a saját csapatában elsőként vezetne be, és indokolja egy mondatban.")
lep = [("1 Hatókör", "minden elemnek"), ("2 Konfiguráció = kód", "átnézés, gazda"), ("3 Mérd a skillt", "skillel és nélküle"), ("4 Legegyszerűbb", "összehangolás"),
       ("5 Hook", "teszttel, hibatűréssel"), ("6 Plugin", "verzióval, átnézve"), ("7 Szervezet", "központi keretek"), ("8 Ember nélkül", "csak korlátok közt")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, NARANCS, ZOLD, KEK])
d.kulcs(s, "Az egyéni rutinból akkor lesz csapatgyakorlat, ha közös, mért és ellenőrzött.", y=5.5)

s = d.tartalom("Ismétlés", "Korábbi fejezetekből", """Kevert ismétlés: mindegyik kérdés egy korábbi fejezet szakaszára épül. Válaszok: 1. A térkép két kérdése: ki dönt (kérés vagy kikényszerítés), és hol dolgozik az elem. 2. A skillből a munkamenet elején csak a neve és a leírása töltődik be, a teljes szöveg meghíváskor; friss munkamenetben teszteljük, mert a felgyűlt kontextus elfedi a hiányokat. 3. A hook 2-es kódja blokkol (a PreToolUse-nál megakadályozza a hívást, a Stopnál folytatásra kényszerít), az 1-es nem blokkoló hiba. 4. A CI-ben az ágens tanácsadó: megjegyzést ír, nem hagy jóvá és nem fésül össze.""")
d.oldalkartya(s, "Emlékszel még?", ["4. fejezet: milyen két kérdés rendezi az építőelemek térképét?", "4. fejezet: mikor töltődik be egy skill, és miért friss munkamenetben mérjük?", "4. fejezet: mit jelent egy hook 2-es és 1-es kilépési kódja?", "15. fejezet: mit szabad és mit nem az ágensnek a CI-ben?"], x=0.95, y=1.45, w=11.45, h=3.9, meret=14.5)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/17.html", y=5.6)

s = d.tartalom("Összegző feladat", "Egy elem a saját munkarendből csapatszintre", f"Az összegző feladat a teljes fejezetet átfogja: a hallgató a 4. gyakorlat munkarendjéből választ egy elemet, eldönti a hatókörét, méri vagy teszteli, gazdát nevez meg, és leírja az árát. Gyakorlat: {LABOR}#sec-labor-17-osszegzo",
               lead="Skill, alágens vagy hook, amelyet a csapatnak is érdemes használnia.")
d.folyam(s, [("Elem", "a saját munkarendből"), ("Hatókör", "projekt vagy plugin"), ("Ellenőrzés", "mérés, teszt, validálás"), ("Gazda", "CODEOWNERS"), ("Leírás", "docs: jel, ár")], y=2.3, h_fej=0.62, h_test=1.3, meret=12.5)
d.kulcs(s, "Találd meg a hibát: egy --bare, bypassPermissions és fő ágra feltöltő éjszakai szkript.", y=4.75)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Anthropic: Claude Code-dokumentáció (2026. december) – Settings files and precedence; Best practices", "Skills; Test plugins with evals; Create custom subagents; Agent teams; Dynamic workflows; Advisor tool",
     "Hooks reference; Automate actions with hooks; Run Claude Code programmatically", "Run prompts on a schedule; Automate work with scheduled tasks; Desktop scheduled tasks",
     "Plugins; Create a marketplace; Install plugins; Plugin loading; Managed settings · GitHub: About code owners",
     "Mintaprojekt: .claude/ és .github/workflows/claude-atnezes.yml (m17-kesz); könyv: eszkoztar/fejlesztoi-keszlet"], meret=13, ter=5)

d.ment(KI / "17-halado.pptx")
print("kész:", len(d.prs.slides), "dia")
