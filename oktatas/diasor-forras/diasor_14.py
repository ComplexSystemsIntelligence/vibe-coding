#!/usr/bin/env python3
"""A 14. modul diasora: CI/CD és automatizálás."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 14. modul")

d.cimdia("CI/CD és automatizálás", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 14. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/14-cicd.html\nGyakorlat: {WEB}/gyakorlat/laborok/14-cicd.html\nMintamegoldás: rendezvenynaptar, m14-start → m14-kesz; 1. pull request; ADR-0007.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár CI-kaput, konténerképeket, tájékoztató Claude-átnézést és kiadási folyamatot kap.")
for i, (a, b) in enumerate([("01", "Alapfogalmak"), ("02", "GitHub Actions"), ("03", "Konténerek"), ("04", "Az ágens a folyamatban"), ("05", "Kiadás")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["megkülönbözteti a CI-t, a szállítást és a telepítést", "biztonságos munkafolyamatot ír", "többlépcsős képet épít", "az ágenst tanácsadóként köti be", "kiadást és visszaállítást tervez"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Minden zöld volt – helyben", """A 12. modul végén: 213 backend-, 35 felületi teszt, 3 végponttól végpontig tartó út és egy Stop-hook. Az első CI-futások három hibát találtak: nem létező akcióváltozat; a Vitest a Playwright-tesztet is futtatta; és a „kész” hook a 12. modul óta csendben semmit sem ellenőrzött.""",
               lead="A helyi ellenőrzés megkerülhető: kikapcsolható, rosszul olvasható, egy gépen, egy beállítással fut.")
d.nagyszamok(s, [("3", "hiba az első CI-futásokban", "mindhárom helyben is jelen volt"), ("2", "közülük rosszul olvasott kimenet", "utolsó sor, szűrt kimenet"), ("≈ 2¼ perc", "egy teljes CI-futás", "backend, felület, E2E, képek")], y=2.2, h=2.8)
d.kulcs(s, "A CI ugyanazt futtatja, semleges környezetben – és nem lehet szűrve olvasni.", y=5.3)

d.szakasz("01", "Alapfogalmak", "Mit jelent a CI, a szállítás, a telepítés – és mi a kapu?",
          ["Megkülönbözteti a három fogalmat", "Ismeri a négy szállítási mutatót", "A kaput determinisztikus ellenőrzésként érti"], "Szakasznyitó.")

s = d.tartalom("01 · Fogalmak", "Integráció, szállítás, telepítés", """CI (Fowler): gyakori, legalább napi egyesítés a fő ággal, mindegyik után automatikus építés és teszt. Folyamatos szállítás (Humble, Farley): mindig kiadható állapot, telepítési folyamattal. Folyamatos telepítés: emberi lépés nélkül élesbe. A rendezvénynaptár az első kettőt automatizálja.""")
d.tablazat(s, ["Mutató (Forsgren, Humble, Kim)", "Ágenssel"], [["telepítések gyakorisága", "könnyen javul"], ["változás átfutási ideje", "könnyen javul"], ["hibás változások aránya", "romolhat, ha a kapu nem tart"], ["helyreállítás ideje", "romolhat, ha nincs visszaállítási terv"]], y=2.7, oszlop=[6.0, 5.45], meret=13, sormag=0.55)
d.kulcs(s, "Kapu: csak teljesült feltétellel lehet áthaladni – determinisztikus ellenőrzés, nem modellvélemény.", y=5.5)

d.szakasz("02", "GitHub Actions", "Hogyan lesz a munkafolyamat gyors, megismételhető és biztonságos?",
          ["Szolgáltatáskonténerrel valódi adatbázist használ", "Függő feladatokkal és gyorsítótárral gyorsít", "A legszűkebb jogosultságot adja"], "Szakasznyitó.")

s = d.tartalom("02 · Munkafolyamat", "A rendezvénynaptár CI/CD-folyamata", """Munkafolyamat → feladat → lépés. Backend és felület párhuzamosan; a végponttól végpontig tartó teszt és a képek csak utánuk (needs). Szolgáltatáskonténer: postgres:17 a feladat mellett. Gyorsítótár a zárolt függőséglistából; mátrix a két képre; egy ágon egy futás.""")
d.kep(s, str(KEP / "ci-folyamat.png"), y=1.85, h=3.75)
d.kulcs(s, "A Claude-átnézés tájékoztató ág – a kapu a tesztekből és az emberi jóváhagyásból áll.", y=5.75)

s = d.tartalom("02 · Biztonság", "Idegen kód a tároló hitelesítő adataival", """A munkafolyamat akciókat, függőségeket és a pull request kódját futtatja – a tároló tokenjével. Három szabály: legszűkebb GITHUB_TOKEN feladatonként; pull_request_target nincs (a fogadó tároló jogaival és titkaival fut); rögzített akcióváltozat, frissítés Dependabottal, ugyanazon a kapun át.""")
d.kod(s, "ellenorzes.yml (részlet)", ["permissions:", "  contents: read          # alapból csak olvasás", "jobs:", "  kepek:", "    permissions:", "      contents: read", "      packages: write     # csak itt, csak a main ágon", "    needs: [backend, frontend]"], h=3.4, meret=13)
d.oldalkartya(s, "OWASP figyelmeztetés", ["MI-asszisztens titkokkal vagy írási joggal", "+ bárki elindíthatja", "= titokszivárgás, jogosulatlan művelet"], h=3.4)

s = d.tartalom("02 · Futó eset", "Amit az első CI-futások találtak", """1. setup-uv@v10 – ilyen címke nincs; a változatot a kiadási oldalról kell ellenőrizni. 2. A Vitest a web/e2e/*.spec.ts-t is begyűjtötte: helyben is bukott, de „Tests 35 passed” látszott, a „Test Files 1 failed” nem. 3. A „kész” hook: egy noqa-megjegyzés elnyelte az argumentumokat; a hook kivétellel állt le – ez nem blokkoló hiba, így csendben semmit sem ellenőrzött.""",
               lead="Mindhárom helyben is ott volt – a CI azért kell, mert a helyi kimenetet valaki olvassa, és rosszul is olvashatja.")
d.kod(s, "A harmadik hiba", ['ki = subprocess.run(  # noqa: S603', '    ["git", "status", "--porcelain"],  # noqa: S607 cwd=GYOKER,', '        # capture_output=True, text=True, check=False', ')', 'ki.stdout.splitlines()  # → AttributeError: None'], y=2.3, h=2.6, meret=12.5)
d.oldalkartya(s, "Tanulság", ["bizonyítékot kérj – a saját szemednek is", "teljes kimenet, nem szűrt", "a hook is kód, és a tesztjét el kell olvasni"], y=2.3, h=2.6)

d.szakasz("03", "Konténerek", "Hogyan fut ugyanaz a kép fejlesztőnél, CI-ban és élesben?",
          ["Többlépcsős, nem root képet épít", "A migrációt külön lépésként kezeli", "A változatokat egy helyen rögzíti"], "Szakasznyitó.")

s = d.tartalom("03 · Képek", "Két kép, többlépcsős építéssel", """API: uv-lépcső (előbb a függőségek, aztán a kód – rétegenkénti gyorsítótár), futtató lépcső nem root felhasználóval, HEALTHCHECK, ENV=eles alapérték. Felület: Vite-építés, jogosultság nélküli nginx; az /api/ az API-hoz megy – egy eredet, működő süti. Titok nincs a képben; a migráció külön parancs.""")
d.kartyak(s, [("Migráció külön", ["több példány indulhat egyszerre", "egyszer, ellenőrzötten fusson", "", "**docker compose run --rm api alembic upgrade head**"]),
              ("Változatok egy helyen", ["api/.python-version: 3.12", "package.json packageManager: pnpm 10.28", "", "**Fejlesztői konténer, CI, kép ugyanazt olvassa.**"]),
              ("Compose", ["--profile teljes", "API, munkás, felület, adatbázis, levélfogó", "", "**Ugyanaz a kép, mint a CI-ban.**"])], y=2.55, h=2.8, szin=[KEK, NARANCS, ZOLD], meret=12.5)

d.szakasz("04", "Az ágens a folyamatban", "Mit tehet egy MI-ágens a CI-ban – és mit nem?",
          ["Nem interaktív módban futtatja a Claude Code-ot", "Tájékoztató átnézést állít be olvasási joggal", "Megnevezi, mi marad emberi döntés"], "Szakasznyitó.")

s = d.tartalom("04 · Ágens", "claude -p és a Claude Code GitHub Action", """claude -p: egy feladat, kiírt eredmény; --output-format json metaadatokkal; --json-schema sémához kötött kimenettel. GitHub Action (claude-code-action@v1): prompt és claude_args; eseményre vagy @claude említésre indul. A rendezvénynaptárban: átnézés SPEC, biztonság és CLAUDE.md szerint, stílus nélkül, egy összefoglaló megjegyzésben.""")
d.tablazat(s, ["Az ágens a folyamatban…", "Szabad?"], [["átnéz és megjegyzést ír", "igen, tájékoztatóként"], ["hibát magyaráz a CI-naplóból", "igen"], ["kiadási jegyzetet javasol", "igen, ember nézi át"],
    ["jóváhagy, összefésül", "nem"], ["küszöböt csökkent, ellenőrzést kikapcsol", "nem"], ["címkéz, kiad, élesbe telepít", "nem"]], y=2.6, oszlop=[7.0, 4.45], meret=12.5, sormag=0.46)

s = d.tartalom("04 · Miért nem kapu?", "A Claude-átnézés tanácsol, nem dönt", """Felelősség: az összefésülés és a kiadás döntés, emberi felelősséggel. Biztonság: a pull request szövegét és kódját bárki írhatja, és ez a modell bemenete; ezért az átnéző csak olvas és megjegyzést ír, titkot a saját kulcsán kívül nem lát, pull_request eseményre indul. Kulcs nélkül kimarad – a kapu nem változik.""")
d.kod(s, "claude-atnezes.yml (részlet)", ["permissions:", "  contents: read", "  pull-requests: write", "…", "claude_args: |", "  --max-turns 12", '  --allowedTools "Read,Grep,Glob,', '    Bash(git diff:*),Bash(gh pr comment:*)"'], h=3.4, meret=12.5)
d.oldalkartya(s, "Mintaprompt: bukó CI", ["idézd a döntő sort", "reprodukáld helyben, teljes kimenettel", "környezet vagy kód?", "ellenőrzést ne vegyél ki, küszöböt ne csökkents"], h=3.4)

d.szakasz("05", "Kiadás", "Hogyan lesz egy állapotból megnevezett, visszavonható kiadás?",
          ["Szemantikus verziót választ", "Kiadási jegyzetet nézet át", "Visszaállítást tervez bővítő migrációkkal"], "Szakasznyitó.")

s = d.tartalom("05 · Kiadás", "Verzió, jegyzet, visszaállítás", """Szemantikus verzió: FŐ nem visszafelé kompatibilis API-változásnál (a szerződés, pl. 0.5.0), MELLÉK új funkciónál, JAVÍTÁS hibánál. A modulcímkék (m14-kesz) oktatási állapotok. A kiadást ember hozza létre; a kiadas.yml csak képeket és követelmény–teszt táblát csatol.""")
d.folyam(s, [("1 Zöld main", "szerződésverzió rendben"), ("2 Jegyzet", "release-notes skill, ember nézi át"), ("3 Kiadás (ember)", "GitHub Release vX.Y.Z"), ("4 Telepítés", "migráció, aztán képek (15. modul)")], y=2.4, h_fej=0.62, h_test=1.3, meret=12.5)
d.kulcs(s, "Visszaállítás: előző képek; a migráció bővítő legyen – a 0006-os visszafelé adatot veszít.", y=4.8)

s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Kapu a CI", "zöld + emberi jóváhagyás"), ("2 Gyorsan előre", "needs, gyorsítótár"), ("3 Legszűkebb jog", "token, akcióváltozat"),
       ("4 Egy kép mindenhol", "többlépcsős, nem root"), ("5 Ágens: tanács", "olvas, megjegyez"), ("6 Kiadás tervvel", "semver, jegyzet, visszaállítás")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[3:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens gyorsít – a kapuk tartják meg a minőséget.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Szállítás: kiadható állapot, emberi élesítés; telepítés: automatikus élesbe. 2. Drága; a gyorsabb ellenőrzések előbb. 3. A fogadó tároló jogaival és titkaival fut. 4. Több példány, egyszeri futás. 5. Felelősség és manipulálható bemenet. 6. Vitest + Playwright, a noqa-hiba; rosszul olvasott kimenet.""")
d.oldalkartya(s, "Gondold végig", ["Szállítás vagy telepítés?", "Miért a backend és a felület után az E2E?", "Mi a baj a pull_request_target-tel?", "Miért nem indításkor fut a migráció?", "Miért nem kapu az átnézés?", "Mit talált a CI, amit helyben nem láttunk?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/14.html", y=5.8)

s = d.tartalom("Zárás", "A 14. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/14-cicd.html · Kiindulás: m14-start · Minta: m14-kesz", lead="Öt feladat a munkafolyamattól a kiadásig.")
d.kartyak(s, [("1 Munkafolyamat", ["needs, szolgáltatáskonténer, jogok"]), ("2 Első futás", ["döntő sor, helyi reprodukció"]), ("3 Képek", ["többlépcsős, Compose"]), ("4 Ágens", ["claude -p, átnézés"]), ("5 Kiadás", ["semver, jegyzet, visszaállítás"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: zöld CI a saját tárolóban, védett main ág, kiadás jegyzettel és visszaállítási tervvel.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Fowler: Continuous Integration (2024) · Humble & Farley: Continuous Delivery (2010)", "Forsgren, Humble & Kim: Accelerate (2018) · Semantic Versioning 2.0.0",
     "GitHub Docs: Securely using pull_request_target · OWASP: GitHub Actions Security Cheat Sheet", "Claude Code Docs: Run Claude Code programmatically; Claude Code GitHub Actions (2026)",
     "Mintaprojekt: .github/workflows, api/Dockerfile, web/Dockerfile, docs/adr/0007-ci-cd.md, docs/kiadas.md (m14-kesz)"], meret=13, ter=5)

d.ment(KI / "14-cicd.pptx")
print("kész:", len(d.prs.slides), "dia")
