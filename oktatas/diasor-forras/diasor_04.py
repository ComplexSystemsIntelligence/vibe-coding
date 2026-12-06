#!/usr/bin/env python3
"""A 4. modul diasora: Rendszerezett munka ágenssel – útmutató, eljárások, védőkorlátok (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LABOR = f"{WEB}/gyakorlat/laborok/04-munkarend.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 4. modul")


def ellenorizd_gyakorold(n, rovat, kerdes, valaszok, helyes, magyarazat, tevkep, feladat, mit, oktatoi):
    """Egy kérdés a kérdésbankból és a hozzá tartozó laborfeladat egy dián; a válasz a jegyzetben."""
    betuk = "ABCD"
    jegyzet = (f"Ellenőrző kérdés: hagyj időt, kérj szavazást. Helyes válasz: {betuk[helyes]}. {magyarazat} "
               f"Tipikus tévképzet: {tevkep} Utána: {n}. feladat ({feladat}). {oktatoi}")
    s = d.tartalom(rovat, "Ellenőrizd magad – és gyakorold", jegyzet, lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.05 + i * 0.78
        d.doboz(s, 0.95, y, 7.3, 0.66, SZURKE)
        d.doboz(s, 0.95, y, 0.07, 0.66, [KEK, TURKIZ, NARANCS, SOTET][i])
        t = d.tb(s, 1.15, y, 0.5, 0.66, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.65, y, 6.5, 0.66, v, anchor=MSO_ANCHOR.MIDDLE, meret=13)
    d.oldalkartya(s, f"Most gyakorolj: {n}. feladat", [f"**{feladat}**"] + mit + [(f"Ugrás a(z) {n}. feladatra", {"link": LABOR + f"#sec-labor-04-{n}"})],
                  x=8.55, y=2.05, w=3.85, h=3.25, meret=12)
    d.kulcs(s, "Előbb egyedül, aztán párban; a feladat eredményét az „Ezt kell látnod” pont alapján ellenőrizd.", y=5.45)


# 1 ---------------------------------------------------------------- cím
d.cimdia("Rendszerezett munka ágenssel:\nútmutató, eljárások, védőkorlátok",
         "A vibe codingtól az ágensalapú szoftverfejlesztésig – 4. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""A modul a 3. modul alapfelszerelésére épít: hogyan dolgozzunk rajta rendszerezetten. Az ágens építőelemeinek térképe, a munkaciklus (felderítés, terv, megvalósítás, ellenőrzés, rögzítés) és a munkamenet gondozása, majd sorra a munkarend elemei: CLAUDE.md és szabályfájl, az első skill, független átnéző alágens, három hook és egy MCP-szerver, végül a teljes munkarend.
Előfeltétel: a 3. gyakorlat (működő fejlesztői konténer, engedélyezési módok, tiltó szabály).
Kézikönyv: {WEB}/kezikonyv/fejezetek/04-munkarend.html
Gyakorlat: {LABOR}""")

# 2 ---------------------------------------------------------------- nyitó eset
s = d.tartalom("Nyitó eset", "A gyakornok és a házirend", """Meséld el: egy könyvelőiroda gyakornoka ügyes, de minden reggel újra el kell mondani neki ugyanazt; hibázik a mappákkal, és elküld egy félkész bevallást, mert késznek látszott. A vezető minden hibánál egy sorral bővíti a levelet, amely három oldalra nő.
Kérdezd meg: mit tennétek a helyében? Gyűjts válaszokat, és rendezd négy csoportba: rövid házirend (mindig), külön lap a havi záráshoz (néha), zár a széfen (soha nem mérlegelhető), második ember az elküldés előtt (független átnézés). Vezesd át: ugyanez a négy eszköz az ágensnél a CLAUDE.md, a skill, a hook és az átnéző alágens.""",
               lead="Ugyanaz a gyakornok – más munkarend.")
d.kartyak(s, [("Házirend", ["Egy oldal, ami", "minden nap kell.", "", "**→ CLAUDE.md**"]),
              ("Zárási lap", ["Akkor kell elő-", "venni, ha zárunk.", "", "**→ skill**"]),
              ("Zár a széfen", ["Nincs mit mérlegelni.", "", "", "**→ hook, tiltó szabály**"]),
              ("Második ember", ["Nem látta, hogyan", "készült.", "", "**→ átnéző alágens**"])],
          y=1.95, h=3.2, szin=[KEK, TURKIZ, PIROS, SOTET])
d.kulcs(s, "A kérdés nem az, mit írjunk még a levélbe, hanem hogy melyik tudás hová való.", y=5.45)

# 3 ---------------------------------------------------------------- napirend
s = d.tartalom("Napirend", "Nyolc egység: olvasd → ellenőrizd → gyakorold", """Az óra nyolc egységből áll, mindegyikhez egy tanulási eredmény, egy rövid magyarázat, egy ellenőrző kérdés és a gyakorlati útmutató azonos sorszámú feladata tartozik. Az 1. feladat a mintaprojekt fő ágán fut, a 2–8. a m04-start címkéről indul, és a hallgatók lépésenként felépítik a munkarendet.""")
egysegek = ["Az ágens építőelemei", "A munkaciklus és a munkamenet", "CLAUDE.md és szabályfájl", "Az első skill",
            "Alágensek: felderítő és átnéző", "Hookok", "MCP-szerver bekötése", "A teljes munkarend"]
for i, b in enumerate(egysegek):
    y = 1.5 + i * 0.47
    d.doboz(s, 0.95, y, 6.6, 0.4, SZURKE)
    t = d.tb(s, 1.1, y, 0.6, 0.4, str(i + 1), anchor=MSO_ANCHOR.MIDDLE, meret=14, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 1.7, y, 5.8, 0.4, b, anchor=MSO_ANCHOR.MIDDLE, meret=13.5)
d.oldalkartya(s, "Minden egységben", ["egy cél", "rövid magyarázat", "egy ellenőrző kérdés", "egy gyakorlati feladat", "", "A végén: összegző feladat (szójegyzék a teljes munkarenddel), napló, fejezetteszt"],
              x=8.1, y=1.5, w=4.3, h=3.75)

# ================================================================= 1
d.szakasz("1", "Az ágens építőelemei", "Melyik építőelem milyen gondot old meg, és hol él?",
          ["Megnevezi az építőelemeket és a helyüket", "Helyzethez illő elemet választ"],
          "Az egység célja: a hallgató megnevezze a Claude Code építőelemeit, megmondja, melyik milyen gondot old meg és hol él, és helyzethez válasszon. Áttekintés: az elkészítés a további egységekben következik; az összehangolás, az ütemezés és a pluginok a 17. modulban. Kérdezd meg: ki írt már ugyanazt a promptot harmadszor?")
s = d.tartalom("1 · Térkép", "Ki dönt, és hol dolgozik az elem?", """Két kérdés rendezi a térképet. Ki dönt? Felül a modell (kérés: CLAUDE.md, skill, eszköz, alágens, MCP-szerver), alul szabály, szkript vagy időzítés (kikényszerítés: tiltó szabály, hook, ütemezés). Hol dolgozik? A fő beszélgetésben, külön kontextusban vagy a munkameneten kívül.
Kösd vissza a 3. modulhoz: a nem determinisztikus és determinisztikus utasítás különbsége az első szempont. A dokumentáció szerint a CLAUDE.md-be vagy skillbe írt „soha ne szerkeszd a .env-et” kérés, nem garancia.
A jeltáblázatot ne bevásárlólistaként mutasd: minden elem kontextust foglal (kontextusköltség), a CLAUDE.md-vel kezdünk, a többit a jel megjelenésekor vesszük fel. Az eszközhívásokat a Ctrl+O átiratnézet mutatja.""",
               lead="Felülről lefelé nő a garancia, balról jobbra a távolság a fő beszélgetéstől.")
d.kep(s, str(KEP / "cc-epitoelemek.png"), x=0.95, y=1.85, w=7.3, h=4.15)
d.oldalkartya(s, "A jel: mikor melyik?", ["kétszer ugyanaz a hiba → CLAUDE.md", "harmadszor ugyanaz az eljárás → skill", "adatot másolsz → MCP-szerver",
                                         "elárasztja a beszélgetést → alágens", "mindig meg kell történnie → hook", "második tároló → plugin (17. modul)"],
              x=8.55, y=1.95, w=3.85, h=4.0, meret=12.5)
ellenorizd_gyakorold(1, "1 · Építőelemek", "Hetente ugyanazt a négylépéses ellenőrzési eljárást gépeled be. Melyik építőelem való erre?",
                     ["Hook, amely minden fájlírás előtt automatikusan lefut.", "Skill, amelyet a modell a leírása alapján betölt, vagy te indítasz.", "MCP-szerver, amely egy külső rendszer adatait köti be.", "Plugin, mert egy skillt is csak csomagban lehet használni."],
                     1, "Az ismétlődő eljárás skillbe való; csak a neve és a leírása foglal helyet, a szöveg használatkor töltődik be.",
                     "minden ismétlődő dolog hook – pedig a hook eseményre fut, és nem gondolkodik.",
                     "a fő ág építőelemeinek felderítése", ["/memory, /skills, /hooks, /mcp", "eszközök és Ctrl+O", "besorolás, négy helyzet"],
                     "A feladat a fő ágon fut; ha a Claude Code MCP-jóváhagyást kér, beszéljétek meg, mit indítana.")

# ================================================================= 2
d.szakasz("2", "A munkaciklus és a munkamenet", "Hogyan jutunk el egy feladaton a megértéstől az ellenőrzött eredményig?",
          ["Felderítés, terv, megvalósítás, ellenőrzés, rögzítés", "Gondozza a munkamenetet és a kontextust"],
          "Az egység célja: a hallgató egy feladatot a munkaciklusban vigyen végig, és tudatosan gondozza a munkamenetet. A munkamenetek két okból mennek félre: hiányzó információ, vagy nincs mit lefuttatni a „kész” ellenőrzésére.")
s = d.tartalom("2 · Munkaciklus", "Felderítés → terv → megvalósítás → ellenőrzés → rögzítés", """Plan mód (3. modul): Shift+Tab, /plan előtag, claude --permission-mode plan. A terv jóváhagyásakor választunk: automatikus mód (ahol nem érhető el: szerkesztések elfogadása), minden szerkesztés kézi jóváhagyása, vagy további tervezés; Ctrl+G: a terv a saját szerkesztőben. Terv kell: bizonytalan megközelítés, több fájl, ismeretlen kód; egy mondatban leírható változáshoz nem.
Ellenőrzés négy erősséggel: promptban, /goal feltétellel, Stop-hookkal, független átnézővel – mindig bizonyítékkal (parancs és kimenet). A modell és az erőfeszítés a munka elején dől el (2. modul); a közepes szint a mindennapi munkára elég (2026. decemberi állapot).
Munkamenet: /context, /clear, /compact fókusszal, Esc és /rewind (az ellenőrzőpont csak az ágens szerkesztéseit követi, a git nem helyettesíthető vele), /btw, /rename és claude --resume; két sikertelen javítás után /clear és jobb prompt. Hat hibaminta: mindent egy munkamenetben, javítgatás körbe, túlírt CLAUDE.md, bízz-majd-ellenőrizz, végtelen felderítés, kései korrekció.""",
               lead="A megértés megelőzi a változtatást; a „kész” helyett bizonyíték áll.")
d.kep(s, str(KEP / "munkaciklus.png"), y=1.8, h=3.65)
d.kulcs(s, "Új feladat: /clear · fogy a hely: /compact · rossz irány: Esc, /rewind · kétszer rossz: /clear + jobb prompt · holnap: --resume", y=5.45)
ellenorizd_gyakorold(2, "2 · Munkaciklus", "Kétszer javíttattad ugyanazt a hibát, és még mindig rossz. Mi a legjobb lépés?",
                     ["Egy harmadik, hangsúlyosabb javítási kérés ugyanitt.", "/compact, majd pontosan ugyanaz a javítási kérés.", "/clear, és új prompt, amely beépíti a tanulságokat.", "Váltás automatikus módra, hogy ne kelljen figyelni."],
                     2, "A harmadik javítás csak duzzasztja a sikertelen kísérletekkel teli előzményt.",
                     "„ha erősebben fogalmazok, megérti”.",
                     "egy feladat a munkaciklusban", ["README „Indítás” plan módban", "Ctrl+G, /rewind, /context", "/rename és --resume"],
                     "Figyelj a visszatekerés lépésére: sokan a git restore-t keverik a /rewind-dal.")

# ================================================================= 3
d.szakasz("3", "CLAUDE.md és szabályfájl", "Mi kerüljön az ágens állandó útmutatójába, és mi ne?",
          ["Jó CLAUDE.md-t ír és karbantart", "Útvonalhoz kötött szabályfájlt használ"],
          "Az egység célja: a hallgató jó CLAUDE.md-t írjon, a ritkán kellő tudást szabályfájlba szervezze, és ellenőrizze, mi töltődött be. Mutasd a rossz és a jó változatot egymás mellett.")
s = d.tartalom("3 · CLAUDE.md", "Rövid, konkrét, ellentmondás nélkül", """Mi kerüljön bele: a munka ellenőrzésének parancsai, félrevezető helyek a kódban, a tárolóban nem rögzített döntések, ami már kétszer hibát okozott. Mi ne: ami kiolvasható, a hosszú eljárás (skill), a csak egy mappában érvényes szabály (szabályfájl), a kivétel nélküli szabály (hook, tiltó szabály). Próba: ha törölném, hibázna-e? 200 sor alatt; a nagybetűs FONTOS a mai modelleknél nem segít.
Szintek: szervezeti, felhasználói (~/.claude/CLAUDE.md), projekt (CLAUDE.md), helyi (CLAUDE.local.md, .gitignore); kiegészítik egymást. @útvonal beemelés: rendezettebb, de a költség ugyanaz. Automatikus memória: az ágens saját jegyzete; /memory. /init: kezdő javaslat – a munka nagyrészt törlés. Ellenőrzés: /memory és /context all.
Szabályfájl: .claude/rules/, paths fejléccel csak illeszkedő fájlnál töltődik be; ára, hogy máshol nem látszik.""")
d.kod(s, "CLAUDE.md – a mintaprojekt szerkezete", ["# Rendezvénynaptár", "Projektleírás: @docs/mintaprojekt.md", "", "## Parancsok", "- minden a konténerben (bash)",
                                                 "- ellenőrzés: json.tool, unittest", "## Munkarend", "- terv plan módban; „kész” = kimenet",
                                                 "- átnézés: atnezo; /commit-uzenet", "## Szabályok", "- üzleti szabályt nem találunk ki",
                                                 "- .env: tiltó szabály + hook", "## Buktatók", "- JSON: nincs megjegyzés, záró vessző"], h=3.95, meret=11)
d.oldalkartya(s, "Rossz jelek", ["kiolvasható mappaleírás", "„írj jó kódot”", "FONTOS!!! SOHA…", "lépésenkénti eljárás", "egymásnak ellentmondó sorok", "140 sor régi jegyzet"], h=3.95, meret=12)
ellenorizd_gyakorold(3, "3 · CLAUDE.md", "Egy szabály csak a docs/ mappa fájljainál számít. Hová kerüljön?",
                     ["A CLAUDE.md elejére, nagybetűs figyelmeztetéssel.", "paths fejlécmezős szabályfájlba a .claude/rules/ alatt.", "Egy PreToolUse-hookba, amely minden írásnál lefut.", "A .claude/settings.json engedélylistájába."],
                     1, "Az útvonalhoz kötött szabály csak illeszkedő fájlnál töltődik be.",
                     "minél több szabály a CLAUDE.md-ben, annál pontosabb az ágens.",
                     "CLAUDE.md és szabályfájl", ["/init és összevetés", "átírás négy szakaszra, CLAUDE.local.md", "rules/dokumentacio.md, /memory"],
                     "A hallgatók a /init javaslatát változatlanul hagynák: kérd a 40 sor alatti változatot.")

# ================================================================= 4
d.szakasz("4", "Az első skill", "Hogyan lesz egy ismétlődő eljárásból skill, és honnan tudjuk, hogy jó?",
          ["Skillt ír: leírás, utasítás, szűk jog", "Friss munkamenetben, skillel és nélküle mér"],
          "Az egység célja: a hallgató egy ismétlődő eljárásból skillt készítsen, és mérje. Kösd a 2. modul promptkönyvtárához: a skill a bevált prompt következő lépése.")
s = d.tartalom("4 · Skill", "Felépítés: a leírás dönt", """Felépítés: mappa és benne a SKILL.md; YAML-fejléc (name, description, argument-hint, allowed-tools, disable-model-invocation, context: fork), alatta az utasítások. Hely: .claude/skills/<név>/ a projektben, ~/.claude/skills/ személyesen. Fokozatos betöltés: induláskor csak a név és a leírás kerül a kontextusba, a teljes szöveg meghíváskor; a SKILL.md maradjon 500 sor alatt.
A leírás először azt mondja meg, mit csinál a skill, aztán azt, mikor kell – a felhasználó szavaival. Mellékhatással járó eljárásnál disable-model-invocation: true, hogy csak ember indíthassa. Az allowed-tools engedélyt ad, ezért a legszűkebb lista kell. A !`git diff --staged` sor a valódi változást teszi a modell elé.
Tipikus tévképzet: „minél többet engedek a skillnek, annál jobban dolgozik” – a skill engedélyt is ad, ezért egy idegen skill allowed-tools mezőjét ugyanúgy át kell nézni, mint egy ismeretlen szkriptet.""",
               lead="Egy mappa, egy SKILL.md – a fejléc dönti el, mikor töltődik be.")
d.kod(s, ".claude/skills/commit-uzenet/SKILL.md", ["---", "name: commit-uzenet", "description: Commitüzenetet javasol az", "  előkészített változásokból … Használd,",
                                                  "  ha commitüzenet … kell.", "allowed-tools: Bash(git diff *) Bash(git status)", "---",
                                                  "!`git diff --staged`", "## Formátum", "- típus(hatókör): leírás, max. 72 kar.", "## Ha valami nincs rendben", "- nincs staged változás → állj meg"],
      x=0.95, w=7.4, h=3.95, meret=12)
d.oldalkartya(s, "A fejléc mezői", ["**description**: mit csinál, mikor kell", "**allowed-tools**: a legszűkebb lista", "**disable-model-invocation**: csak ember indítja", "**context: fork**: alágensben fut", "**argument-hint**: súgó a parancshoz"],
              x=8.55, y=1.95, w=3.85, h=3.95, meret=12.5)

s = d.tartalom("4 · Skill", "Kipróbálás: betöltődik-e, és jobb-e vele?", """Mutasd végig az ábrát: a jelből (harmadszor ugyanaz a kérés) SKILL.md lesz; friss munkamenetben előbb azt mérjük, betöltődik-e a megfelelő kérésekre és csak azokra, aztán azt, hogy jobb-e vele az eredmény, mint nélküle. A skill a skillOverrides beállítással ("off") kapcsolható ki az összevetéshez; az új skill a /reload-skills után vagy új munkamenetben jelenik meg.
A hibakeresés két ága: ha a skill nem töltődik be, vagy rossz helyen töltődik be, a leírás a hibás; ha betöltődik, de rossz az eredmény, az utasítás. Kérdezd meg: miért kell friss munkamenet? (Az írás közben felgyűlt kontextus elfedi a hiányokat.) A skillek gépi mérése a 17. modul témája.""",
               lead="Előbb a betöltődést mérjük, aztán az eredményt – skillel és nélküle.")
d.kep(s, str(KEP / "skill-kor.png"), y=1.95, h=3.1)
d.kulcs(s, "Nem tölt be vagy rossz helyen: a leírást javítsd · rossz az eredmény: az utasítást – és mérj újra.", y=5.3)
ellenorizd_gyakorold(4, "4 · Skill", "Miért friss munkamenetben teszteljük az új skillt?",
                     ["Mert a skill csak új munkamenetben válik érvényessé.", "Mert az írás közben felgyűlt kontextus elfedi a hiányokat.", "Mert a régi munkamenetben a modell lassabban válaszol.", "Mert a friss munkamenet kevesebb tokenbe kerül."],
                     1, "A régi munkamenetben a skill akkor is jól működhet, ha a szövege önmagában nem elég.",
                     "„ha egyszer betöltődött, jó is”.",
                     "az első skill", ["commit-uzenet a minta szerint", "5 + 3 kérés, friss munkamenetben", "skillel és nélküle"],
                     "A mérési táblázat a bizonyíték; kérd be.")

# ================================================================= 5
d.szakasz("5", "Alágensek", "Mikor dolgozzon egy mellékfeladaton külön ágens, és hogyan lesz független az átnézés?",
          ["Explore-ral derít fel", "Csak olvasó átnéző alágenst definiál"],
          "Az egység célja: a hallgató a beépített Explore-t felderítésre használja, és saját, csak olvasó átnéző alágenst definiáljon. Hangsúlyozd: az alágens nem okosabb, hanem független és szűk jogú.")
s = d.tartalom("5 · Alágens", "Friss kontextus, szűk eszközkör, önálló feladatleírás", """Az alágens saját kontextusban dolgozik: nem látja az előzményeket és a már olvasott fájlokat, csak a feladatleírást, a saját utasítását és (az Explore és a Plan kivételével) a CLAUDE.md-t; az eredményét adja vissza. Megéri: zajos kimenet (széles keresés, hosszú teszt), szűkebb eszközkör, független átnézés. Nem éri meg: sok oda-vissza, gyors célzott változás; tokenbe kerül, és nem ad okosabb választ.
Saját alágens: .claude/agents/<név>.md; kötelező name és description („használd proaktívan”); tools: Read, Grep, Glob → a Claude Code kényszeríti ki, hogy ne írjon. model: inherit vagy haiku egyszerű munkára. Hívás: magától, név szerint, @agent-név. „Stílust ne jelezz”: a hibát kereső átnéző mindig talál valamit.
Tévképzet: „nézd át, amit megbeszéltünk” – az alágens nem látta.""")
d.kod(s, ".claude/agents/atnezo.md", ["---", "name: atnezo", "description: Független átnéző … Használd", "  proaktívan minden commit előtt …", "tools: Read, Grep, Glob",
                                     "model: inherit", "---", "Független átnéző vagy. A megírás", "menetét nem láttad, és ez így van jól.", "Mérce: CLAUDE.md, docs/alapelvek.md",
                                     "Kimenet: fájl:sor | probléma | súlyosság", "Stílust ne jelezz. Fájlt ne módosíts."], h=3.95, meret=11)
d.oldalkartya(s, "Három út", ["Explore: „alágenssel derítsd fel…”", "név szerint: „az atnezo alágenssel…”", "@agent-atnezo", "", "/tasks: a futó alágensek"], h=3.95, meret=12)
ellenorizd_gyakorold(5, "5 · Alágens", "Miért a tools mezővel tesszük csak olvasóvá az átnézőt, nem a rendszerpromptjával?",
                     ["Mert a rendszerprompt legfeljebb egy sor lehet.", "Mert az eszközkört a Claude Code kényszeríti ki.", "Mert a tools mező gyorsabbá teszi az alágenst.", "Semmi különbség, a kettő egyformán megbízható."],
                     1, "A promptot csak a modell olvassa; egy átnézett szövegbe rejtett utasítás felülírhatja, az eszközkört nem.",
                     "„ha leírom, hogy ne írjon, nem fog írni”.",
                     "független átnéző alágens", ["Explore felderítés", "atnezo.md csak olvasó eszközökkel", "szándékos hiba egy próbaágon"],
                     "A diffet a feladatleírásba kell tenni: az átnéző parancsot sem futtathat.")

# ================================================================= 6
d.szakasz("6", "Hookok", "Hogyan tesszük megkerülhetetlenné, aminek mindig meg kell történnie?",
          ["Hookot ír, bekötöz és tesztel", "Tudja, mit jelent a 0, a 2 és az 1-es kód"],
          "Az egység célja: a hallgató hookkal kényszerítse ki a kivétel nélküli szabályt, és tesztelje JSON-bemenettel. Hangsúlyozd: ízlésbeli kérdés nem kerül hookba.")
s = d.tartalom("6 · Hook", "Esemény, szűrő, kezelő – és a kilépési kód", """Három esemény: PreToolUse (előtte, megakadályozhat), PostToolUse (utána: javít vagy jelez, visszavonni nem tud), Stop (a kör vége: folytatásra kényszeríthet). Szűrő: matcher (Edit|Write|MultiEdit). Kezelő: parancs a .claude/settings.json hooks kulcsában; $CLAUDE_PROJECT_DIR.
Kilépési kód: 0 = nincs kifogás (nem engedély!), 2 = blokkol, ok a stderr, minden más (az 1 is) = nem blokkoló hiba. JSON-döntés: permissionDecision allow/deny/ask/defer; a legszigorúbb nyer, a deny minden módban érvényes.
A mintaprojekt három hookja: titokvedelem.py (deny a .env és .env.* írására, kivéve .example), formazas.py (érvényes JSON-e a beállítás; ruff/Prettier, ha van), kesz.py (a változáshoz tartozó gyors ellenőrzések, stop_hook_active ellen védve). A hook is kód: saját tesztje van (test_hookok.py).""")
d.kod(s, ".claude/settings.json – hooks (részlet)", ['"PreToolUse": [{ "matcher": "Edit|Write|MultiEdit",', '  "hooks": [{ "type": "command",', '    "command": "python3 …/titokvedelem.py" }] }],',
                                                 '"PostToolUse": [{ "matcher": "Edit|Write|MultiEdit",', '  "hooks": [{ … formazas.py }] }],', '"Stop": [{ "hooks": [{ … kesz.py,', '  "timeout": 600 }] }]',
                                                 "", "# kézi próba", "echo '{\"tool_name\":\"Edit\",…\".env\"…}' \\", "  | python3 .claude/hooks/titokvedelem.py"], h=3.95, meret=10.5)
d.oldalkartya(s, "Kilépési kód", ["0: nincs kifogás", "2: blokkol, ok a stderr", "1: NEM blokkol", "", "deny: minden módban", "Stop: stop_hook_active"], h=3.95, meret=12)
ellenorizd_gyakorold(6, "6 · Hook", "Egy PreToolUse-hook 1-es kóddal lép ki. Mi történik?",
                     ["A művelet elmarad, mint egy tiltásnál.", "A művelet folytatódik, csak hibajelzés marad.", "A Claude Code a munkamenettel együtt leáll.", "Az ágens engedélyt kér a felhasználótól."],
                     1, "Az 1-es kód nem blokkoló hiba; tiltásra a 2-es kód vagy a JSON deny döntése való.",
                     "„shellben az 1 a hiba, tehát tilt”.",
                     "három hook", ["megírás és bekötés", "kézi próba bash/PowerShell", "a munkamenetben: .env, hibás JSON"],
                     "A tíz tesztnek zöldnek kell lennie; a hibás JSON-ra a PostToolUse azonnal jelez.")

# ================================================================= 7
d.szakasz("7", "MCP-szerver bekötése", "Hogyan lát rá az ágens egy rendszerre, amelyet a gépen nem ér el?",
          ["Szervert köt be a megfelelő hatókörben", "Jóváhagyja és használja"],
          "Az egység célja: a hallgató egy MCP-szervert a megfelelő hatókörben bekössön, jóváhagyjon és használjon. Saját szervert a 11. modulban írunk.")
s = d.tartalom("7 · MCP", "Kötsd be, ne másold – a megfelelő hatókörben", """Ha a rendszernek van parancssori eszköze (gh), az gyakran elég; ha nincs, MCP-szerver. Távoli: --transport http <név> <url>; helyi: a parancs a -- után. A bekötés a terminálban, munkameneten kívül.
Hatókör: local (alap, ~/.claude.json, csak te, itt), project (.mcp.json, a csapaté, jóváhagyással), user (csak te, mindenhol); a helyi erősebb a projektnél, az a felhasználóinál. A hatókör utólag nem módosítható: törlés, újrafelvétel.
Jóváhagyás: a .mcp.json szervereit a Claude Code csak jóváhagyás után használja; claude mcp reset-project-choices. Titok: ${VAR}. Promptinjektálás: a szerver által hozott külső szöveg adat, nem utasítás. A példa a Claude Code dokumentációs szervere (https://code.claude.com/docs/mcp), bejelentkezés nélkül (2026. decemberi állapot).""")
d.kod(s, "Terminál és .mcp.json", ["claude mcp add --transport http \\", "  claude-code-docs https://code.claude.com/docs/mcp", "claude mcp list", "",
                                  "claude mcp add --scope project --transport http \\", "  claude-code-docs https://code.claude.com/docs/mcp", "",
                                  "{ \"mcpServers\": { \"claude-code-docs\": {", "    \"type\": \"http\",", "    \"url\": \"https://code.claude.com/docs/mcp\" } } }"], h=3.95, meret=11)
d.oldalkartya(s, "Hatókör", ["local: csak te, itt", "project: .mcp.json, csapat", "user: csak te, mindenhol", "", "/mcp: állapot, bejelentkezés"], h=3.95, meret=12)
ellenorizd_gyakorold(7, "7 · MCP", "Egy szerverhez API-token kell. Hogyan kerüljön a .mcp.json-ba?",
                     ["Közvetlenül a headers mezőbe.", "Környezeti változóként: ${VAR}.", "A projekt CLAUDE.md-jébe.", "A szerver nevébe kódolva."],
                     1, "A .mcp.json a tárolóba kerül, ezért titkot nem tartalmazhat.",
                     "„a .mcp.json csak az enyém”.",
                     "MCP-szerver bekötése", ["claude-code-docs helyi hatókörben", "projekt-hatókör, .mcp.json", "jóváhagyás és használat"],
                     "Ha a hálózat nem engedi, a parancsokat és a .mcp.json-t akkor is be lehet mutatni; a Connected állapotot a mintamegoldásból.")

# ================================================================= 8
d.szakasz("8", "A teljes munkarend", "Mi közös, mi személyes – és mikor bővítsünk?",
          ["Összeállítja a projekt munkarendjét", "Jel alapján bővít"],
          "Az egység célja: a hallgató összeállítsa a teljes munkarendet, és tudja, mi kerül a tárolóba, mi marad személyes, és mikor bővítsen.")
s = d.tartalom("8 · Munkarend", "Közös a tárolóban, személyes a helyi fájlokban", """Közös (verziókezelt): CLAUDE.md, .mcp.json, .claude/settings.json, rules/, skills/, agents/, hooks/. Személyes: CLAUDE.local.md, .claude/settings.local.json (a Claude Code kizárja a verziókezelésből), ~/.claude/. Elsőbbség: szervezeti > parancssori > helyi > közös projekt > felhasználói; a listák összeadódnak.
Munkaterület-bizalom: a klónozott tároló tiltó szabályai azonnal, az engedélyei és a hookjai a mappa megbízhatónak jelölése után élnek; az MCP-szervereket külön jóvá kell hagyni.
Jel alapján bővíts: kétszer ugyanaz → CLAUDE.md; harmadszor ugyanaz → skill; másolsz → MCP; elárasztja → alágens; mindig → hook; második tároló → plugin (17. modul). A kikényszerített elemekből maradjon kevés. A könyv fejlesztői készlete (plugin) a munkafolyamat lépéseit adja – a további modulokban kerülnek elő.""")
d.kod(s, "rendezvenynaptar/", ["CLAUDE.md               közös", "CLAUDE.local.md         személyes", ".mcp.json               közös, titok nélkül", ".claude/",
                              "  settings.json         engedélyek, hookok", "  settings.local.json   személyes", "  rules/dokumentacio.md",
                              "  skills/commit-uzenet/", "  agents/atnezo.md", "  hooks/  titokvedelem, formazas,", "          kesz, test_hookok"], h=3.95, meret=11)
d.oldalkartya(s, "Új csapattárs", ["klónoz, megbízhatónak jelöl", "jóváhagyja az MCP-t", "kitölti a .env-et", "", "minden más a tárolóval jön"], h=3.95, meret=12)
ellenorizd_gyakorold(8, "8 · Munkarend", "Melyik fájl NEM kerül a közös tárolóba?",
                     [".claude/settings.json", ".mcp.json", ".claude/settings.local.json", ".claude/agents/atnezo.md"],
                     2, "A helyi beállítási fájl személyes; a Claude Code az első írásakor kizárja a verziókezelésből.",
                     "„ami a .claude mappában van, az mind közös”.",
                     "a teljes munkarend", ["friss klón: mit kér induláskor?", "személyes felülírás, /status", "jeltáblázat"],
                     "Kérd, hogy minden jel egy megtörtént eseményre hivatkozzon.")

# ---------------------------------------------------------------- módszer
s = d.tartalom("Összegzés", "A módszer lépésekben", """Foglald össze a kilenc lépést, és kérdezd meg, melyik elem fogott meg ténylegesen hibát a gyakorlatban. Hangsúlyozd: a munkarend nem egyszeri beállítás – a jelekből nő, és a meglévő elemek is a jelek alapján javulnak.
A kilenc lépés a kézikönyv összefoglalójának sorrendjét követi; a gyakorlatban nem mindet vezetjük be egyszerre.""")
lepesek = [("Ismerd a térképet", "kérés vagy kikényszerítés, hol él, mi a jele"), ("Dolgozz ciklusban", "felderítés, terv, megvalósítás, ellenőrzés, rögzítés"),
           ("Gondozd a munkamenetet", "/clear, /compact, Esc és /rewind, /rename"), ("Rövid CLAUDE.md", "csak ami a kódból nem derül ki"),
           ("Ismétlődő eljárás: skill", "jó leírás, szűk jog, mérés"), ("Független szem", "Explore, csak olvasó átnéző"),
           ("Ami alól nincs kivétel: hook", "a 2-es kód blokkol, teszteld"), ("Köss be, ne másolj", "MCP a megfelelő hatókörben"), ("Bővíts jel alapján", "közös a tárolóba, személyes helyben")]
for i, (c, t) in enumerate(lepesek):
    x = 0.95 + (i % 3) * 3.89; y = 1.55 + (i // 3) * 1.2
    d.doboz(s, x, y, 3.67, 1.05, SZURKE); d.doboz(s, x, y, 0.07, 1.05, KEK)
    d.tb(s, x + 0.2, y + 0.08, 3.4, 0.4, f"{i + 1}. {c}", meret=14, szin=SOTET, betu=RALEWAY, felkover=True)
    d.tb(s, x + 0.2, y + 0.5, 3.4, 0.5, t, meret=12.5)
d.kulcs(s, "Ami mindig kell: CLAUDE.md. Ami néha: skill. Ami soha nem mérlegelhető: hook.", y=5.3)

# ---------------------------------------------------------------- ismétlés
s = d.tartalom("Ismétlés", "Amire ez a modul épít", """Térközös ismétlés a 2. és a 3. modulból. Tedd fel egymás után a kérdéseket, és kérj rövid választ. Kontextus: a hosszú, zajos kontextus rontja a pontosságot – ezért gondozzuk a munkamenetet és szervezzük ki a felderítést. Szervező–végrehajtó minta: egy vezető munkamenet részfeladatokat ad ki, és csak az eredményeket gyűjti – a Claude Code-ban ez az alágens. Engedélyezési mód: egy jóváhagyott, jól körülírt terv megvalósításához a szerkesztések elfogadása vagy az automatikus mód illik, ismeretlen kódhoz a kézi. Tiltó szabály: determinisztikus, minden módban érvényes – a hook ugyanennek a gondolatnak a kiterjesztése.""",
               lead="Négy kérdés a 2. és a 3. modulból.")
d.kartyak(s, [("Kontextus", ["Miért romlik a pontosság egy hosszú, zajos beszélgetésben?"]),
              ("Szervező–végrehajtó", ["Mi a vezető és a végrehajtó dolga? Mi felel meg ennek itt?"]),
              ("Engedélyezési mód", ["Melyik módban folytatnád egy jóváhagyott terv megvalósítását?"]),
              ("Tiltó szabály", ["Miben más egy tiltó szabály, mint egy CLAUDE.md-sor?"])],
          y=1.95, h=2.6, meret=14, szin=[KEK, TURKIZ, NARANCS, SOTET])
d.kulcs(s, "A munkarend a korábbi modulok elveit teszi tartóssá: kontextus, ellenőrzés, kikényszerítés.", y=4.85)

# ---------------------------------------------------------------- gyakorlat
s = d.tartalom("Gyakorlat", "Összegző feladat és napló", f"""Az összegző feladat: a projekt szójegyzéke (docs/szojegyzek.md) a teljes munkarenddel – terv plan módban, kész-kritérium grep-pel, a szabályfájl betöltődése, független átnézés, commitüzenet a skillel, a commit emberi.
Találd meg a hibát: egy exit 1-es, csak a pontos .env névre illeszkedő hook és egy túl tág, mellékhatásos skill Bash-engedéllyel – négy hiba.
Napló: melyik elem fogott meg hibát, és hol javasolt az ágens a dokumentációval ellentétes mezőnevet?
Gyakorlat: {LABOR}
Tartalék, ha az élő bemutató elakad: git diff m04-start m04-kesz""")
d.oldalkartya(s, "Összegző feladat", ["docs/szojegyzek.md", "terv → megvalósítás → átnéző", "→ /commit-uzenet → commit", "", "kész-kritérium: grep, git diff --stat"],
              x=0.95, y=1.6, w=5.6, h=3.7, meret=14)
d.oldalkartya(s, "Találd meg a hibát", ["egy hook és egy skill, négy hibával", "Mi blokkol, mire illeszkedik a minta, mikor töltődik be a skill, és mit enged?", "",
                                       ("4. gyakorlat: Találd meg a hibát", {"link": LABOR + "#sec-labor-04-hiba"}),
                                       ("4. gyakorlat: összegző feladat", {"link": LABOR + "#sec-labor-04-osszegzo"})], x=6.9, y=1.6, w=5.5, h=3.7, meret=14)

# ---------------------------------------------------------------- források
s = d.tartalom("Források", "Források és további olvasnivaló", """A tényeket a 2026. decemberi hivatalos dokumentációból ellenőriztük. A Claude Code gyorsan változik: a mezőneveket és parancsokat mindig az aktuális dokumentációval (vagy a bekötött dokumentációs MCP-szerverrel) vesd össze.""")
d.tb(s, 0.95, 1.6, 11.45, 3.8, ["Claude Code dokumentáció (code.claude.com/docs/en/…):",
                               "    features-overview · best-practices · common-workflows · permission-modes · checkpointing · commands",
                               "    memory · skills · sub-agents · hooks · hooks-guide · mcp · mcp-quickstart · settings · claude-directory · tools-reference",
                               "A 17. modul forrásai: workflows · agent-teams · advisor · scheduled-tasks · plugins",
                               "A könyv fejlesztői készlete: eszkoztar/fejlesztoi-keszlet (github.com/ComplexSystemsIntelligence/vibe-coding)",
                               "A mintaprojekt: github.com/ComplexSystemsIntelligence/rendezvenynaptar · m04-start, m04-kesz"], meret=13)

d.ment(KI / "04-munkarend.pptx")
