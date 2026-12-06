#!/usr/bin/env python3
"""A 16. modul diasora: Haladó Claude Code – skillek, alágensek, hookok, pluginok.
Szerkezet: címdia → nyitó eset → napirend → egységenként céldia + tartalom + ellenőrző dia
+ „Most gyakorolj” → módszer → ismétlés → összegző feladat → források."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LABOR = f"{WEB}/gyakorlat/laborok/16-halado.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 16")


def napirend(egysegek, eredmenyek):
    s = d.tartalom("Napirend", "Öt egység: olvasd, ellenőrizd, gyakorold",
                   "Mutasd meg a menetet: minden egység egy tanulási eredmény, egy rövid magyarázat, egy ellenőrző kérdés és egy gyakorlati feladat. Kérdezd meg, ki használt már skillt vagy hookot – a válaszok alapján döntsd el, melyik egységen lehet gyorsabban átmenni.")
    for i, (a, b) in enumerate(egysegek):
        y = 1.5 + i * 0.78
        d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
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
    d.kulcs(s, f"{LABOR}#sec-labor-16-{n}", y=4.75)


# 1 – címdia
d.cimdia("Haladó Claude Code: skillek, alágensek, hookok, pluginok",
         "A vibe codingtól az ágensalapú szoftverfejlesztésig – 16. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/16-halado.html\nGyakorlat: {LABOR}\nKiindulás és mintamegoldás: rendezvenynaptar, m16-start → m16-kesz. A Claude Code-funkciók a hivatalos dokumentáció 2026. decemberi állapota szerint; óra előtt érdemes a változásokat átfutni.")

# 2 – nyitó eset
s = d.tartalom("Nyitó eset", "A házirend, amely túl hosszúra nőtt", """Mondd el a történetet a dia szövege nélkül: egy csapat fél év alatt 81 sorosra hizlalta az ágens utasításfájlját; ugyanazt a kérést hetente újragépelik; a legfontosabb szabályt semmi sem kényszeríti ki. Kérdezd meg: kinek van hasonló „házirendje” a munkahelyén, és mennyit olvasnak el belőle? Vezesd át: a kérdés nem az, mit írjunk még bele, hanem hogy melyik tudás hová való.""",
               lead="Mi legyen mindig szem előtt, mi csak szükség esetén – és mit kell a rendszernek kikényszerítenie?")
d.nagyszamok(s, [("81", "sor az utasításfájlban, tizenkét témában", "minden munkamenetben végigolvasva"), ("hetente", "ugyanaz a begépelt kérés", "mindenki kicsit más szavakkal"), ("0", "kikényszerítés a jóváhagyásra", "csak egy kérő mondat")], y=2.3, h=2.7)
d.kulcs(s, "Az utasításfájlban leírt tiltás kérés, nem garancia.", y=5.3)

# 3 – napirend
napirend([("01", "Az építőelemek térképe"), ("02", "Skillek"), ("03", "Alágensek és a munka összehangolása"), ("04", "Hookok és ütemezés"), ("05", "Pluginok és marketplace")],
         ["a jel alapján építőelemet választ", "skillt ír és tesztel", "alágenst definiál, munkát szervez", "hookkal kikényszerít, ütemez", "plugint és marketplace-t készít"])

# ---- 1. egység
d.szakasz("01", "Az építőelemek térképe", "Mikor melyik építőelem?",
          ["Megkülönbözteti a kérést és a kikényszerítést", "Ismeri az építőelemek kontextusköltségét", "A jel alapján választ"],
          "Célmondat: e szakasz után a résztvevő megkülönbözteti a Claude Code építőelemeit, és a jelek alapján dönt. Kérdezd meg előbb: mi a különbség aközött, amit a modell olvas, és amit a Claude Code hajt végre?")

s = d.tartalom("01 · Térkép", "Mindig jelen, igény szerint, eseményre", """Idézd fel a 3. fejezet áttekintését (az ágens építőelemei), majd magyarázd el a két tengelyt: (1) kérés vagy kikényszerítés – a CLAUDE.md, a szabály és a skill kérés, a hook és a tiltó szabály kikényszerítés; (2) mikor kerül a modell elé: mindig (CLAUDE.md, paths nélküli szabály), igény szerint (skill, alágens, MCP), soha (hook, ütemezett feladat – ezeket a Claude Code futtatja). A kontextusköltség: a CLAUDE.md minden kérésben ott van, a skillből csak a leírás, a hook semmit sem foglal. Tipikus tévképzet: „ha elég nagy betűvel írom, betartja” – nem, ami kivétel nélküli, az hook.""")
d.kep(s, str(KEP / "epitoelemek.png"), y=1.45, h=4.2)
d.kulcs(s, "Ami alól nincs kivétel, az hookba vagy tiltó szabályba kerül.", y=5.8)

s = d.tartalom("01 · Jelek", "Jel alapján bővíts", """A táblázat a dokumentáció jeleit foglalja össze. Kérdezd meg a csoporttól, melyik jelet tapasztalták már. Mutasd meg a futó esetet: a rendezvénynaptár Mobil szakasza csak három mappában számít, ezért útvonalhoz kötött szabályba költözik (.claude/rules/mobil.md); az ára, hogy máshol nem töltődik be. Az utasításfájl soraira a próba: ha törölném, hibázna-e az ágens?""")
d.tablazat(s, ["Ha ezt tapasztalod…", "Ezt vezesd be", "Példa"], [["ugyanaz a konvenciós hiba kétszer", "sor a CLAUDE.md-ben", "helyi időzóna"], ["szabály csak bizonyos fájloknál kell", "szabály paths mezővel", "mobilszabályok"], ["ugyanazt a promptot gépeled", "skill", "commitüzenet, interjú"], ["a mellékfeladat elárasztaná a beszélgetést", "alágens", "kódbejárás, átnézés"], ["mindig meg kell történnie", "hook", "tesztek a „kész” előtt"], ["egy második tárolónak is kell", "plugin", "a csapat készlete"]], y=1.6, oszlop=[4.4, 3.05, 4.0], meret=12.5, sormag=0.5)
d.kulcs(s, "Futó eset: a Mobil szakasz a három érintett mappához kötött szabályba költözik.", y=5.5)

ellenorzo("01 · Ellenőrzés", "Egy szabálynak kivétel nélkül teljesülnie kell, akármit dönt a modell. Melyik építőelem való rá?",
          ["hook vagy tiltó szabály a beállításokban", "egy nagybetűs sor a CLAUDE.md-ben", "egy skill, amely a szabályt leírja", "egy útvonalhoz kötött szabályfájl"], 0,
          "A CLAUDE.md, a szabályfájl és a skill a modell elé kerül, de a betartásuk a modell döntésén múlik; a hookot és a tiltó szabályt a Claude Code hajtja végre.",
          "Ha sokan a B-t választják, kérdezz vissza: mi történik, ha a modell egyszer mégsem tartja be? Ki veszi észre?")

gyakorolj(1, "Az utasításfájl átvilágítása és egy útvonalhoz kötött szabály",
          [("Átvilágítás", "minden sorhoz: marad, szabály, skill, hook, törölhető"), ("Kiszervezés", "Mobil → .claude/rules/mobil.md, paths"), ("Próba", "friss munkamenet: backend, majd PWA-fájl"), ("Ellenőrzés", "/memory: mikor töltődött be?")],
          "A hallgatók az m16-start címkéről indulnak. Mire figyelj: a paths mező mintái idézőjelben, YAML-listaként álljanak. Ha a szabály nem töltődik be, többnyire elgépelt minta vagy rossz mappa az ok. Bővítő feladat: hol sérülhetne a szabály a három mappán kívül?")

# ---- 2. egység
d.szakasz("02", "Skillek", "Hogyan lesz az ismétlődő promptból parancs?",
          ["Megírja a SKILL.md fejlécét és törzsét", "Argumentumot és dinamikus tartalmat használ", "Friss munkamenetben, a skillel és nélküle tesztel"],
          "Célmondat: e szakasz után a résztvevő skillt ír és tesztel; a skillt a 3. fejezet áttekintéséből már ismeri. Ökölszabály, amellyel nyithatsz: ha ugyanazt a promptot harmadszor gépeled be, abból skill legyen.")

s = d.tartalom("02 · Szerkezet", "SKILL.md: fejléc és utasítás", """A skill egy mappa SKILL.md fájllal; a helye dönti el, kinek érhető el (személyes, projekt, plugin névtérrel). A leírás alapján tölti be a modell, ezért az első mondat mondja meg, mit csinál, a második, mikor kell. A !`parancs` a betöltés előtt fut, a kimenete a szövegbe kerül – a modell a valódi adatot kapja. Az allowed-tools jogot ad: kérdés nélkül futó eszközök. Mellékhatásnál (kiadás, üzenetküldés) disable-model-invocation: true. Tipikus hiba: túl tág allowed-tools, például Bash.""")
d.kod(s, ".claude/skills/commit-uzenet/SKILL.md", ["---", "name: commit-uzenet", "description: Commitüzenetet ír az előkészített", "  változásokból a csapat formátumában.", "  Használd, ha commitüzenet kell.", "allowed-tools: Bash(git diff *)", "---", "## A változások", "!`git diff --staged`", "## Szabályok", "- típus(modul): leírás, max. 60 karakter"], h=3.9, meret=11.5)
d.oldalkartya(s, "Fő mezők", ["description – mikor kell", "argument-hint, arguments", "disable-model-invocation", "user-invocable", "allowed-tools – szűken", "context: fork, agent"], h=3.9, meret=13)

s = d.tartalom("02 · Tesztelés", "Betöltődik-e, és jól dolgozik-e?", """A betöltődés csak annyit mond, hogy a modell megtalálta a skillt. Két külön mérés kell: betöltődik-e a megfelelő kérésekre, és jó-e az eredmény – friss munkamenetben, a skillel és nélküle (skillOverrides: "off"). A skill-creator plugin ezt automatizálja. Ha a skill nem töltődik be, a leírásból hiányoznak a felhasználók szavai. Futó eset: a rendezvénynaptár spec-ellenorzes skillje egy ágat vet össze a specifikációval pull request előtt.""",
               lead="A skill írása közben felgyűlt kontextus elfedi az utasítások hiányait.")
d.folyam(s, [("1 Kérések", "5 betöltendő, 3 nem"), ("2 Friss munkamenet", "a skillel"), ("3 Kikapcsolva", "ugyanazok a kérések"), ("4 Összevetés", "betöltődés, eredmény"), ("5 Javítás", "leírás vagy szöveg")], y=2.6, h_fej=0.62, h_test=1.2, meret=12.5)
d.kulcs(s, "Idegen tároló skilljeinek allowed-tools mezőit futtatás előtt nézd át.", y=4.9)

ellenorzo("02 · Ellenőrzés", "Miért kell egy skillt friss munkamenetben tesztelni?",
          ["mert a skill írása közben felgyűlt kontextus elfedi az utasítások hiányait", "mert a skill csak új munkamenetben töltődik be", "mert a régi munkamenetben a skill mindig hibát ad", "mert a skill-creator csak friss munkamenetben fut"], 0,
          "A betöltődést és az eredményt külön, a skillel és nélküle összevetve kell mérni.",
          "Kérdezd meg, ki tesztelte már a promptját úgy, hogy egy kívülálló próbálta ki. Ugyanaz az elv: a szerző fejében lévő tudás nincs a szövegben.")

gyakorolj(2, "A spec-ellenorzes skill megírása és mérése",
          [("Megírás", "fejléc a dokumentációból, szűk allowed-tools"), ("Kérések", "öt betöltendő, három nem"), ("Mérés", "friss munkamenetek, táblázat"), ("Összevetés", "skillel és skillOverrides off mellett")],
          "Mire figyelj: sokan egy munkamenetben próbálják ki az összes kérést – szólj, hogy mindegyikhez friss munkamenet kell. A mintamegoldás: git show m16-kesz:.claude/skills/spec-ellenorzes/SKILL.md. Bővítő: skill-creator plugin.")

# ---- 3. egység
d.szakasz("03", "Alágensek és a munka összehangolása", "Mikor dolgozzon külön ágens?",
          ["Alágenst definiál szűk eszközkörrel", "Független átnézésre használja", "Tudja, ki tartja a tervet az összehangolásnál"],
          "Célmondat: e szakasz után a résztvevő alágenst definiál, független átnézésre használja, és a munkát több ágens között összehangolja.")

s = d.tartalom("03 · Alágens", "Saját kontextus, szűk eszközkör, összefoglaló", """Az alágens nem látja a beszélgetés előzményeit, csak a feladatleírást és a CLAUDE.md-t: ezért független nézőpontot ad, és ezért kell önálló delegáló prompt. Kötelező mező a name és a description; a tools szűkíti az eszközkört – átnézőnek csak olvasás. Pluginból érkező alágens nem kaphat hooks, mcpServers és permissionMode mezőt. Összehangolás: alágensnél a Claude dönt lépésenként; az agent team (kísérleti, sok token) vezetővel és közös feladatlistával dolgozik; a dynamic workflow szkriptje akár több száz alágenst futtat. A legegyszerűbbel kezdj. Futó eset: a rendezvénynaptár biztonsagi-atnezo alágense a projekt saját biztonsági szabályait ismeri.""")
d.kod(s, ".claude/agents/teszt-atnezo.md", ["---", "name: teszt-atnezo", "description: A tesztek érdemi voltát", "  vizsgálja. Használd proaktívan minden", "  PR előtt, amely tesztet érint.", "tools: Read, Grep, Glob", "model: inherit", "---", "Tesztátnéző vagy. A változtatás menetét", "nem láttad, és ez így van jól. …"], h=3.9, meret=11.5)
d.oldalkartya(s, "Ki tartja a tervet?", ["alágens: a Claude, lépésenként", "agent team: a vezető ágens", "dynamic workflow: a szkript", "advisor: erősebb modell tanácsa kulcspontokon"], h=3.9, meret=12.5)

ellenorzo("03 · Ellenőrzés", "Miért ad egy friss kontextusú átnéző alágens független nézőpontot?",
          ["mert nem látta, hogyan született a kód, ezért nem a szerző gondolatmenetét igazolja vissza", "mert mindig erősebb modellt használ", "mert a fő munkamenet minden fájlját újraírja", "mert nem kapja meg a CLAUDE.md-t"], 0,
          "Az alágens a feladatleírásból és a kódból indul; ezért jó átnézésre, és ezért kell a delegáló promptnak önállónak lennie.",
          "Tévképzet: „az alágens okosabb”. Nem okosabb, hanem elfogulatlanabb. Kérdezd meg: mi történik, ha a delegáló prompt így szól: „nézd át, amit megbeszéltünk”?")

gyakorolj(3, "A biztonsagi-atnezo alágens",
          [("Definíció", "projektszabályok, csak olvasó eszközkör"), ("Próbaág", "szándékos hiba: e-mail a naplóban"), ("Átnézés", "@agent-biztonsagi-atnezo"), ("Összevetés", "a plugin security-reviewer alágensével")],
          "Mire figyelj: a próbaág hibája legyen valódi és kimutatható (fájl:sor). Ha az alágens nem találja meg, nézzétek meg együtt a rendszerpromptját: szerepel-e benne a naplószabály? Bővítő: a fő munkamenet mint szervező, két párhuzamos Explore alágenssel.")

# ---- 4. egység
d.szakasz("04", "Hookok és ütemezés", "Hogyan lesz egy lépés kötelező?",
          ["Ismeri a hook eseményeit és kilépési kódjait", "PreToolUse-hookot ír és tesztel", "A jogosultsághoz illő ütemezést választ"],
          "Célmondat: e szakasz után a résztvevő hookokkal kikényszeríti a kötelező lépéseket, és feladatot ütemez.")

s = d.tartalom("04 · Események", "Esemény, szűrő, kezelő – és a kilépési kód", """Felépítés: esemény (PreToolUse), szűrőcsoport (matcher: Edit|Write), kezelő (parancs, HTTP, MCP-eszköz, prompt, alágens). A parancs JSON-t kap a szabványos bemenetén. Kilépési kód: 0 – nincs kifogás (nem engedély!); 2 – blokkol, az ok a hibakimenet; minden más – nem blokkoló hiba, a művelet folytatódik. A PreToolUse JSON-döntése: allow, deny, ask, defer; a tiltás a legerősebb. A /hooks parancs mutatja, mi van bekötve és honnan. Ütemezés: /loop a munkamenetben (min. 1 perc), /schedule a felhőben (min. 1 óra, friss klón), asztali feladat a saját gépen. Futó eset: a rendezvénynaptár jóváhagyás-hookja ask döntést ad, ha a specifikáció jóváhagyottra változna.""")
d.kep(s, str(KEP / "hook-eletciklus.png"), y=1.45, h=4.2)
d.kulcs(s, "Az exit 1 nem blokkol: szabályhoz 2-es kód vagy JSON-döntés kell.", y=5.8)

s = d.tartalom("04 · Példa", "Védett fájlok hookja", """Vezesd végig a szkriptet: a bemenetből jq-val kiolvassa a fájl útvonalát; ha .env vagy migráció, a hibakimenetre írja az okot, és 2-es kóddal kilép – a Claude Code megállítja a szerkesztést. Minden más esetben 0, ami annyit jelent: nincs kifogás, a szokásos engedélyezés dönt. A hook is kód: minta-JSON-nal, a valódi indítási módban kell tesztelni. Mutasd meg a döntések közti különbséget is: titoknál deny, jóváhagyásnál ask – a jóváhagyás emberi döntés, nem tilalom.""")
d.kod(s, ".claude/hooks/vedelem.sh", ["bemenet=$(cat)", "fajl=$(echo \"$bemenet\" | jq -r \\", "  '.tool_input.file_path // \"\"')", "case \"$fajl\" in", "  *.env|*/migrations/*)", "    echo \"Védett fájl: $fajl\" >&2", "    exit 2 ;;   # blokkol", "esac", "exit 0        # nincs kifogás"], h=3.9, meret=12)
d.oldalkartya(s, "Döntések", ["exit 2: blokkol", "exit 1: NEM blokkol", "deny: titok, tiltott fájl", "ask: emberi döntés kell", "Stop + exit 2: folytatja a munkát"], h=3.9, meret=13)

ellenorzo("04 · Ellenőrzés", "Egy hooknak szabályt kell kikényszerítenie. Mi kell ehhez a kimenetében?",
          ["a 2-es kilépési kód vagy a JSON-kimenet tiltó döntése", "az 1-es kilépési kód", "egy figyelmeztetés a szabványos kimeneten", "semmi, a hook puszta lefutása elég"], 0,
          "Az 1-es kód nem blokkoló hiba: a művelet folytatódik, csak egy hibajelzés marad utána.",
          "Akik shell-szkriptből jönnek, szinte mind a B-t választják. Ez az óra egyik legfontosabb pillanata: mutasd meg élőben, hogy az exit 1-es hook mellett a szerkesztés lefut.")

gyakorolj(4, "Hook a specifikáció jóváhagyására",
          [("Hook", "jovahagyas.py, ask döntés"), ("Teszt", "valódi alfolyamat, JSON-bemenet"), ("Bekötés", "settings.json, /hooks"), ("Próba", "friss munkamenet, elutasítás, git diff")],
          "Mire figyelj: a kézi próbánál macOS-en és Linuxon $?, PowerShellben $LASTEXITCODE mutatja a kilépési kódot. Ha a rákérdezés nem jelenik meg, nézzétek meg, hogy az ágens nem Bash-parancsot használt-e – ezt az Edit|Write szűrő nem látja. Bővítő: /loop a CI figyelésére.")

# ---- 5. egység
d.szakasz("05", "Pluginok és marketplace", "Hogyan kapja meg a csapat egy paranccsal?",
          ["Plugint épít a rögzített szerkezetben", "Marketplace-t ír és ellenőriz", "Telepítési hatókört választ"],
          "Célmondat: e szakasz után a résztvevő plugint és marketplace-t készít, és a csapatban terjeszti.")

s = d.tartalom("05 · Plugin", "Szerkezet, névtér, terjesztés", """A plugin jegyzéke a .claude-plugin/plugin.json (csak a name kötelező); az összetevők a gyökérben: skills/, agents/, hooks/hooks.json, .mcp.json. A marketplace.json-ban name, owner és plugins kell; bejegyzésenként name és source. Ellenőrzés: claude plugin validate; fejlesztés: --plugin-dir és /reload-plugins. Hatókör: felhasználói, projekt, helyi – projektnél mindenki telepít is. A plugin a telepítő jogaival fut, ezért telepítés előtt át kell nézni, mint egy függőséget. Futó eset: a rendezvénynaptár beállításai az extraKnownMarketplaces és az enabledPlugins kulccsal kötik a projekthez a könyv pluginját.""")
d.kod(s, "A könyv tárolója mint marketplace", ["vibe-coding/", "├── .claude-plugin/marketplace.json", "│     name: vibe-coding", "│     plugins: fejlesztoi-keszlet", "│       source: ./eszkoztar/fejlesztoi-keszlet", "└── eszkoztar/fejlesztoi-keszlet/", "    ├── .claude-plugin/plugin.json", "    ├── skills/  (7 skill)", "    ├── agents/  (4 alágens)", "    └── templates/"], h=3.9, meret=11.5)
d.oldalkartya(s, "Mielőtt telepítesz", ["ki a szerző?", "mit futtatnak a hookok?", "mit enged az allowed-tools?", "milyen MCP-szerver indul?"], h=3.9, meret=13)

ellenorzo("05 · Ellenőrzés", "Mi történik, ha a plugint projekt-hatókörrel kapcsoljuk be?",
          ["a bekapcsolás a verziókezelt beállításba kerül, de mindenkinek telepítenie is kell", "a plugin automatikusan települ mindenki gépére a klónozáskor", "a plugin csak nálunk, csak ebben a tárolóban lesz bekapcsolva", "a plugin a saját gép minden projektjében bekapcsol"], 0,
          "A helyi hatókör a .claude/settings.local.json, a felhasználói a ~/.claude/settings.json; az extraKnownMarketplaces csak megbízhatónak jelölt mappában érvényesül.",
          "Tévképzet: „ha a tárolóban van, mindenkinél működik”. Kérdezd meg: mi kell még egy új munkatárs gépén?")

gyakorolj(5, "A könyv pluginja közelről és a csapat marketplace-e",
          [("Átnézés", "claude plugin details, jogok táblázata"), ("Csomagolás", "skill + alágens pluginba"), ("Ellenőrzés", "claude plugin validate"), ("Próba", "helyi hatókör, névtér, eltávolítás")],
          "Mire figyelj: a marketplace.json bejegyzésének neve egyezzen a plugin.json nevével, a forrás relatív útvonal legyen. PowerShellben a ~ helyett $HOME kell. Bővítő: hooks mező a plugin alágensében – miért nem töltődik be?")

# ---- zárás
s = d.tartalom("Összefoglalás", "A módszer nyolc lépésben", "Kérd meg a csoportot, hogy mindenki válasszon egy lépést, amelyet a saját projektjében elsőként vezetne be, és indokolja egy mondatban.")
lep = [("1 Jel alapján", "bővíts"), ("2 Rövid CLAUDE.md", "szabály, skill"), ("3 Jó leírás", "szűk allowed-tools"), ("4 Friss munkamenet", "skillel és nélküle"),
       ("5 Alágens", "önálló feladatleírással"), ("6 Hook", "ami alól nincs kivétel"), ("7 Ütemezés", "a jogosultsághoz"), ("8 Plugin", "több tárolóhoz, átnézve")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, NARANCS, ZOLD, KEK])
d.kulcs(s, "Az utasításfájl kér, a hook kikényszerít, a plugin terjeszt.", y=5.5)

s = d.tartalom("Ismétlés", "Korábbi fejezetekből", """Kevert ismétlés: mindegyik kérdés egy korábbi fejezet szakaszára épül, amelyre ez a modul támaszkodik. Válaszok: 1. A 3. fejezet szerint a nem determinisztikus utasítást a modell értelmezi, a determinisztikust a Claude Code hajtja végre. 2. Az MCP-szerver eszközöket és adatokat ad az ágensnek; a rendezvénynaptáré csak olvas. 3. A „kész” hook a Stop eseményen 2-es kóddal folytatásra kényszerít. 4. A skillek, pluginok és MCP-szerverek az ellátási lánc részei.""")
d.oldalkartya(s, "Emlékszel még?", ["3. fejezet: mi a különbség a kérés és a kikényszerítés között?", "10. fejezet: mit ad egy MCP-szerver az ágensnek?", "12. fejezet: hogyan köti a „kész” állítást a hook az ellenőrzésekhez?", "13. fejezet: miért ellátási lánc egy plugin?"], x=0.95, y=1.45, w=11.45, h=3.9, meret=14.5)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/16.html", y=5.6)

s = d.tartalom("Összegző feladat", "Egy visszatérő gondból építőelem", f"Az összegző feladat a teljes fejezetet átfogja: a hallgató a saját tanulási naplójából választ visszatérő gondot, a jeltáblázat alapján építőelemet választ, megvalósítja, friss munkamenetben teszteli, és leírja az árát. Gyakorlat: {LABOR}#sec-labor-16-osszegzo",
               lead="A tanulási naplóból: egy hiba vagy egy ismétlődő kérés, amelyre most már van válasz.")
d.folyam(s, [("Jel", "a naplóból"), ("Döntés", "melyik építőelem, miért"), ("Megvalósítás", "a projektben"), ("Teszt", "friss munkamenet, minta-JSON"), ("Leírás", "docs/epitoelemek.md: az ára")], y=2.3, h_fej=0.62, h_test=1.3, meret=12.5)
d.kulcs(s, "Találd meg a hibát: egy exit 1-gyel tiltó hook és egy túl tág allowed-tools.", y=4.75)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Anthropic: Claude Code-dokumentáció (2026. december) – Extend Claude Code; How Claude remembers your project", "Skills; Create custom subagents; Agent teams; Dynamic workflows; Advisor tool",
     "Hooks reference; Run prompts on a schedule; Automate work with scheduled tasks", "Plugins overview; Create a marketplace; Install and manage plugins; All settings",
     "Mintaprojekt: .claude/settings.json, .claude/hooks/, .claude/rules/, .claude/skills/, .claude/agents/ (m16-kesz); könyv: eszkoztar/fejlesztoi-keszlet"], meret=13, ter=5)

d.ment(KI / "16-halado.pptx")
print("kész:", len(d.prs.slides), "dia")
