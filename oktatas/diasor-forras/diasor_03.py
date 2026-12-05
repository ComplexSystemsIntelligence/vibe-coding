#!/usr/bin/env python3
"""A 3. modul diasora: A Claude Code felületei és a fejlesztői környezet."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 3. modul")

d.cimdia("A Claude Code felületei\nés a fejlesztői környezet",
         "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 3. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"""A modul a gyakorlati munka alapja: telepítés, felületek, VS Code-bővítmény, fejlesztői konténer, engedélyezési módok és projektbeállítások.
Kézikönyv: {WEB}/kezikonyv/fejezetek/03-claude-code.html
Gyakorlat: {WEB}/gyakorlat/laborok/03-claude-code.html""")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz a kézikönyv fejezete szerint; a gyakorlatban a mintaprojekt fejlesztői környezetét építjük fel.")
for i, (a, b) in enumerate([("01", "Egy ágens, több felület"), ("02", "Telepítés és az első munkamenet"), ("03", "Claude Code a VS Code-ban"),
                            ("04", "Fejlesztői környezet és konténer"), ("05", "Engedélyezési módok és beállítások"), ("Zárás", "Futó eset, módszer, gyakorlat")]):
    y = 1.5 + i * 0.66
    d.doboz(s, 0.87, y, 6.37, 0.52, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.52, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.52, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["telepíti és ellenőrzi a Claude Code-ot", "a feladathoz választ felületet", "fejlesztői konténerben dolgozik", "tudatosan állítja be a módokat és a projektszabályokat"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Három kolléga, egy ágens", """Három kolléga ugyanazzal az ágenssel dolgozik: terminálban, VS Code-ban és a felhőben (telefonról indítva). A különbség a felületben – és a környezet rendezettségében: eltérő Python-verzió, és az egyik gépen az ágens közvetlenül a gazdagépen futtat parancsokat.
Kérdés a teremnek: melyik zavar jobban a csapatmunkában – a felületek különbsége vagy a környezeteké?""",
               lead="Ugyanaz az ágens – de nem ugyanaz a munkakörnyezet.")
d.kartyak(s, [("Terminál", ["Gyors, minden parancs elérhető.", "", "**A változtatásokat csak a git diffben látja.**"]),
              ("VS Code", ["Kétoszlopos diff, kijelölés mint kontextus.", "", "**De a gépén Python 3.10 fut.**"]),
              ("Felhő", ["Telefonról indított feladat, kész pull request.", "", "**A tegnapi ágat klónozta.**"])], y=1.95, h=3.35, szin=[KEK, TURKIZ, NARANCS])
d.kulcs(s, "A felület ízlés kérdése; a reprodukálható környezet és a szabályok nem.", y=5.5)

d.szakasz("01", "Egy ágens, több felület", "Hol érhető el a Claude Code, és melyik felület mire való?",
          ["Felsorolja a felületeket és közös elemeiket", "A feladathoz illő felületet választ", "Ismeri a felhős munkamenet működését"],
          "Szakasznyitó. Kérdezd meg: ki melyik felületet használja ma, és miért?")

s = d.tartalom("01 · Felületek", "Közös mag, különböző felületek", """A Claude Code ugyanaz az ágens minden felületen: modellek, eszközök, CLAUDE.md, skillek, pluginok. A felhasználói beállítások a ~/.claude/settings.json-ban élnek, ez a terminálra és a VS Code-bővítményre egyaránt vonatkozik (Claude Code dokumentáció, VS Code-oldal).
A felhős munkamenet szaggatott nyíllal: a GitHub-tárolót klónozza, ágat ad vissza.""", lead="Egy ágens: modellek, eszközök, CLAUDE.md, skillek, pluginok – a felület csak az ablak.")
d.kep(s, str(KEP / "feluletek.png"), y=1.9, h=3.6)
d.kulcs(s, "A beállítások közösek: ami a terminálban működik, a VS Code-ban is úgy viselkedik.", y=5.6)

s = d.tartalom("01 · Felületek", "Melyik felület mire való?", """A táblázat a kézikönyv 3.1. táblázata. Kiegészítés: a VS Code-bővítmény a parancsok egy részét támogatja, a terminál mindet. Az asztali alkalmazás munkamenetenként saját git worktree-ben dolgozhat, és beépített böngészőpanelen ellenőrzi a felületet. A felhős munkamenet a gép kikapcsolása után is fut, és a csomag keretébe számít.""")
d.tablazat(s, ["Felület", "Erőssége", "Mikor válasszuk?"], [
    ["Terminál (CLI)", "minden parancs; szkriptelhető; claude -p", "automatizálás, CI, szerver"],
    ["VS Code-bővítmény", "oldalsáv, kétoszlopos diff, @-hivatkozás sortartománnyal", "napi fejlesztés a kód mellett"],
    ["JetBrains-bővítmény", "integráció az IntelliJ-családdal", "aki ezt használja"],
    ["Asztali alkalmazás", "párhuzamos munkamenetek, worktree, böngészős előnézet", "több feladat egyszerre"],
    ["Felhő (web, mobil)", "a gép kikapcsolása után is fut; ágat, PR-t ad vissza", "hosszabb, jól specifikált feladat"]],
    y=1.5, oszlop=[2.6, 5.0, 3.85], meret=12.5, sormag=0.66)
d.kulcs(s, "Visual Studio (IDE)? A terminálos Claude Code a beépített terminálban fut.", y=5.6)

s = d.tartalom("01 · Felületek", "A felhős munkamenet: amit tudni kell", """A felhős munkamenet az Anthropic infrastruktúráján fut, a laptop lezárása után is dolgozik, és a csomag felhasználási keretébe számít; a GitHub-kapcsolat a Claude GitHub App-pal vagy a /web-setup paranccsal jön létre.
A felhő a távtároló ágát klónozza, nem a helyi másolatot – a helyi commitokat előbb fel kell tölteni.
claude --cloud "feladat" új felhős munkamenetet indít a tárolóhoz; claude --teleport a felhős munkamenetet behozza a terminálba.""")
d.kartyak(s, [("Hol fut?", ["Felhős VM-ben; a gép kikapcsolása után is.", "", "A csomag felhasználási keretébe számít."]),
              ("Mit lát?", ["A **GitHub-távtároló ágát**, nem a helyi másolatot.", "", "Előbb: git push."]),
              ("Mit ad vissza?", ["Ágat, pull requestet.", "", "**claude --teleport**: folytatás a terminálban."])], y=1.5, h=3.6)
d.kulcs(s, "Felhőbe jól specifikált feladat kerül – a SPEC.md-vel együtt.", y=5.4)

d.szakasz("02", "Telepítés és az első munkamenet", "Hogyan jutunk el a telepítéstől az első, semmit nem módosító munkamenetig?",
          ["Telepíti és ellenőrzi a Claude Code-ot", "Plan módban feltérképez egy projektet", "Rövid, hasznos CLAUDE.md-t készít"], "Szakasznyitó.")

s = d.tartalom("02 · Telepítés", "Telepítés és ellenőrzés", """Rendszerkövetelmény: macOS 13+, Windows 10 1809+, Ubuntu 20.04+, Debian 10+, Alpine 3.19+; legalább 4 GB memória. A natív telepítő a háttérben frissül; a Homebrew és a WinGet nem.
Csomag: Pro, Max, Ultra, Team, Enterprise vagy Console-fiók; az ingyenes claude.ai-csomag nem tartalmazza a Claude Code-ot.
Windows: a Git for Windows ajánlott, így a Bash-eszköz is használható.""")
d.kod(s, "Terminál", ["# macOS, Linux, WSL", "curl -fsSL https://claude.ai/install.sh | bash", "", "# Windows PowerShell", "irm https://claude.ai/install.ps1 | iex", "",
                       "# más utak (nem frissülnek maguktól)", "brew install --cask claude-code", "winget install Anthropic.ClaudeCode", "",
                       "# ellenőrzés új ablakban", "claude --version", "claude doctor        # munkamenet nélkül", "", "# első indítás: bejelentkezés a böngészőben", "claude"], h=4.4, meret=12)
d.oldalkartya(s, "Ellenőrző lista", ["claude --version verziót ír", "claude doctor nem jelez hibát", "a /status a jó fiókot mutatja", "VS Code: bővítmény telepítve", "terminálban is van claude"], h=4.4)

s = d.tartalom("02 · Telepítés", "Az első munkamenet: előbb olvasni", """A plan módban az ágens olvas és tervez, de a forrásfájlokat a terv jóváhagyása előtt nem módosítja.
Utána /init: a kódbázisból CLAUDE.md-javaslat – ezt rövidre kell vágni, mert minden sora minden feladatnál figyelmet köt le (Best practices).""")
d.kod(s, "Mintaprompt · ismeretlen projekt", ["[plan mód]", "Térképezd fel ezt a projektet: mi a célja,", "milyen fő részekből áll, hogyan kell", "elindítani és tesztelni?", "",
                                              "Fájlhivatkozásokkal válaszolj, és jelöld,", "amit nem tudtál a kódból megállapítani.", "Ne módosíts semmit."], h=3.6, meret=13)
d.oldalkartya(s, "Utána: /init", ["javaslat a kódbázisból", "vágd rövidre: parancsok, eltérő konvenciók, buktatók", "ami a kódból kiolvasható, az nem kell", "cél: néhány tucat sor"], h=3.6)
d.kulcs(s, "Első munkamenet: megérteni, nem módosítani.", y=5.75)

d.szakasz("03", "Claude Code a VS Code-ban", "Hogyan teszi a szerkesztő átláthatóbbá az ágens munkáját?",
          ["Telepíti és elhelyezi a bővítményt", "Diffben fogadja el vagy utasítja el a változtatást", "Pontos kontextust ad @-hivatkozással és kijelöléssel"], "Szakasznyitó. Élő bemutató ajánlott.")

s = d.tartalom("03 · VS Code", "A bővítmény alapjai", """Név: Claude Code (anthropic.claude-code), legalább VS Code 1.94; Visual Studio Marketplace és Open VSX; VS Code-ból származtatott szerkesztőkben (Cursor, Kiro) is működik.
Saját beépített Claude Code-példány: a terminálban a claude parancs csak külön telepítéssel érhető el. Közös előzmények: claude --resume a terminálban folytatja a bővítményben kezdett munkát.""")
d.kartyak(s, [("Telepítés", ["Extensions nézet:", "**Claude Code** (anthropic.claude-code)", "VS Code 1.94+", "Marketplace vagy Open VSX"]),
              ("Elhelyezés", ["Másodlagos vagy elsődleges oldalsáv, vagy a szerkesztőterület.", "", "Megnyitás: szikra ikon, parancspaletta, állapotsor."]),
              ("Kapcsolat a CLI-vel", ["Saját példány: **nem** ad claude parancsot a terminálnak.", "", "Közös előzmények: **claude --resume**."])], y=1.5, h=3.6)
d.kulcs(s, "Bővítmény és terminál: két ablak ugyanarra a munkára – mindkettőt érdemes telepíteni.", y=5.4)

s = d.tartalom("03 · VS Code", "Napi fogások a bővítményben", """Módok a beviteli mező alján: Auto, Manual, Plan, Accept edits. Manual módban kétoszlopos diff elfogadás/elutasítás gombbal.
Plan módban a terv Markdown-dokumentumként nyílik meg, soron belüli megjegyzésekkel – ez a SPEC/PLAN jóváhagyás természetes felülete.
@-hivatkozás: fájl, mappa, sortartomány (@fajl.ts#5-10), @terminal:név. A kijelölés és a megnyitott fájl automatikusan a kontextus része.
Több beszélgetés külön lapon; üzenetnél elágaztatás vagy a kód visszaállítása.""")
d.tablazat(s, ["Fogás", "Mire jó?"], [
    ["Mód a beviteli mezőben", "Manual: minden szerkesztés kétoszlopos diffben, elfogadás/elutasítás"],
    ["Terv mint dokumentum", "Plan módban Markdown, soron belüli megjegyzésekkel a megvalósítás előtt"],
    ["@fajl.py#20-45", "pontosan az a sortartomány kerül a kontextusba"],
    ["@terminal:név", "egy terminál kimenete a kérésben (pl. hibaüzenet)"],
    ["Kijelölés", "a kijelölt kód automatikusan a kérés része"],
    ["Elágaztatás, visszaállítás", "egy korábbi pontra vissza a kóddal együtt"]], y=1.45, oszlop=[3.4, 8.05], meret=13, sormag=0.6)
d.kulcs(s, "A pontos kontextus fél siker: sortartomány, kijelölés, terminálkimenet – találgatás helyett.", y=5.85)

s = d.tartalom("03 · VS Code", "Gyakori buktató: két Claude Code a gépen", """„A bővítmény működik, de a terminálban nincs claude.” – a bővítmény nem telepíti a terminálos parancsot.
Fordítva: terminálból indított munkamenet nem látszik a szerkesztőben – a /ide parancs köti össze, ha a bővítmény telepítve van.""",
               lead="„A bővítmény működik, de a terminálban a claude parancs nem található.”")
d.kartyak(s, [("Tünet 1", ["Terminál: **command not found: claude**", "", "Ok: a bővítmény saját példányt használ.", "Megoldás: natív telepítő."]),
              ("Tünet 2", ["A terminálos munkamenet diffjei nem jelennek meg a VS Code-ban.", "", "Megoldás: **/ide** (telepített bővítménnyel)."]),
              ("Megelőzés", ["Mindkettő telepítve, ugyanaz a fiók.", "", "Ellenőrzés: **/status** mindkét felületen."])], y=1.95, h=3.35, szin=[PIROS, PIROS, ZOLD])
d.kulcs(s, "Két ablak, egy ágens – ha mindkettő telepítve van.", y=5.5)

d.szakasz("04", "Fejlesztői környezet és konténer", "Hogyan lesz a környezet mindenkinél azonos, és hogyan szigeteljük el az ágenst?",
          ["Megnevezi a mintaprojekt eszközeit", "Fejlesztői konténerben dolgozik", "Ismeri a konténer védelmének határait"], "Szakasznyitó.")

s = d.tartalom("04 · Környezet", "A fejlesztői konténer felépítése", """Dev container: nyílt specifikáció szerint leírt, verziókezelt környezet. A szerkesztő a gazdagépen, a terminál, a nyelvi szerverek és az eszközök a konténerben futnak; a projekt csatolt mappa.
Ha a Claude Code a konténerben fut, a parancsai is ott futnak.
A ~/.claude névvel ellátott kötetben: a bejelentkezés újraépítés után is megmarad. A gazdagép titkait nem csatoljuk.""", lead="Szerkesztő a gépen, ágens és eszközök a konténerben, projekt a kettő között.")
d.kep(s, str(KEP / "devcontainer.png"), y=1.9, h=3.6)
d.kulcs(s, "Egy kattintás a működő környezetig: „Reopen in Container”.", y=5.6)

s = d.tartalom("04 · Környezet", "A mintaprojekt devcontainer.json-ja", """A Claude Code hivatalos Dev Container Feature-je: ghcr.io/anthropics/devcontainer-features/claude-code:1.0. VS Code-ban a bővítményt is hozzáadja.
A kötet + CLAUDE_CONFIG_DIR: újraépítéskor a konténer saját mappája elvész – vele a bejelentkezés is. A ${devcontainerId} projektenként külön kötetet ad.""")
d.kod(s, ".devcontainer/devcontainer.json (részlet)", ['{', '  "image": "mcr.microsoft.com/devcontainers/python:3.12",', '  "features": {', '    "ghcr.io/devcontainers/features/node:1": {"version": "22"},',
      '    "ghcr.io/devcontainers/features/github-cli:1": {},', '    "ghcr.io/anthropics/devcontainer-features/', '        claude-code:1.0": {}', '  },', '  "mounts": ["source=claude-code-config-${devcontainerId},',
      '     target=/home/vscode/.claude,type=volume"],', '  "containerEnv": {"CLAUDE_CONFIG_DIR": "/home/vscode/.claude"},', '  "remoteUser": "vscode"', '}'], h=4.4, meret=11)
d.oldalkartya(s, "Mit ad?", ["Python 3.12, Node.js 22, gh, Claude Code", "nem root felhasználó", "bejelentkezés újraépítés után is", "PostgreSQL: compose.yaml", "mindenkinél ugyanaz"], h=4.4)

s = d.tartalom("04 · Környezet", "A konténer nem varázspajzs", """A dokumentáció figyelmeztetése: ha jóváhagyások nélkül (--dangerously-skip-permissions) fut az ágens, a konténer nem akadályozza meg, hogy egy rosszindulatú projekt kiszivárogtassa mindazt, ami a konténerben elérhető – a Claude Code hitelesítő adatait is.
Ezért: megbízható tároló, gazdagép-titkok nélkül, és kérdés nélküli futásnál kimenő forgalom korlátozása (a referenciakonténer init-firewall.sh szkriptje mutat erre példát).""")
d.kartyak(s, [("Mit véd?", ["A parancsok a konténerben futnak, nem a gazdagépen.", "", "Azonos környezet mindenkinél."]),
              ("Mit nem véd?", ["A csatolt projektmappát az ágens módosíthatja.", "", "A konténerben elérhető titkok kiszivároghatnak."]),
              ("Mit tegyünk?", ["Csak megbízható tároló.", "**~/.ssh és felhős kulcsok nélkül.**", "Kérdés nélküli futásnál: kimenő forgalom korlátozása."])], y=1.5, h=3.6, szin=[ZOLD, PIROS, KEK])
d.kulcs(s, "Elszigetelés + legkisebb jogosultság + kontrollált hálózat – a három együtt.", y=5.4)

d.szakasz("05", "Engedélyezési módok és beállítások", "Mennyi önállóságot kap az ágens, és hol rögzítjük ezt a projektben?",
          ["Kiválasztja a feladathoz illő engedélyezési módot", "Megkülönbözteti a determinisztikus és a nem determinisztikus utasítást", "Projektszintű engedély- és tiltólistát készít"], "Szakasznyitó.")

s = d.tartalom("05 · Beállítások", "Hat engedélyezési mód", """plan · default (Manual) · acceptEdits · auto · dontAsk · bypassPermissions. Terminál: Shift+Tab; VS Code: a beviteli mező alján. A friss változatok a terminálban és a VS Code-ban auto módban indulnak, ha elérhető.
Tiltó szabály minden módban érvényes, a bypassban is; az engedélylistának a bypassban nincs hatása.""", lead="A tiltó szabályok minden módban érvényesek.")
d.kep(s, str(KEP / "engedely-modok.png"), y=1.9, h=3.4)
d.kulcs(s, "Ismeretlen kód: plan · napi munka: auto vagy manual · bypass: csak elszigetelt konténerben.", y=5.5)

s = d.tartalom("05 · Beállítások", "Mit tilt az automatikus mód osztályozója?", """A dokumentáció listájából a fejlesztésben legfontosabbak. Engedélyezett alapból: munkakönyvtár fájlműveletei, függőségek telepítése zárolt manifesztből, csak olvasó HTTP-kérések, feltöltés a tároló bármely ágára (kivéve telepítési jellegű ágak, pl. production, gh-pages).""")
d.kartyak(s, [("Tiltva alapból", ["letöltött kód futtatása (curl | bash)", "éles telepítés és migráció", "force push, git reset --hard, git clean -fd", "biztonsági tesztek kikommentelése vagy törlése", "titkok nyilvános tárolóba"]),
              ("Engedélyezve alapból", ["fájlműveletek a munkakönyvtárban", "függőségek a zárolt manifesztből", "csak olvasó HTTP-kérések", "feltöltés a tároló ágaira (nem telepítési ágra)"])],
          y=1.5, h=3.75, szin=[PIROS, ZOLD], meret=14)
d.kulcs(s, "Az osztályozó a drámai hibákat fogja meg; a projekt saját szabályait nekünk kell megadni.", y=5.45)

s = d.tartalom("05 · Beállítások", "Kérés vagy kikényszerítés?", """Best practices: nem determinisztikus utasítás (prompt, CLAUDE.md, skill) – a modell dönt róla; determinisztikus (hook, tiltó szabály, központi beállítás) – a Claude Code mindig végrehajtja.
Tipp a dokumentációból: ha egy CLAUDE.md-sort egyre hangsúlyosabban írsz, és az ágens mégis kihagyja, az a sor hookba vagy szabályba való.""")
d.kartyak(s, [("Nem determinisztikus", ["prompt, CLAUDE.md, skill", "", "**A modell olvassa, és dönt.**", "Rugalmas, a helyzethez igazodik."]),
              ("Determinisztikus", ["hook, tiltó szabály, központi beállítás", "", "**A Claude Code mindig végrehajtja.**", "Kivétel nélkül."])],
          y=1.5, h=3.4, szin=[TURKIZ, SOTET], meret=14.5)
d.kulcs(s, "Ami nem lehet kivétel (titok, fő ág, éles adat), az tiltó szabály vagy hook – nem CLAUDE.md-sor.", y=5.15)

s = d.tartalom("05 · Beállítások", "Hol élnek a beállítások?", """Felhasználói, projekt, helyi és központi szint. Két meglepő részlet: a projekt beállításaiban megadott auto vagy bypassPermissions kezdő módot a Claude Code figyelmen kívül hagyja (egy letöltött tároló nem kapcsolhatja ki a jóváhagyásokat); a tiltó szabályok minden módban érvényesek.""")
d.tablazat(s, ["Szint", "Fájl", "Kire vonatkozik?"], [
    ["Felhasználói", "~/.claude/settings.json", "rád, minden projektben (terminál és VS Code közös)"],
    ["Projekt", ".claude/settings.json – verziókezelt", "mindenkire a tárolóban"],
    ["Helyi", ".claude/settings.local.json – nem verziókezelt", "rád, csak ebben a tárolóban"],
    ["Központi", "szervezeti szinten terjesztett", "mindenkire, felülírhatatlanul (17. modul)"]], y=1.5, oszlop=[2.2, 4.8, 4.45], meret=13, sormag=0.7)
d.kulcs(s, "A projekt szabályai a tárolóban élnek – mindenkire ugyanúgy érvényesek.", y=5.2)

s = d.tartalom("05 · Beállítások", "A mintaprojekt közös szabályai", """Az engedélylista a gyakori, biztonságos parancsokat engedi kérdés nélkül; a tiltólista a titkokat és a fő ágra történő közvetlen feltöltést zárja ki, minden módban.""")
d.kod(s, ".claude/settings.json", ['{', '  "permissions": {', '    "allow": [', '      "Bash(uv run pytest *)", "Bash(pnpm test *)",', '      "Bash(make *)", "Bash(git diff *)"', '    ],',
      '    "deny": [', '      "Read(./.env)", "Read(./.env.*)",', '      "Bash(git push --force *)",', '      "Bash(git push origin main)"', '    ]', '  }', '}'], h=4.4, meret=12.5)
d.oldalkartya(s, "Próbáld ki!", ["Kérd: „olvasd be a .env-et”", "A tiltás a promptban adott engedéllyel sem kerülhető meg", "A titok nem kerül a kontextusba"], h=4.4)

s = d.tartalom("Futó eset", "Rendezvénynaptár: egy kattintás a működő környezetig", f"""A mintaprojekt m03-kesz állapota: .devcontainer/devcontainer.json, compose.yaml (PostgreSQL 17), .env.example, .gitignore, .claude/settings.json, rövid CLAUDE.md.
Siker mércéje: egy új kolléga a klónozástól ellenőrizhető lépésekben jut el a működő állapotig.
Tároló: https://github.com/ComplexSystemsIntelligence/rendezvenynaptar (címkék: m03-start, m03-kesz)""")
d.folyam(s, [("Klónozás", "git clone …\ngit switch -c sajat-03 m03-start"), ("Konténer", "VS Code:\nReopen in Container"), ("Ellenőrzés", "claude doctor · uv · pnpm · gh"),
             ("Adatbázis", "docker compose up -d\ndocker compose ps"), ("Szabályok", "CLAUDE.md rövid;\nsettings.json allow/deny")], h_test=1.9, meret=13)
d.kulcs(s, "Mindenkinél ugyanaz a verzió, ugyanaz a szabály – és az ágens a konténerben dolgozik.", y=5.0)

s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Felület", "a feladathoz: VS Code, terminál, asztali, felhő"), ("2 Telepítés", "natív telepítő, --version, doctor"), ("3 Olvasva kezdeni", "plan mód; /init, rövidre vágva"),
       ("4 Konténer", "dev container, kötet, titkok nélkül"), ("5 Szabályok", "settings.json: allow/deny; hook"), ("6 Mód", "plan · auto/manual · bypass csak elszigetelve")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.2, meret=13)
d.folyam(s, lep[3:], y=3.5, h_fej=0.62, h_test=1.2, meret=13, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Reprodukálható környezet + projektben rögzített szabályok = kontrollált ágensmunka.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások:
1. A bővítmény saját példányt használ, és nem ad claude parancsot a terminálnak.
2. Nem determinisztikus: a modell dönt; determinisztikus: a Claude Code mindig végrehajtja. A .env tiltása tiltó szabály.
3. Parancsok a konténerben; azonos környezet. Nem véd: a csatolt mappa módosítható, a konténerben lévő titkok kiszivároghatnak.
4. Egy letöltött tároló nem kapcsolhatja ki a felhasználó helyett a jóváhagyásokat.
5. A felhő a távtároló ágát klónozza; a helyi commitokat fel kell tölteni.""")
d.oldalkartya(s, "Gondold végig", ["Miért nem elég csak a VS Code-bővítmény, ha a terminálban is dolgoznál?", "Hova kerül a „soha ne olvasd a .env-et” szabály, és miért?",
              "Mit véd meg és mit nem a fejlesztői konténer?", "Miért hagyja figyelmen kívül a Claude Code a projektben megadott bypass módot?", "A felhős munkamenet a tegnapi kódot látja. Miért?"],
              x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/03.html", y=5.8)

s = d.tartalom("Zárás", "A 3. gyakorlat: környezet és első munka", f"""Gyakorlat: {WEB}/gyakorlat/laborok/03-claude-code.html""", lead="Négy feladat a telepítéstől a közös szabályokig.")
d.kartyak(s, [("1 Telepítés", ["natív telepítő, --version, doctor; VS Code + Dev Containers; /status"]),
              ("2 Konténer", ["m03-start; devcontainer.json az ágenssel; Reopen in Container; újraépítési próba"]),
              ("3 Két felület", ["ugyanaz a feladat terminálban és VS Code-ban; tapasztalati táblázat"]),
              ("4 Szabályok", ["/init → rövid CLAUDE.md; settings.json allow/deny; a .env-tiltás próbája"])], y=1.95, h=2.7, meret=13.5)
d.kulcs(s, "Leadandó: működő konténer, rövid CLAUDE.md, közös settings.json, kitöltött összevető táblázat.", y=4.95)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Anthropic (2026): Use Claude Code in VS Code. code.claude.com/docs/en/vs-code",
     "Anthropic (2026): Advanced setup. code.claude.com/docs/en/setup", "Anthropic (2026): Permission modes. code.claude.com/docs/en/permission-modes",
     "Anthropic (2026): Development containers. code.claude.com/docs/en/devcontainer", "Anthropic (2026): Claude Code Desktop. code.claude.com/docs/en/desktop",
     "Anthropic (2026): Use Claude Code in the cloud. code.claude.com/docs/en/claude-code-on-the-web", "Anthropic (2026): Best practices for Claude Code. code.claude.com/docs/en/best-practices",
     "Development Containers Specification. containers.dev", "Mintaprojekt: github.com/ComplexSystemsIntelligence/rendezvenynaptar (m03-start, m03-kesz)"], meret=13, ter=5)

d.ment(KI / "03-claude-code.pptx")
print("kész:", len(d.prs.slides), "dia")
