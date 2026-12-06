#!/usr/bin/env python3
"""A 3. modul diasora: A Claude Code felületei és a fejlesztői környezet (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LABOR = f"{WEB}/gyakorlat/laborok/03-claude-code.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 3. modul")


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevkep):
    """Egy kérdés a kérdésbankból; a válasz és a magyarázat az előadói jegyzetben."""
    betuk = "ABCD"
    jegyzet = (f"Ellenőrző kérdés. Hagyj időt a gondolkodásra, kérj kézfeltartást vagy szavazást. "
               f"Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevkep}")
    s = d.tartalom(rovat, "Ellenőrizd magad", jegyzet, lead=kerdes)
    d.kartyak(s, [(f"{betuk[i]}", [v]) for i, v in enumerate(valaszok)], y=2.1, h=2.6, meret=14, cimmeret=18,
              szin=[KEK, TURKIZ, NARANCS, SOTET])
    d.kulcs(s, "Döntsd el előbb egyedül, aztán beszéljétek meg párban.", y=5.2)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet)
    d.oldalkartya(s, "A feladat", mit, x=0.95, y=1.6, w=7.2, h=3.6, meret=15)
    d.oldalkartya(s, "Hol találod?", [f"Gyakorlati útmutató, 3. gyakorlat, {n}. feladat", "", LABOR + f"#sec-labor-03-{n}"],
                  x=8.5, y=1.6, w=3.9, h=3.6, meret=12)
    d.kulcs(s, "Az eredményt a feladat „Ezt kell látnod” pontja alapján ellenőrizd.", y=5.5)


# 1 ---------------------------------------------------------------- cím
d.cimdia("A Claude Code felületei\nés a fejlesztői környezet",
         "A vibe codingtól az ágensalapú szoftverfejlesztésig – 3. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""A modul a gyakorlati munka alapja: a Claude Code és felületei, a terminál és a VS Code kezdőknek, az asztali alkalmazás, az engedélyek és a projekt szabályai, a reprodukálható, elszigetelt fejlesztői környezet és a futó alkalmazás felépítése, végül az ágens építőelemeinek térképe (skill, MCP, alágens, hook, ütemezett feladat, plugin és a többi).
Előfeltétel: a hallgatók elvégezték a 0. gyakorlatot (a gép előkészítése), vagy az óra elején, párban elvégzik.
Kézikönyv: {WEB}/kezikonyv/fejezetek/03-claude-code.html
Gyakorlat: {LABOR}""")

# 2 ---------------------------------------------------------------- nyitó eset
s = d.tartalom("Nyitó eset", "Nálam működik", """Meséld el a nyitó esetet: tizenöt hallgató, ugyanaz az útmutató, fél óra múlva öten dolgoznak. Az egyik gépen a parancsot „nem találja” a rendszer, a másikon a program nem éri el az adatbázist, a harmadikon régebbi programnyelv-változat fut, a negyediken az asszisztens „mindent beállított”, de senki nem tudja, mit.
Kérdezd meg: kinek volt már hasonló élménye? Mi lehetett az ok az egyes esetekben? Gyűjts két-három választ, és vezesd át: a rendezett, fájlban leírt környezet és a világos szabályok hozzák a különbséget – erről szól az óra.""",
               lead="Ugyanaz az útmutató, tizenöt gép – és öt működő környezet.")
d.kartyak(s, [("„Nem találja”", ["A parancs telepítve van,", "a terminál mégsem ismeri.", "", "**Ok: PATH, régi ablak.**"]),
              ("„Nem éri el”", ["A program fut, az adatbázis", "is – mégsem találkoznak.", "", "**Ok: hálózat, cím.**"]),
              ("„Mit csinált?”", ["Az asszisztens mindent beállított.", "Hogy mit, nem tudni.", "", "**Ok: nincs szabály.**"])],
          y=1.95, h=3.3, szin=[PIROS, NARANCS, SOTET])
d.kulcs(s, "Nem a tehetség: a rendezett környezet és a világos szabályok hozzák a különbséget.", y=5.5)

# 3 ---------------------------------------------------------------- napirend
s = d.tartalom("Napirend", "Hat egység: olvasd → ellenőrizd → gyakorold", """Az óra hat egységből áll, mindegyik egy tanulási eredményhez tartozik: rövid magyarázat a diákkal, egy ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata. A végén összegzés, ismétlés és az összegző feladat.""")
for i, (a, b) in enumerate([("1", "Egy ágens, több felület"), ("2", "A terminál és a telepítés"), ("3", "A VS Code és az asztali alkalmazás"),
                            ("4", "Engedélyek, szabályok, beállítások"), ("5", "Reprodukálható és elszigetelt környezet"),
                            ("6", "Az ágens építőelemei")]):
    y = 1.55 + i * 0.64
    d.doboz(s, 0.95, y, 6.6, 0.54, SZURKE)
    t = d.tb(s, 1.1, y, 0.8, 0.54, a, anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 1.9, y, 5.6, 0.54, b, anchor=MSO_ANCHOR.MIDDLE, meret=15)
d.oldalkartya(s, "Minden egységben", ["egy cél", "rövid magyarázat", "egy ellenőrző kérdés", "egy gyakorlati feladat", "", "A végén: összegző feladat, napló, fejezetteszt"], x=8.1, y=1.55, w=4.3, h=3.7)

# ================================================================= 1. egység
d.szakasz("1", "Egy ágens, több felület", "Mi a Claude Code, és melyik felülete mire való?",
          ["Megnevezi a felületeket és közös elemeiket", "Feladathoz illő felületet választ"],
          "Az egység célja: a hallgató megnevezze a Claude Code felületeit és közös elemeiket, és megindokolja, melyik feladathoz melyik illik. Kérdezd meg: ki melyik felületet próbálta már?")

s = d.tartalom("1 · Felületek", "Közös mag, különböző ablakok", """A Claude Code a gépen futó keret: a nyelvi modell a szolgáltatónál fut, a keret végrehajtja a modell kéréseit (olvasás, szerkesztés, parancs), és a beállított szabályok szerint engedélyt kér vagy megtagad.
A felületek ugyanazt az ágenst, ugyanazt a CLAUDE.md-t és ugyanazokat a felhasználói beállításokat (~/.claude/settings.json) használják. A felhős munkamenet a GitHub-távtároló ágát klónozza, ezért a helyi változtatásokat előbb fel kell tölteni.
Használathoz fizetős csomag (Pro, Max, Ultra, Team, Enterprise) vagy Console-fiók kell (2026. decemberi állapot).
Tipikus tévképzet: „a VS Code-os Claude okosabb, mint a terminálos” – ugyanaz a modell és ugyanaz az ágens.""",
               lead="Egy ágens – a felület csak az ablak.")
d.kep(s, str(KEP / "feluletek.png"), y=1.9, h=2.6)
d.tablazat(s, ["Felület", "Mikor?"], [["Terminál", "automatizálás, szerver"], ["VS Code-bővítmény", "napi fejlesztés"],
                                      ["Asztali alkalmazás", "terminál nélkül, párhuzamosan"], ["Felhő", "hosszabb, jól körülírt feladat"]],
           y=4.6, oszlop=[3.4, 8.05], meret=12, sormag=0.3)

ellenorzo("1 · Felületek", "A felhős munkamenet a tegnapi kódot látja. Mi a legvalószínűbb ok?",
          ["A felhő mindig egy nappal késik.", "A helyi változtatások még nincsenek feltöltve a távtárolóba.", "A felhős munkamenet nem használ verziókezelést.", "A CLAUDE.md hibás."],
          1, "A felhős munkamenet a GitHub-távtároló ágát klónozza, nem a helyi másolatot.",
          "a felhő „látja” a saját gépemet.")

gyakorolj(1, "ugyanaz a feladat két felületen", ["Egy kis szkript és teszt a terminálban, majd ugyanez a VS Code-ban, kézi módban.", "", "Töltsd ki a táblázatot: mit láttál, hány beavatkozás kellett, mire használnád."],
          "Párban is végezhető: az egyik hallgató a terminálban, a másik a VS Code-ban dolgozik, és a végén összevetik a táblázatot. Figyelj: a git restore előtt mindig git status.")

# ================================================================= 2. egység
d.szakasz("2", "A terminál és a telepítés", "Hogyan tájékozódunk a terminálban, és hogyan lesz működő Claude Code?",
          ["Mappát vált, futó programot leállít", "Telepít, ellenőriz, bejelentkezik"],
          "Az egység célja: a hallgató terminálban tájékozódjon, és telepítse, ellenőrizze, használatba vegye a Claude Code-ot. Kezdőknél ez a legnagyobb akadály: menj lassan, mutasd élőben.")

s = d.tartalom("2 · Terminál", "A terminál öt fogalma", """Élő bemutató: nyiss terminált, pwd, ls, cd api, cd .., majd indíts egy kiszolgálót (make api), nyiss második terminált, és állítsd le az elsőt Ctrl+C-vel.
A PATH-ot hangsúlyozd: a telepítés utáni „command not found” ritkán jelenti, hogy a telepítés nem sikerült – a régi terminálablak nem tud az új mappáról.
bash és PowerShell: a VALTOZO=ertek parancs alak PowerShellben nem működik; ott előbb $env:VALTOZO="ertek", utána a parancs. A konténerben mindig bash fut.""",
               lead="Munkakönyvtár, útvonal, cd, Ctrl+C, több terminál.")
d.tablazat(s, ["Mit szeretnél?", "bash, zsh", "PowerShell"], [
    ["hol vagyok?", "pwd", "pwd"], ["mi van itt?", "ls", "ls, dir"], ["belépés, feljebb", "cd api · cd ..", "cd api · cd .."],
    ["fájl tartalma", "cat README.md", "Get-Content README.md"], ["futó program leállítása", "Ctrl+C", "Ctrl+C"],
    ["változó egy parancsra", "X=1 parancs", "$env:X=\"1\"; parancs"]], y=1.95, oszlop=[3.6, 3.9, 3.95], meret=13, sormag=0.48)
d.kulcs(s, "„Nem található” telepítés után? Előbb új terminál – a PATH induláskor töltődik be.", y=5.5)

s = d.tartalom("2 · Telepítés", "Telepítés, ellenőrzés, első indítás", """Rendszerkövetelmény: macOS 13+, Windows 10 1809+, Ubuntu 20.04+, Debian 10+, Alpine 3.19+; legalább 4 GB memória. A natív telepítő a háttérben frissül; a Homebrew és a WinGet alapértelmezés szerint nem. Windows-on a Git for Windows ajánlott a Bash-eszközhöz (2026. decemberi állapot).
A fejlesztői konténerben nem kell telepíteni: a konténer tartalmazza a Claude Code-ot és a VS Code-bővítményt.
A / parancs az üzenet elején áll; a teljes lista a gyakorlati útmutató Parancs- és fájlpuska függelékében.""")
d.kod(s, "Terminál", ["# macOS, Linux, WSL", "curl -fsSL https://claude.ai/install.sh | bash", "", "# Windows PowerShell", "irm https://claude.ai/install.ps1 | iex", "",
                       "# ellenőrzés új terminálablakban", "claude --version", "claude doctor", "", "# első indítás: bejelentkezés a böngészőben", "claude", "/status   /help   /exit"],
      h=3.9, meret=12)
d.oldalkartya(s, "A siker jelei", ["verziószám", "a doctor nem jelez hibát", "a /status a jó fiókot mutatja", "", "Konténerben: már telepítve"], h=3.9)

ellenorzo("2 · Terminál", "Telepítés után a terminál azt írja: „command not found: claude”. Mi az első teendő?",
          ["A gép újratelepítése.", "Újratelepítés sudo-val.", "Új terminálablak nyitása.", "A CLAUDE.md módosítása."],
          2, "A parancsértelmező a PATH-t induláskor olvassa be; ha az új ablak sem segít, a telepítő által kiírt mappát kell a PATH-hoz adni.",
          "a hiba azt jelenti, hogy a telepítés nem sikerült; a sudo pedig jogosultsági gondokat okoz.")

gyakorolj(2, "terminál és ellenőrzés", ["Járd be a projektet (pwd, ls, cd).", "API az első terminálban, curl a másodikban, majd Ctrl+C.", "claude --version, claude doctor, /status, /help."],
          "Figyelj azokra, akik először használnak terminált: a két terminál egyidejű használata sokaknak új. Bővítés Windows-osoknak: ugyanez PowerShellben.")

# ================================================================= 3. egység
d.szakasz("3", "A VS Code és az asztali alkalmazás", "Hogyan dolgozunk a két grafikus felületen?",
          ["Eligazodik a VS Code felületén", "Kipróbálja az asztali alkalmazás Code fülét"],
          "Az egység célja: a hallgató kezdőként használja a VS Code-ot és az asztali alkalmazást, és a Claude Code-dal ezekben dolgozzon. Élő bemutató ajánlott a VS Code-ban.")

s = d.tartalom("3 · VS Code", "A VS Code részei és a Claude-panel", """Mutasd meg élőben: tevékenységsáv, fájlkezelő, szerkesztő, panel (terminál, Portok), állapotsor (a bal alsó sarok mutatja, hogy konténerben vagyunk-e). Parancspaletta: Ctrl+Shift+P, macOS-en Cmd+Shift+P – innen indul a Reopen in Container.
A Claude-panel: szikra ikon a szerkesztő eszköztárán, vagy „Claude Code” az állapotsorban. Kézi módban kétoszlopos összevetés; @fájl#sorok hivatkozás (Alt+K / Option+K); @terminal:név.
A bővítmény nem adja a claude parancsot a terminálnak – a konténer viszont mindkettőt tartalmazza.""",
               lead="Mappa, fájlkezelő, terminál, Portok, parancspaletta, Claude-panel.")
d.kartyak(s, [("Felület", ["**Tevékenységsáv**: nézetek", "**Fájlkezelő**: a projekt", "**Panel**: terminál, Portok", "**Állapotsor**: konténer?"]),
              ("Parancsok", ["**Parancspaletta**", "Ctrl+Shift+P / Cmd+Shift+P", "", "Reopen in Container"]),
              ("Claude-panel", ["Kézi mód: összevetés", "**@fájl#5-10**", "**@terminal:név**", "Plan: terv dokumentumként"])],
          y=1.95, h=3.3, szin=[KEK, TURKIZ, NARANCS])
d.kulcs(s, "A Portok nézet mutatja, melyik konténerbeli port melyik helyi címen érhető el.", y=5.5)

s = d.tartalom("3 · Asztali alkalmazás", "Beszélgetés, Cowork, Code", """Az asztali alkalmazás (macOS, Windows, Linux béta) három része: beszélgetés (mint a böngészős Claude), Cowork (ágensmunka terminál nélkül, a hozzá kapcsolt mappákban – irodai munkára), Code (a Claude Code grafikus felülettel, külön telepítés nélkül).
A Code fülön: környezet (helyi, felhő, SSH, WSL), projektmappa, modell; kézi módban összevetés gombokkal; + New: párhuzamos munkamenetek, akár elszigetelt másolatban (ehhez Git kell); előnézet: a fejlesztői kiszolgáló a beépített böngészőpanelen.
Mire elég önmagában? Kis, egymappás projekthez igen; a mintaprojekthez (adatbázis, Python, Node.js) a fejlesztői konténer kell.""")
d.kartyak(s, [("Beszélgetés", ["Csevegés, mint a böngészőben.", "", "Az 1–2. gyakorlathoz elég."]),
              ("Cowork", ["Ágensmunka terminál nélkül,", "a kapcsolt mappákban.", "", "Irodai, dokumentummunka."]),
              ("Code", ["Claude Code grafikusan.", "Mappa, összevetés, párhuzamos", "munkamenetek, előnézet.", "**Mellé: Git.**"])],
          y=1.5, h=3.6, szin=[SOTET, TURKIZ, KEK])
d.kulcs(s, "Kis projekthez önmagában is elég; a mintaprojekthez konténer kell.", y=5.4)

ellenorzo("3 · VS Code", "Mire való a VS Code Portok nézete a fejlesztői konténerrel?",
          ["A konténer újraépítésére.", "Megmutatja, melyik konténerbeli port melyik helyi címen érhető el.", "A Git-ágak kezelésére.", "Az engedélyezési mód váltására."],
          1, "A szerkesztő a konténerben figyelő portokat a saját gépre továbbítja; foglalt helyi port esetén másik számot választ.",
          "a konténerben futó program automatikusan elérhető a hálózatról, például a telefonról is.")

gyakorolj(3, "VS Code és asztali alkalmazás", ["Azonosítsd a felület részeit.", "API és felület futtatása, Portok nézet, böngésző.", "Kérdés kijelölt sorokról a Claude-panelben."],
          "Akinek van ideje, a bővítő feladatban az asztali alkalmazás előnézetét és a párhuzamos munkameneteket is kipróbálja.")

# ================================================================= 4. egység
d.szakasz("4", "Engedélyek, szabályok, beállítások", "Mennyi önállóságot kap az ágens, és hol rögzítjük a szabályokat?",
          ["Engedélyezési módot választ, plan módban kezd", "Rövid CLAUDE.md-t és tiltó szabályt ír"],
          "Az egység célja: a hallgató megválassza az engedélyezési módot, elkészítse az első CLAUDE.md-t, és tiltó szabállyal rögzítse, amit az ágens soha nem tehet meg.")

s = d.tartalom("4 · Módok", "Az engedélyezési módok", """A mód szabja meg, mit tehet az ágens kérdés nélkül. Váltás: Shift+Tab (terminál), a beviteli mező alja (VS Code, asztali alkalmazás). A 2.1.283-as és újabb változatok automatikus módban indulnak (2026. decemberi állapot); kezdőként és ismeretlen kódon a kézi mód ajánlott.
Plan mód: olvas, tervez, a forrást nem módosítja a jóváhagyás előtt – az első munkamenet így induljon.
A tiltó szabály minden módban érvényes, az ellenőrzés nélküliben is; a projekt beállításai nem kapcsolhatják be az automatikus vagy az ellenőrzés nélküli kezdő módot.""",
               lead="Az emberi kontrolltól az önállóságig – a tiltó szabály mindig érvényes.")
d.kep(s, str(KEP / "engedely-modok.png"), y=1.9, h=3.5)
d.kulcs(s, "Ismeretlen projekt: plan módban kezdj, és olvasd, amit az ágens csinál.", y=5.55)

s = d.tartalom("4 · Szabályok", "CLAUDE.md, beállítások, tiltó szabály, hook", """A CLAUDE.md minden munkamenet elején betöltődik: csak azt írjuk bele, amit az ágens a kódból nem tud kiolvasni. A /init javaslatát mindig vágjuk rövidre; próba minden sorra: hibázna-e nélküle?
Nem determinisztikus utasítás (prompt, CLAUDE.md): a modell dönt róla. Determinisztikus (tiltó szabály, hook, központi beállítás): a Claude Code mindig végrehajtja. Ami nem lehet kivétel, az tiltó szabály vagy hook.
Mi hagyja el a gépet? A promptok és a válaszok – benne minden, amit az ágens beolvas. Egyéni csomagnál a felhasználó beállításán múlik, felhasználhatók-e a beszélgetések modelltanításra; üzleti feltételek mellett a Claude Code-ba küldött kódot erre nem használják fel (2026. decemberi állapot). Titok soha nem kerül a munkamenetbe.""")
d.kod(s, ".claude/settings.json", ['{', '  "permissions": {', '    "allow": ["Bash(uv run pytest *)",', '              "Bash(make *)"],',
                                   '    "deny":  ["Read(./.env)",', '              "Read(./.env.*)",', '              "Bash(git push --force *)"]', '  }', '}'], h=3.6, meret=13)
d.oldalkartya(s, "Hol él?", ["~/.claude/settings.json – te, mindenhol", ".claude/settings.json – a csapat", ".claude/settings.local.json – te, itt", "központi – a szervezet"], h=3.6, meret=13)
d.kulcs(s, "A CLAUDE.md tanács; a tiltó szabály és a hook kikényszerít.", y=5.75)

ellenorzo("4 · Szabályok", "Hová kerüljön a „soha ne olvasd a .env fájlt” szabály?",
          ["A CLAUDE.md-be.", "Tiltó szabályként a .claude/settings.json-ba.", "A README-be.", "Egy kódkommentbe."],
          1, "Ami nem lehet kivétel, az determinisztikus utasítás: tiltó szabály vagy hook; a CLAUDE.md csak kérés.",
          "„ha leírom a CLAUDE.md-be, az ágens biztosan betartja”.")

gyakorolj(4, "plan mód, CLAUDE.md és tiltó szabály", ["Feltérképezés plan módban.", "/init, majd a javaslat rövidre vágása (40 sor alatt).", "A .env olvasásának kérése: mit tesz a tiltó szabály?"],
          "Figyelj a visszaállításra a feladat végén. Beszéljétek meg: miért nem lehet a promptban adott engedéllyel megkerülni a tiltást?")

# ================================================================= 5. egység
d.szakasz("5", "Reprodukálható és elszigetelt környezet", "Hogyan lesz a környezet mindenkinél azonos, és hogyan működik a program?",
          ["Fejlesztői konténerben és sandboxszal dolgozik", "Elmagyarázza a program részeit és indítását"],
          "Az egység célja: a hallgató reprodukálható és elszigetelt környezetet használjon, és elmagyarázza, milyen részekből áll és hogyan indul egy futó webalkalmazás.")

s = d.tartalom("5 · Környezet", "Fejlesztői konténer és sandbox", """Fejlesztői konténer: a projektben fájllal leírt környezet; a szerkesztő a gazdagépen, az eszközök és a Claude Code a konténerben futnak, a projekt csatolt mappa. A bejelentkezés névvel ellátott kötetben és CLAUDE_CONFIG_DIR-rel marad meg az újraépítés után. A gazdagép titkait nem csatoljuk.
Sandbox: operációsrendszer-szintű határ a parancsok körül (macOS: Seatbelt, Linux és WSL 2: bubblewrap; natív Windows-on nincs). Írás a munkakönyvtárba, hálózat csak engedélyezett tartományokra; a beépített fájleszközökre és a hookokra nem vonatkozik.
A mintaprojektben az adatbázis és a levélfogó a konténerrel közös hálózati névtérben fut, ezért a konténerből a localhost:5432 az adatbázis.""",
               lead="Szerkesztő a gépen, ágens és eszközök a konténerben – és a parancsok körül egy határ.")
d.kep(s, str(KEP / "devcontainer.png"), y=1.9, h=2.9)
d.tablazat(s, ["Réteg", "Mit véd?"], [["Engedélyek, tiltó szabály", "a Claude Code eszközeit"], ["Sandbox", "a parancsok írását és hálózatát"],
                                       ["Fejlesztői konténer", "a gazdagépet egészében"]], y=4.85, oszlop=[3.6, 7.85], meret=12, sormag=0.3)

s = d.tartalom("5 · A program", "Hogyan működik a programod?", """Járd végig az ábrát balról jobbra: böngésző → felület (5173) → API (8000) → adatbázis (5432). A munkás a kimenő sorból olvas, és a levélfogónak (1025) küld; a leveleket a 8025-ös porton olvassuk. A Prometheus (9090) csak az üzemeltetés kipróbálásához kell.
Indítási sorrend: adatbázis → függőségek → migráció → próbaadatok → API; külön terminálban a felület. A korábbi lépés hiánya egy későbbi hibaüzenetben jelentkezik („nem éri el az adatbázist”, „hiányzó tábla”).
Kérdezd meg: ha a felület betölt, de minden kérés hibát ad, hol kezdenéd a keresést?""",
               lead="Öt rész, öt port, egy sorrend.")
d.kep(s, str(KEP / "program-futasa.png"), y=1.85, h=3.55)
d.kulcs(s, "Hibakeresés a lánc mentén: böngésző → felület → API → adatbázis.", y=5.55)

ellenorzo("5 · Környezet", "A fejlesztői konténerből a localhost:5432 nem éri el a gazdagép Dockerében, külön hálózaton futó adatbázist. Mi az ok?",
          ["A PostgreSQL nem támogatja a konténereket.", "A jelszó hibás.", "A konténerben a localhost magát a konténert jelenti.", "A VS Code blokkolja a portot."],
          2, "Megoldás: közös hálózati névtér (a fejlesztői konténer a Compose-projekt része) vagy a gazdagép címe (host.docker.internal). Rossz jelszónál hitelesítési hibát kapnánk, nem elutasított kapcsolatot.",
          "a localhost mindig a saját laptopomat jelenti.")

gyakorolj(5, "saját fejlesztői konténer és a program térképe", ["Fejlesztői konténer a kiinduló állapothoz, plan módban.", "Összevetés a mintamegoldással: miben más a hálózati megoldás?", "A program térképe: részek, portok, sorrend."],
          "A konténer első építése több percig tart: indítsák el korán, és közben rajzolják a program térképét. Tartalék, ha az élő bemutató elakad: git diff m03-start m03-kesz -- .devcontainer compose.yaml, illetve git show main:.devcontainer/devcontainer.json.")

# ================================================================= 6. egység
d.szakasz("6", "Az ágens építőelemei", "Melyik építőelem milyen gondot old meg, és hol él?",
          ["Megnevezi az építőelemeket és a helyüket", "Helyzethez illő építőelemet választ"],
          "Az egység célja: a hallgató megnevezze a Claude Code építőelemeit, megmondja, melyik milyen gondot old meg és hol él a projektben, és egy helyzethez kiválassza a megfelelőt. Ez áttekintés: a részletes kidolgozás és a gyakorlás a 16. modulban következik. Kérdezd meg: ki írt már valaha ugyanazt a promptot harmadszor?")

s = d.tartalom("6 · Térkép", "Ki dönt, és hol dolgozik az elem?", """A térkép két kérdésre épül. Ki dönt? A felső sávban a modell (kérés: CLAUDE.md, skill, eszközök, alágens, agent team, advisor, MCP-szerver), az alsóban egy szabály, szkript vagy az időzítés (kikényszerítés: tiltó szabály, hook, /loop, dynamic workflow, ütemezett feladat). Hol dolgozik? A fő beszélgetés kontextusában, külön kontextusban (másik ágens vagy modell), vagy a munkameneten kívül (külső rendszer, időzítés). A plugin mindezt egy telepíthető csomagba fogja, a marketplace pedig a pluginok katalógusa.
Kösd vissza a 4. egységhez: a nem determinisztikus és a determinisztikus utasítás különbsége itt is az első szempont. A dokumentáció szerint a CLAUDE.md-be vagy skillbe írt „soha ne szerkeszd a .env-et” kérés, nem garancia; ami alól nincs kivétel, az hookba való.
Az eszközök (Read, Edit, Bash, WebFetch, Agent, Skill…) a többi elem alapja: a modell kéri őket, a Claude Code az engedélyek ellenőrzése után hajtja végre (2026. decemberi állapot).""",
               lead="Felülről lefelé nő a garancia, balról jobbra a távolság a fő beszélgetéstől.")
d.kep(s, str(KEP / "cc-epitoelemek.png"), y=1.75, h=3.8)
d.kulcs(s, "A CLAUDE.md és a skill kérés; a hook és a tiltó szabály kikényszerítés.", y=5.6)

s = d.tartalom("6 · Melyiket mikor?", "A jel dönt, nem a lista", """Az építőelemeket a jelük alapján vezetjük be, nem egyszerre: a dokumentáció azt javasolja, hogy a CLAUDE.md-vel kezdjünk, és a többit csak akkor vegyük fel, amikor a jele megjelenik. A sok építőelem nem ingyenes: mindegyik foglal valamennyit a kontextusból, és egy elmosódott leírású skill rossz helyen is betöltődhet.
Kérdezd meg a táblázat előtt: ha valamit harmadszor másolsz be, mi legyen belőle? Ha valaminek minden alkalommal meg kell történnie? Csak utána mutasd a táblázatot.
Szervezés: a 2. modul szervező–végrehajtó mintája háromféle formában jelenik meg – alágensek (a fő munkamenet dönt lépésenként), agent team (vezető és önálló társak közös feladatlistával; kísérleti, lényegesen több tokent használ), dynamic workflow (a Claude által írt szkript vezényel akár több száz alágenst). Az advisor egy erősebb modell tanácsa a döntési pontokon (kísérleti). Ütemezés: /loop a nyitott munkamenetben; ütemezett feladat a felhőben vagy az asztali alkalmazásban (2026. decemberi állapot).
Tipikus tévképzet: „minél több építőelem, annál jobb ágens”.""",
               lead="Minden építőelemnek van egy jele, amely mutatja, hogy szükség van rá.")
d.tablazat(s, ["Építőelem", "A jel: mikor válaszd?", "Hol él?"], [
    ["skill", "harmadszor gépeled be ugyanazt az eljárást", ".claude/skills/<név>/SKILL.md"],
    ["MCP-szerver", "adatot másolsz egy rendszerből, amelyet az ágens nem lát", ".mcp.json"],
    ["alágens", "egy mellékfeladat elárasztaná a beszélgetést", ".claude/agents/<név>.md"],
    ["dynamic workflow", "a munka kinő néhány alágensből", ".claude/workflows/"],
    ["hook", "valaminek minden alkalommal meg kell történnie", "hooks a .claude/settings.json-ban"],
    ["ütemezett feladat", "a munkának nélküled, időre kell lefutnia", "felhő vagy asztali alkalmazás"],
    ["plugin", "egy második tárolónak is ugyanez kell", ".claude-plugin/plugin.json"]],
    y=1.95, oszlop=[2.6, 5.0, 3.85], meret=12, sormag=0.44)
d.kulcs(s, "Kezdd a CLAUDE.md-vel; a többit akkor vedd fel, amikor a jele megjelenik.", y=5.6)

ellenorzo("6 · Építőelemek", "Hetente többször ugyanazt a négylépéses ellenőrzési eljárást gépeled be az ágensnek. Melyik építőelem való erre?",
          ["Hook, amely minden fájlírás előtt lefut.", "Skill, amelyet a modell betölt, vagy te indítasz.", "MCP-szerver egy külső rendszerhez.", "Plugin, egyetlen skillhez is."],
          1, "Az ismétlődő eljárás skillbe való: csak a neve és a leírása foglal helyet a kontextusban, a teljes szöveg használatkor töltődik be. Pluginra csak akkor van szükség, ha több tárolónak kell ugyanaz.",
          "minden ismétlődő dolog hook – pedig a hook eseményre fut, nem kérésre, és nem gondolkodik.")

gyakorolj(6, "a projekt építőelemeinek felderítése", ["A .claude/ mappa és a .mcp.json átnézése.", "/memory, /skills, /hooks, /mcp a munkamenetben.", "Besorolás: ki dönt, hol dolgozik? Négy helyzet, négy építőelem."],
          "A feladat a fő ágon fut. Figyelj: a /agents a mai változatokban csak emlékeztetőt ír ki, az alágenseket a .claude/agents/ mappában kell megnézni. Ha a Claude Code jóváhagyást kér a projekt MCP-szerveréhez, beszéljétek meg, mit indítana, mielőtt engedélyezitek.")

# ---------------------------------------------------------------- módszer
s = d.tartalom("Összegzés", "A módszer lépésekben", """Foglald össze a nyolc lépést, és kérdezd meg, melyik volt új, melyik meglepő. A hatodik és a hetedik lépés köti össze a fejezetet a későbbi modulokkal: minden további gyakorlat ebben a környezetben fut; a nyolcadik előre mutat a 16. modulra, ahol az építőelemeket magunk készítjük el.
Ismétlés a 2. modulból (térközös ismétlés), röviden kérdezz rá: mi a kontextusablak, és miért kell kezelni (/context, /compact, /clear)? Miért kell ellenőrizhető kimenetet kérni? Miért adat és nem utasítás egy beolvasott fájl vagy weboldal tartalma (promptinjektálás)?""")
d.folyam(s, [("1 Felület", "a feladathoz"), ("2 Terminál", "mappa, Ctrl+C, PATH"), ("3 Ellenőrzés", "doctor, /status"), ("4 Plan mód", "előbb olvasni"),
             ("5 Szabályok", "tiltó szabály, hook"), ("6 Konténer", "azonos, elszigetelt"), ("7 Program", "részek, portok, sorrend"),
             ("8 Bővítés", "jel alapján")],
         y=1.8, h_fej=0.7, h_test=2.4, meret=11)
d.kulcs(s, "A felület ízlés kérdése; a reprodukálható környezet és a szabályok nem.", y=5.4)

# ---------------------------------------------------------------- gyakorlat
s = d.tartalom("Gyakorlat", "Összegző feladat és napló", f"""Az összegző feladat: egyoldalas „Első nap a projektben” útmutató egy új csapattársnak – út, indítási sorrend, a siker jelei, a három leggyakoribb hiba, felületválasztás, és amit az ágens nem tehet meg. Az ágens nézze át a projekt fájljai alapján; a javításokról a hallgató dönt.
Napló: mit kértem, hol tévedett az ágens, mit csinálnék másképp; és: hol akadtam el a környezettel?
Gyakorlat: {LABOR}
Előtte: 0. gyakorlat – {WEB}/gyakorlat/laborok/00-elokeszites.html""")
d.oldalkartya(s, "Összegző feladat", ["„Első nap a projektben”", "egy oldal, saját tapasztalatból", "átnézés az ágenssel, fájlhivatkozással", "", "Találd meg a hibát: a konténerből nem érhető el az adatbázis"],
              x=0.95, y=1.6, w=5.6, h=3.7, meret=14)
d.oldalkartya(s, "Ha elakadsz", ["Gyakorlati útmutató:", "Ha elakadsz függelék", "", "Parancs- és fájlpuska függelék"], x=6.9, y=1.6, w=5.5, h=3.7, meret=14)

# ---------------------------------------------------------------- források
s = d.tartalom("Források", "Források és további olvasnivaló", """A tényeket a 2026. decemberi hivatalos dokumentációkból ellenőriztük. A Claude Code gyorsan változik: a parancsokat és beállításokat mindig az aktuális dokumentációval vesd össze; a telepített változat parancsait a /help mutatja.""")
d.tb(s, 0.95, 1.6, 11.45, 3.8, ["Claude Code dokumentáció (code.claude.com/docs): setup, terminal-guide, commands, vs-code, desktop, desktop-quickstart,",
                               "    permission-modes, sandboxing, devcontainer, data-usage; features-overview, tools-reference, skills, mcp,",
                               "    sub-agents, agent-teams, workflows, advisor, hooks, scheduled-tasks, routines, desktop-scheduled-tasks, plugins",
                               "Claude súgó: Get started with Claude Cowork (support.claude.com)",
                               "Visual Studio Code: User Interface; Developing inside a Container; Dev Containers Tips and Tricks; Developing in WSL",
                               "Docker: Install Docker Desktop on Windows / on Mac; WSL 2 backend",
                               "Microsoft: How to install Linux on Windows with WSL; about_Execution_Policies",
                               "Git: Install for Windows / for macOS (git-scm.com) · Expo CLI (docs.expo.dev)",
                               "Development Container Specification (containers.dev)"], meret=13)

d.ment(KI / "03-claude-code.pptx")
