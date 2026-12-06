#!/usr/bin/env python3
"""A 16. modul diasora: Haladó Claude Code – skillek, alágensek, hookok, pluginok."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 16. modul")

d.cimdia("Haladó Claude Code: skillek, alágensek, hookok, pluginok", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 16. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/16-halado.html\nGyakorlat: {WEB}/gyakorlat/laborok/16-halado.html\nMintamegoldás: rendezvenynaptar, m16-start → m16-kesz; .claude/rules/mobil.md, .claude/skills/spec-ellenorzes, .claude/agents/biztonsagi-atnezo.md, .claude/hooks/jovahagyas.py. A Claude Code-funkciók a hivatalos dokumentáció 2026. december 6-i állapota szerint.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz. A futó esetben a rendezvénynaptár egy útvonalhoz kötött szabályt, egy saját skillt, egy saját biztonsági átnéző alágenst és egy jóváhagyás-védelmi hookot kap, a csapat pedig saját marketplace-t.")
for i, (a, b) in enumerate([("01", "Az építőelemek térképe"), ("02", "Skillek"), ("03", "Alágensek és orchestrálás"), ("04", "Hookok és ütemezés"), ("05", "Pluginok és marketplace")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["építőelemet választ a jel alapján", "skillt ír és tesztel", "alágenst definiál", "hookkal kikényszerít", "plugint és marketplace-t készít"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A csapat tudása még mindig promptokban él", """A rendezvénynaptár CLAUDE.md-je a 13. modul után 81 sorra és 12 szakaszra nőtt; a mobilszabályok akkor is betöltődnek, amikor az ágens migrációt ír. A „ne találj ki üzleti szabályt” kérés négy gyakorlat mintapromptjában ismétlődik. A „specifikációt csak ember hagyhat jóvá” szabályt pedig semmi sem kényszeríti ki: a modell vagy betartja, vagy nem.""",
               lead="Három jel, három építőelem: szabály, skill, hook.")
d.nagyszamok(s, [("81", "sor a CLAUDE.md-ben", "12 szakasz, minden munkamenetben"), ("4", "gyakorlat ismétli ugyanazt a kérést", "6., 10., 11., 15. gyakorlat"), ("0", "kikényszerítés a jóváhagyásra", "csak egy CLAUDE.md-sor")], y=2.3, h=2.7)
d.kulcs(s, "A CLAUDE.md-ben leírt tiltás kérés, nem garancia.", y=5.3)

d.szakasz("01", "Az építőelemek térképe", "Mikor melyik építőelem?",
          ["Megkülönbözteti a determinisztikus és a nem determinisztikus utasítást", "Ismeri az építőelemek kontextusköltségét", "A jel alapján választ"], "Szakasznyitó.")

s = d.tartalom("01 · Térkép", "Mindig jelen, igény szerint, eseményre", """A CLAUDE.md és a szabályok a munkamenet elején töltődnek be; a skill, az alágens és az MCP-szerver igény szerint dolgozik; a hookot és az ütemezett feladatot a Claude Code indítja. A plugin mindezt egy telepíthető egységbe csomagolja, a marketplace pedig katalógust ad hozzá. A döntő kérdés: elég-e, ha a modell olvassa, vagy kivétel nélkül meg kell történnie?""")
d.kep(s, str(KEP / "epitoelemek.png"), y=1.45, h=4.2)
d.kulcs(s, "Ami alól nincs kivétel, az hookba vagy tiltó szabályba kerül.", y=5.8)

s = d.tartalom("01 · Jelek", "Jel alapján bővíts", """A dokumentáció jeleket sorol fel, amelyek egy-egy új építőelemet indokolnak. A táblázat a rendezvénynaptár példáit mutatja. A kontextusköltség is számít: a CLAUDE.md minden kérésben ott van, a skillből csak a leírás, a hook semmit sem foglal, ha nem ad vissza szöveget.""")
d.tablazat(s, ["Ha ezt tapasztalod…", "Ezt vezesd be", "A rendezvénynaptárban"], [["kétszer ugyanaz a konvenció-hiba", "CLAUDE.md-sor", "Europe/Budapest időzóna"], ["szabály csak bizonyos fájloknál kell", "szabály paths mezővel", ".claude/rules/mobil.md"], ["ugyanazt a promptot gépeled", "skill", "/fejlesztoi-keszlet:spec-interview"], ["a mellékfeladat elárasztaná a beszélgetést", "alágens", "spec-reviewer, biztonsagi-atnezo"], ["mindig meg kell történnie", "hook", "tesztvédelem, „kész”, jóváhagyás"], ["egy második tárolónak is kell", "plugin", "fejlesztoi-keszlet@vibe-coding"]], y=1.6, oszlop=[4.3, 2.75, 4.4], meret=12.5, sormag=0.5)
d.kulcs(s, "A Mobil szakasz a három érintett mappához kötött szabályba költözik.", y=5.5)

d.szakasz("02", "Skillek", "Hogyan lesz az ismétlődő promptból parancs?",
          ["Megírja a SKILL.md fejlécét és törzsét", "Argumentumot és dinamikus tartalmat használ", "Friss munkamenetben, a skillel és nélküle tesztel"], "Szakasznyitó.")

s = d.tartalom("02 · Szerkezet", "SKILL.md: fejléc és utasítás", """A skill egy mappa SKILL.md fájllal. A helye dönti el, kinek érhető el: személyes, projekt, plugin (névtérrel). A leírás alapján tölti be a modell; a teljes szöveg csak meghíváskor kerül a kontextusba. A disable-model-invocation: true mellett csak ember indíthatja, és a leírás sem foglal helyet. A !`parancs` a betöltés előtt fut, kimenete a szövegbe kerül.""")
d.kod(s, ".claude/skills/spec-ellenorzes/SKILL.md", ["---", "name: spec-ellenorzes", "description: A rendezvénynaptár egy ágának", "  összevetése a specifikációval PR előtt …", 'argument-hint: "[a SPEC mappája]"', "allowed-tools: Read Grep Glob", "  Bash(git diff *) Bash(make lefedettseg)", "---", "!`git diff --stat main...HEAD`", "A vizsgált specifikáció: $ARGUMENTS …"], h=3.9, meret=11.5)
d.oldalkartya(s, "Fő mezők", ["description – mikor kell", "argument-hint, arguments", "disable-model-invocation", "user-invocable", "allowed-tools", "context: fork, agent"], h=3.9, meret=13)

s = d.tartalom("02 · Tesztelés", "Betöltődik-e, és jól dolgozik-e?", """A betöltődés csak annyit mond, hogy a modell megtalálta a skillt. Két külön mérés kell: betöltődik-e a megfelelő kérésekre, és jó-e az eredmény. Mindkettő friss munkamenetben, a skillel és nélküle (skillOverrides: "off"). A skill-creator plugin ezt automatizálja: tesztesetek, külön alágensek, pontozás, vak összevetés, leíráshangolás.""",
               lead="A skill írása közben felgyűlt kontextus elfedi az utasítások hiányait.")
d.folyam(s, [("1 Kérések", "5 betöltendő, 3 nem"), ("2 Friss munkamenet", "a skillel"), ("3 Kikapcsolva", "ugyanazok a kérések"), ("4 Összevetés", "betöltődés, eredmény"), ("5 Javítás", "leírás vagy szöveg")], y=2.6, h_fej=0.62, h_test=1.2, meret=12.5)
d.kulcs(s, "Az allowed-tools jogot ad: idegen tároló skilljeit futtatás előtt nézd át.", y=4.9)

d.szakasz("03", "Alágensek és orchestrálás", "Mikor dolgozzon külön ágens?",
          ["Alágenst definiál szűk eszközkörrel", "Független átnézésre használja", "Ismeri az agent team, a dynamic workflow és az advisor helyét"], "Szakasznyitó.")

s = d.tartalom("03 · Alágens", "Saját kontextus, szűk eszközkör, összefoglaló", """Az alágens nem látja a beszélgetés előzményeit, csak a feladatleírást és a CLAUDE.md-t; ezért független nézőpontot ad. Kötelező mező a name és a description; a tools szűkíti az eszközkört. Pluginból érkező alágens nem kaphat hooks, mcpServers és permissionMode mezőt. Meghívás: természetes nyelven, @agent-név, vagy claude --agent név.""")
d.kod(s, ".claude/agents/biztonsagi-atnezo.md", ["---", "name: biztonsagi-atnezo", "description: A rendezvénynaptár saját", "  biztonsági átnézője … nem módosít,", "  csak jelez.", "tools: Read, Grep, Glob, Bash", "model: inherit", "---", "Te a rendezvénynaptár biztonsági", "átnézője vagy …"], h=3.9, meret=11.5)
d.oldalkartya(s, "Projektszabályok", ["401-teszt minden új végponthoz", "napló személyes adat nélkül", "csak olvasó MCP-szerver", "service worker: nincs bejelentkezett kérés", "átirányítás csak saját útvonalra"], h=3.9, meret=12.5)

s = d.tartalom("03 · Összehangolás", "Ki tartja a tervet?", """Alágensnél a Claude dönt lépésenként. Az agent team kísérleti: egy vezető és társak közös feladatlistán, sok tokennel. A dynamic workflow egy szkript, amely akár több száz alágenst futtat; a /deep-research is ilyen. Az advisor kísérleti eszköz: kulcspontokon egy erősebb modell tanácsát kéri.""")
d.tablazat(s, ["Szempont", "Alágens", "Agent team", "Dynamic workflow"], [["Ki dönt?", "a Claude, lépésenként", "a vezető ágens", "a szkript"], ["Részeredmény", "a Claude kontextusában", "közös feladatlistán", "a szkript változóiban"], ["Ismételhető", "a definíció", "a csapat definíciója", "maga az összehangolás"], ["Lépték", "néhány feladat", "néhány hosszan futó társ", "tucatnyi–több száz ágens"]], y=2.3, oszlop=[2.4, 3.0, 3.0, 3.05], meret=12.5, sormag=0.5)
d.kulcs(s, "A skill és az alágens össze is kapcsolható: context: fork, illetve skills mező.", y=5.0)

d.szakasz("04", "Hookok és ütemezés", "Hogyan lesz egy lépés kötelező?",
          ["Ismeri a hook eseményeit és kilépési kódjait", "PreToolUse-hookot ír és tesztel", "A jogosultsághoz illő ütemezést választ"], "Szakasznyitó.")

s = d.tartalom("04 · Események", "Egy munkamenet hookjai", """Esemény, szűrőcsoport (matcher), kezelő. A kezelő parancs, HTTP-kérés, MCP-eszköz, prompt vagy alágens. Kilépési kód: 0 – siker, a JSON mezői érvényesülnek; 2 – blokkol, az ok a hibakimenet; más – nem blokkoló hiba, a művelet folytatódik. A PreToolUse döntése: allow, deny, ask vagy defer.""")
d.kep(s, str(KEP / "hook-eletciklus.png"), y=1.45, h=4.2)
d.kulcs(s, "Az exit 1 nem blokkol: szabályhoz 2-es kód vagy JSON-döntés kell.", y=5.8)

s = d.tartalom("04 · Futó eset", "Négy projekthook, kétféle döntés", """A tesztvédelem és az új jóváhagyás-hook rákérdez (ask): a teszt gyengítése és a jóváhagyás jogos lehet, de emberi döntés. A titokvédelem megtagad (deny): titoknak nincs jogos helye. A „kész” hook a Stop eseményen 2-es kóddal folytatásra kényszerít; a stop_hook_active véd a végtelen ciklus ellen. A jovahagyas.py-nak saját tesztje van.""",
               lead="A hook is kód: a valódi indítási módban, JSON-bemenettel tesztelendő.")
d.kartyak(s, [("tesztvedelem.py", ["PreToolUse", "kevesebb assert, skip", "", "**ask**"]), ("titokvedelem.py", ["PreToolUse", "titokformátum, .env", "", "**deny**"]), ("jovahagyas.py", ["PreToolUse", "SPEC „jóváhagyva”", "", "**ask**"]), ("kesz.py", ["Stop", "gyors kör bukik", "", "**2-es kód**"])], y=2.55, h=2.5, szin=[NARANCS, PIROS, NARANCS, KEK], meret=12.5)
d.kulcs(s, "Az Edit|Write szűrő nem látja a Bash-parancsot: a fő ágat a CI kapuja is védi.", y=5.3)

s = d.tartalom("04 · Ütemezés", "Időzítve – a jogosultsághoz igazodva", """A /loop a nyitott munkamenetben ismétel (legkisebb köz 1 perc, 30 nap után lejár). A felhőben futó ütemezett feladat (/schedule) a gép nélkül is fut, friss klónnal, alapértelmezés szerint automatikus módban, claude/ ágra; legkisebb köz 1 óra. Az asztali alkalmazás feladata a saját gépen fut. A rendezvénynaptár napi éles ellenőrzése szándékosan nem ágens, hanem GitHub Actions.""")
d.tablazat(s, ["Szempont", "/loop", "Felhő", "Asztali"], [["Hol fut?", "a saját gépen", "felhőben", "a saját gépen"], ["Kell nyitott munkamenet?", "igen", "nem", "nem"], ["Helyi fájlok", "igen", "nem (friss klón)", "igen"], ["Legkisebb köz", "1 perc", "1 óra", "1 perc (Claude), 1 óra (űrlap)"]], y=2.6, oszlop=[3.2, 2.4, 2.6, 3.25], meret=12.5, sormag=0.5)
d.kulcs(s, "Ahol nincs szükség mérlegelésre, a determinisztikus eszköz a jobb.", y=5.3)

d.szakasz("05", "Pluginok és marketplace", "Hogyan kapja meg a csapat egy paranccsal?",
          ["Plugint épít a rögzített szerkezetben", "Marketplace-t ír és ellenőriz", "Telepítési hatókört választ"], "Szakasznyitó.")

s = d.tartalom("05 · Plugin", "Szerkezet, névtér, terjesztés", """A plugin jegyzéke a .claude-plugin/plugin.json (csak a name kötelező); az összetevők a gyökérben: skills/, agents/, hooks/hooks.json, .mcp.json. A marketplace.json-ban name, owner és plugins kell; bejegyzésenként name és source. Ellenőrzés: claude plugin validate; fejlesztés: --plugin-dir és /reload-plugins.""")
d.kod(s, "A könyv tárolója mint marketplace", ["vibe-coding/", "├── .claude-plugin/marketplace.json", "│     name: vibe-coding", "│     plugins: fejlesztoi-keszlet", "│       source: ./eszkoztar/fejlesztoi-keszlet", "└── eszkoztar/fejlesztoi-keszlet/", "    ├── .claude-plugin/plugin.json", "    ├── skills/  (7 skill)", "    ├── agents/  (4 alágens)", "    └── templates/"], h=3.9, meret=11.5)
d.oldalkartya(s, "Hatókörök", ["felhasználói: ~/.claude/settings.json", "projekt: .claude/settings.json", "helyi: .claude/settings.local.json", "projektnél mindenki telepít is"], h=3.9, meret=12.5)

s = d.tartalom("05 · Futó eset", "A plugin a csapat beállításaiban", """A rendezvénynaptár settings.json-ja az extraKnownMarketplaces kulccsal a vibe-coding marketplace-t, az enabledPlugins kulccsal a fejlesztoi-keszlet@vibe-coding plugint adja. A marketplace a megbízhatónak jelölt mappában érvényesül; a plugint mindenki a saját gépén telepíti. A projekt saját elemei a tárolóban maradnak.""",
               lead="A plugin a munkamódot viszi több tárolóba, a tároló a projekt tudását őrzi.")
d.kartyak(s, [("Pluginban", ["spec-interview, spec-review", "plan-from-spec, tdd-step", "pr-ready, release-notes", "általános alágensek"]), ("A tárolóban", ["rules/mobil.md", "skills/spec-ellenorzes", "agents/biztonsagi-atnezo", "négy hook"]), ("Mielőtt telepítesz", ["ki a szerző?", "mit futtatnak a hookok?", "mit enged az allowed-tools?", "milyen MCP-szerver indul?"])], y=2.55, h=2.6, szin=[KEK, ZOLD, NARANCS], meret=12.5)
d.kulcs(s, "A plugin a telepítő jogaival fut, akármelyik marketplace-ből jön.", y=5.4)

s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Jel alapján", "bővíts"), ("2 Rövid CLAUDE.md", "szabály, skill"), ("3 Jó leírás", "szűk allowed-tools"), ("4 Friss munkamenet", "skillel és nélküle"),
       ("5 Alágens", "független munkára"), ("6 Hook", "ami alól nincs kivétel"), ("7 Ütemezés", "a jogosultsághoz"), ("8 Plugin", "több tárolóhoz")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, NARANCS, ZOLD, KEK])
d.kulcs(s, "A CLAUDE.md kér, a hook kikényszerít, a plugin terjeszt.", y=5.5)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A modell értelmezi, illetve a Claude Code hajtja végre. 2. Illeszkedő fájlnál; máshol hiányzik. 3. Leírás, illetve teljes szöveg; disable-model-invocation mellett a leírás sem. 4. A felgyűlt kontextus elfedi a hiányokat. 5. Az előzményeket; nem a szerzőt igazolja vissza. 6. A Claude, a vezető ágens, a szkript. 7. A 2-es blokkol, az 1-es nem; a Stop 2-es kódja folytatásra kényszerít. 8. A jóváhagyás emberi döntés, nem tilalom. 9. Felhasználói, projekt, helyi; a projektnél mindenki telepít.""")
d.oldalkartya(s, "Gondold végig", ["Determinisztikus vagy nem?", "Mikor töltődik be a paths-szabály?", "Mi kerül a kontextusba a skillből?", "Miért friss munkamenet?", "Mit nem lát az alágens?", "Ki tartja a tervet?", "Exit 2 vagy exit 1?", "Miért ask, nem deny?", "Melyik hatókör kinek szól?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/16.html", y=5.8)

s = d.tartalom("Zárás", "A 16. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/16-halado.html · Kiindulás: m16-start · Minta: m16-kesz", lead="Hat feladat a plugin megismerésétől a csapat marketplace-éig.")
d.kartyak(s, [("1 Plugin", ["details, jogok"]), ("2 Szabály", ["Mobil → paths"]), ("3 Skill", ["spec-ellenorzes, teszt"]), ("4 Alágens", ["biztonsagi-atnezo"]), ("5 Hook", ["jóváhagyás: ask"]), ("6 Marketplace", ["validate, hatókör"])], y=1.95, h=2.6, meret=12, cimmeret=13)
d.kulcs(s, "Leadandó: a négy projektfájl, zöld hooktesztek, a skill mérési eredménye.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Anthropic: Claude Code-dokumentáció (2026. december 6.) – Extend Claude Code; How Claude remembers your project", "Skills; Create custom subagents; Agent teams; Dynamic workflows; Advisor tool",
     "Hooks reference; Run prompts on a schedule; Automate work with scheduled tasks", "Plugins overview; Create a marketplace; Install and manage plugins; All settings",
     "Mintaprojekt: .claude/settings.json, .claude/hooks/, CLAUDE.md; könyv: eszkoztar/fejlesztoi-keszlet, .claude-plugin/marketplace.json"], meret=13, ter=5)

d.ment(KI / "16-halado.pptx")
print("kész:", len(d.prs.slides), "dia")
