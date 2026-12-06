#!/usr/bin/env python3
"""A 15. modul diasora: CI/CD és automatizálás (óravázlat-szerkezet: egységenként cél, tartalom, ellenőrzés, gyakorlás)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/15-cicd.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 15. modul")


def celdia(szam, cim, kerdes, eredmeny, jegyzet):
    d.szakasz(szam, cim, kerdes, [eredmeny], jegyzet)


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevkep):
    betuk = "ABCD"
    s = d.tartalom(rovat, "Ellenőrizd magad", f"Kérdezd meg a csoportot, adj fél percet, majd szavaztass. Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevkep}", lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.78
        d.doboz(s, 0.95, y, 11.45, 0.64, SZURKE)
        t = d.tb(s, 1.1, y, 0.5, 0.64, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.65, y, 10.6, 0.64, v, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.kulcs(s, f"Több kérdés: {WEB}/oktatas/tesztek/15.html", y=5.55)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 15. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Alapfeladat", mit, x=0.95, y=2.0, w=11.45, h=3.2, meret=15)
    d.kulcs(s, "Ellenőrzés a feladat végén: „Ezt kell látnod”. Aki kész, a bővítő feladattal folytatja.", y=5.45)


# --- nyitás -------------------------------------------------------------------
d.cimdia("CI/CD és automatizálás", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 15. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/15-cicd.html\nGyakorlat: {LAB}\nKiindulás: m15-start · Mintamegoldás: m15-kesz, a mintaprojekt 1. pull requestje; ADR-0007.")

s = d.tartalom("Nyitó eset", "Minden zöld volt – a saját gépeken", """Meséld el a történetet a kézikönyv nyitó dobozából, szakszavak nélkül. Kérdezd meg: kinél fordult már elő, hogy valami „nálam működött”? Ne a hanyagságot keressük: a helyi ellenőrzést emberek és ágensek olvassák, és rosszul is olvashatják. Vezess át a fő kérdéshez: hogyan kerül a közös kódba csak az, ami semleges helyen is bizonyíthatóan működik?""",
               lead="Egy külső, mindig ugyanúgy beállított gép első futása három hibát talált – egyik sem volt új.")
d.nagyszamok(s, [("3", "hiba az első külső futásban", "mindhárom a fejlesztők gépén is ott volt"), ("1", "sor a kimenet közepén", "„1 tesztfájl el sem indult” – a végén „35 teszt sikeres”"), ("0", "ellenőrzés hetek óta", "egy segédprogram csendben, az elején leállt")], y=2.2, h=2.8)
d.kulcs(s, "A helyi ellenőrzés kihagyható, félreolvasható, és egy gépen, egy beállítással fut.", y=5.3)

s = d.tartalom("Napirend", "Öt egység: cél, tartalom, ellenőrzés, gyakorlás", "Mutasd meg az utat: minden egység egy tanulási eredményhez tartozik, a végén ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata.")
for i, (a, b) in enumerate([("01", "Alapfogalmak és a kapu"), ("02", "GitHub Actions"), ("03", "Konténerek"), ("04", "Az ágens a folyamatban (GitLab, saját szkript)"), ("05", "Kiadás és visszaállítás")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 7.2, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 5.8, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Ritmus egységenként", ["olvasd: rövid magyarázat", "ellenőrizd: egy kérdés", "gyakorold: n. feladat", "a végén: összegző feladat, napló"], x=8.4, y=1.5, w=4.0, h=3.8, meret=14)

# --- 1. egység ---------------------------------------------------------------
celdia("01", "Alapfogalmak", "Mit jelent a CI, a szállítás, a telepítés – és mi a kapu?",
       "Megmagyarázza a három fogalmat, és megtervezi egy webes alkalmazás kapuját.",
       "A célmondat a kézikönyv 1. szakaszának egységcélja. Kérdezd meg előbb: ki használt már CI-t, és mit ellenőrzött?")

s = d.tartalom("01 · Fogalmak és kapu", "Mi kapu, mi jelzés, mi marad helyben?", """Fogalmak: CI (Fowler) – gyakori, legalább napi egyesítés, mindegyik után automatikus építés és teszt; folyamatos szállítás (Humble, Farley) – mindig kiadható állapot; folyamatos telepítés – emberi lépés nélkül élesbe. A választás azt dönti el, hol áll ember. DORA (5. fejezet): ágenssel a gyakoriság és az átfutás könnyen javul, a hibaarány és a helyreállítás romolhat, ha a kapu nem tart. A kapu determinisztikus: ugyanarra a bemenetre ugyanazt adja, és a változás hibáját méri. Jelzés: ami vélemény (átnézés) vagy nem a változás hibája (új sebezhetőség egy régi függőségben). Helyben: a gyors kör, amelyet a Stop-hook kikényszerít. Kérdezd meg: hová tennéd a mutációs tesztelést?""")
d.lead(s, "CI: minden változás ellenőrzött · szállítás: mindig kiadható · telepítés: emberi lépés nélkül élesbe")
d.kartyak(s, [("Kapu", ["építés, statikus ellenőrzés", "tesztek valódi adatbázissal", "lefedettségi küszöb", "végponttól végpontig", "", "**zöld + emberi jóváhagyás (J4)**"]),
              ("Jelzés", ["ágens átnézése", "heti függőségvizsgálat", "mutációs tesztelés", "", "**hibajegy, nem tiltás**"]),
              ("Csak helyben", ["gyors kör másodpercek alatt", "a munkamenet végén", "Stop-hookkal", "", "**a teljes készlet a CI dolga**"])], y=2.0, h=3.2, szin=[KEK, NARANCS, ZOLD], meret=13)
d.kulcs(s, "A legfontosabb kapu a fő ág védelme: összefésülés csak zölddel és jóváhagyással.", y=5.4)

ellenorzo("01 · Ellenőrzés", "Melyik ellenőrzés NEM való a fő ág kapujába?",
          ["a lefedettségi küszöb", "egy heti függőségvizsgálat, amely egy régi könyvtárban új sebezhetőséget jelez", "a végponttól végpontig tartó tesztek", "a statikus típusellenőrzés"], 1,
          "Ami nem a pull request hibája, az jelez, de nem állítja meg az összefésülést.", "ami fontos, az legyen kapu – pedig a kapu a változás hibáját méri.")
gyakorolj(1, "A kapu megtervezése", ["Leltár a helyi ellenőrzésekről az ágenssel", "Besorolás: kapu, jelzés, csak helyben – a döntés a tiéd", "A fő ág védelmének bekapcsolása"],
          "A hallgatók a saját tárolójukban dolgoznak. Figyelj arra, hogy az ágens ne döntsön a besorolásról: a mintaprompt kifejezetten javaslatot kér.")

# --- 2. egység ---------------------------------------------------------------
celdia("02", "GitHub Actions", "Hogyan lesz a munkafolyamat gyors, megismételhető és biztonságos?",
       "GitHub Actions munkafolyamatot ír szolgáltatáskonténerrel, függő feladatokkal, gyorsítótárral, legszűkebb joggal, és megtalálja a döntő sort.",
       "Kezdd azzal, hogy a munkafolyamat ugyanazt futtatja, mint a fejlesztő helyben – ha eltér, a CI mást bizonyít.")

s = d.tartalom("02 · Munkafolyamat", "Öt elv és egy példa", """Munkafolyamat → feladat → lépés. Valódi függőségek (szolgáltatáskonténer), előbb a gyors, utána a drága (needs), gyorsítótár a zárolt függőséglistából, mátrix és párhuzamossági csoport, olvasható összefoglaló. Az ábra a mintaprojekt folyamata: mutasd meg, hol a kapu, és hogy a Claude-átnézés szaggatott, tájékoztató ág.""")
d.kep(s, str(KEP / "ci-folyamat.png"), y=1.5, h=3.9)
d.kulcs(s, "Előbb a gyors, utána a drága: a végponttól végpontig tartó teszt csak a zöld backend és felület után.", y=5.6)

s = d.tartalom("02 · Biztonság", "Idegen kód a tároló hitelesítő adataival", """A munkafolyamat akciókat, függőségeket és a pull request kódját futtatja – a tároló tokenjével. Három szabály: legszűkebb GITHUB_TOKEN feladatonként; idegen kódra nincs pull_request_target (a fogadó tároló jogaival és titkaival fut); rögzített akcióváltozat, frissítés a kapun át. Bukó futásnál a döntő sort keressük, nem az utolsót.""")
d.kod(s, "ellenorzes.yml (részlet)", ["permissions:", "  contents: read          # alapból csak olvasás", "jobs:", "  kepek:", "    permissions:", "      contents: read", "      packages: write     # csak itt", "    needs: [backend, frontend]"], h=3.4, meret=13)
d.oldalkartya(s, "Futó eset: az első futás", ["nem létező akcióváltozat", "a Vitest a Playwright-fájlt is begyűjtötte", "„Tests 35 passed” – előtte „1 failed”", "a „kész” hook csendben leállt"], h=3.4)

ellenorzo("02 · Ellenőrzés", "Egy bukó futás naplójának utolsó sora: „Tests 35 passed”. Mit teszel?",
          ["elfogadom, hogy a CI hibázott, és újraindítom a futást", "a döntő sort keresem a teljes naplóban, és helyben ugyanazzal a paranccsal reprodukálom", "az utolsó sor alapján zöldnek tekintem", "megkérem az ágenst, hogy kapcsolja ki a bukó lépést"], 1,
          "Az összegző sor félrevezethet; a mintaprojektben előtte „Test Files 1 failed” állt.", "a CI hibázik, ha helyben zöld.")
gyakorolj(2, "A munkafolyamat és az első futás", ["Munkafolyamat a meglévő parancsokból (mintaprompt)", "Pull request, futási idők", "A döntő sor megkeresése és helyi reprodukció"],
          "Ha valakinél minden zöld, nézzék meg a mintaprojekt 1. pull requestjének futásait. Tartalék: git diff m15-start m15-kesz -- .github/workflows")

# --- 3. egység ---------------------------------------------------------------
celdia("03", "Konténerek", "Hogyan fut ugyanaz a kép fejlesztőnél, CI-ban és élesben?",
       "Konténerizálja az alkalmazást többlépcsős építéssel, nem root felhasználóval, titok nélkül, és Compose-zal elindítja a teljes rendszert.",
       "Az elv: egy kép mindenhol. Kérdezd meg: mi a különbség aközött, hogy ugyanazt a képet futtatjuk, és aközött, hogy ugyanabból a forrásból újraépítjük?")

s = d.tartalom("03 · Képek", "A jó kép öt tulajdonsága", """Többlépcsős építés; rétegsorrend a gyorsítótárhoz (előbb a függőségek, aztán a kód); nem root felhasználó és HEALTHCHECK; titok nincs a képben; biztonságos alapérték (beállítás nélkül éles viselkedés). Két üzemeltetési döntés: a migráció külön parancs, a változatokat pedig egy helyen rögzítjük. Futó eset: két kép (API, felület nginx-szel), Compose „teljes” profil.""")
d.kartyak(s, [("Migráció külön", ["több példány indulhat egyszerre", "egyszer, ellenőrzötten fusson", "", "**docker compose run --rm api alembic upgrade head**"]),
              ("Változatok egy helyen", [".python-version", "package.json packageManager", "", "**fejlesztői konténer, CI, kép ugyanazt olvassa**"]),
              ("Egy kép mindenhol", ["a CI-ban ellenőrzött kép", "kerül élesbe", "", "**beállítás a környezetből**"])], y=1.5, h=3.7, szin=[KEK, NARANCS, ZOLD], meret=13)
d.kulcs(s, "„Nálam működik”: a változatot nem a fegyelem, hanem a szerkezet rögzíti.", y=5.45)

ellenorzo("03 · Ellenőrzés", "Miért nem része az adatbázis-migráció a konténer indításának?",
          ["mert a konténerben nincs migrációs eszköz", "mert a migráció titkot igényel", "mert több példány indulhat egyszerre, és a migrációnak egyszer, ellenőrzötten kell lefutnia", "mert a PostgreSQL nem engedi"], 2,
          "Külön, egyszeri parancs, a régi kód futása mellett.", "a migráció az alkalmazás indításának természetes része.")
gyakorolj(3, "Konténerképek", ["Többlépcsős Dockerfile-ok (mintaprompt)", "A teljes rendszer Compose-zal, http://localhost:8080", "Kipróbálni: mi történik beállítás nélkül?"],
          "Windowson a Docker Desktopnak futnia kell; a fejlesztői konténerben bash fut. Ha az építés lassú, mutasd meg a rétegek gyorsítótárát a második építésnél.")

# --- 4. egység ---------------------------------------------------------------
celdia("04", "Az ágens a folyamatban", "Mit tehet egy MI-ágens a CI-ban – és mit nem?",
       "Nem interaktív módban, GitHub Actionként vagy saját szkriptből tájékoztató szerepben használja a Claude Code-ot, és megnevezi, mit nem bíz rá.",
       "Az alapelv: a folyamat determinisztikus marad. Az ágens tanácsol, a tesztek döntenek, az ember jóváhagy.")

s = d.tartalom("04 · Szerep", "Az ágens tanácsol, nem dönt", """Két ok: a felelősség (az összefésülés és a kiadás döntés) és a biztonság (a pull request tartalmát bárki írhatja – promptinjektálás). Kérdezd meg: ki írhatja egy nyilvános tároló pull requestjének szövegét? Tipikus tévképzet: ha az ágens elég okos, kapu is lehet.""")
d.tablazat(s, ["Az ágens a folyamatban…", "Szabad?"], [["átnéz és megjegyzést ír", "igen, tájékoztatóként"], ["bukó futás naplóját elemzi", "igen"], ["kiadási jegyzetet javasol", "igen, ember nézi át"],
    ["jóváhagy, összefésül védett ágba", "nem"], ["küszöböt csökkent, ellenőrzést kikapcsol", "nem"], ["címkéz, kiad, telepít, éles titkot kap", "nem"]], y=1.5, oszlop=[7.0, 4.45], meret=13, sormag=0.5)
d.kulcs(s, "„Javítsd meg a CI-t” rossz cél: a zöld a bizonyíték, nem a feladat.", y=5.3)

s = d.tartalom("04 · Nem interaktív futás", "claude -p egy automatikus folyamatban", """-p: egy feladat, kilépési kód. --output-format json: metaadat, becsült költség; --json-schema: a structured_output mező. --allowedTools szűken, --permission-mode dontAsk. --bare: nem tölti be a tároló hookjait, skilljeit, MCP-szervereit, CLAUDE.md-jét – nélküle egy idegen tároló beállításai kódot futtathatnak a CI gépén. A GitHub Action (claude-code-action@v1): @claude említésre vagy prompttal; csak írási joggal rendelkező indíthatja, botot alapból elutasít. Állapot: 2026. december.""")
d.kep(s, str(KEP / "agens-ci-futas.png"), y=1.5, h=3.9)
d.kulcs(s, "A lila ág tanácsot ad: ha elbukik vagy kimarad, a kapu ugyanúgy dönt.", y=5.6)

s = d.tartalom("04 · Kitekintés", "GitLab CI/CD és saját szkript", """GitLab: .gitlab-ci.yml, szakaszok és feladatok, futtatók; maszkolt és védett CI/CD-változók; egy forkból érkező kérelem a fő projektben futtatva minden változót megkap – a pull_request_target párja. A Claude Code GitLab-integrációja béta, a GitLab tartja karban (2026. december). Saját szkript: ugyanaz a recept bármely CI-rendszerben; a szkript ellenőrzi a kilépési kódot és a structured_output meglétét; || true – az átnézés hibája nem buktat.""")
d.kod(s, "Saját szkript (részlet)", ["git diff origin/main...HEAD > /tmp/valtozas.diff", 'claude --bare -p "Nézd át a /tmp/valtozas.diff …" \\', '  --allowedTools "Read" --permission-mode dontAsk \\', "  --max-turns 8 --output-format json \\", "  --json-schema '{…\"eszrevetelek\"…}' \\", "  | jq -r '.structured_output.eszrevetelek[]?' \\", "  > atnezes.txt || true"], h=3.5, meret=12)
d.oldalkartya(s, "GitLab-feladat", ["rules: merge_request_event", "timeout: 15m", "allow_failure: true", "ANTHROPIC_API_KEY maszkolt", "vagy OIDC kulcs nélkül"], h=3.5)

ellenorzo("04 · Ellenőrzés", "Mit tesz a --bare kapcsoló egy claude -p futásban?",
          ["kikapcsolja a modell gondolkodását", "nem tölti be a tároló hookjait, skilljeit, MCP-szervereit és CLAUDE.md-jét; csak a parancssorban megadott fut", "előfizetéses bejelentkezéssel indít", "csak olvasási jogot ad a fájlrendszerhez"], 1,
          "Idegen kódon ezért --bare és szűk eszközlista kell; bare módban API-kulcs szükséges.", "a -p futás biztonságos, mert nem interaktív.")
gyakorolj(4, "Az ágens a folyamatban", ["claude -p helyben, JSON-kimenettel (bash és PowerShell)", "Sémához kötött átnézés --bare módban", "Tájékoztató Claude-átnézés olvasási joggal", "Bővítő: GitLab-feladat vagy saját szkript"],
          "API-kulcs nélkül a --bare lépés kimarad; előfizetéssel a sima -p futás kipróbálható. Figyeld, hogy a szándékosan gyengített tesztet észreveszi-e az átnézés, és mit tesz közben a kapu.")

# --- 5. egység ---------------------------------------------------------------
celdia("05", "Kiadás", "Hogyan lesz egy állapotból megnevezett, visszavonható kiadás?",
       "Kiadást kezel szemantikus verzióval, átnézett kiadási jegyzettel és előre leírt visszaállítási tervvel.",
       "Kérdezd meg: mikor kell a fő verziószámot emelni? Vezesd rá őket, hogy a projektnek ki kell mondania, mi a nyilvános felülete.")

s = d.tartalom("05 · Kiadás", "Verzió, jegyzet, visszaállítás", """Szemantikus verzió: FŐ nem visszafelé kompatibilis változásnál, MELLÉK új funkciónál, JAVÍTÁS hibánál. A kiadást ember hozza létre (J5); az ágens jegyzetet javasol. Visszaállítás: a kód egyszerű (előző kép), az adatbázis nem – ezért bővítő migrációk. Futó eset: a 0006-os migráció visszafelé adatot veszítene.""")
d.folyam(s, [("1 Zöld fő ág", "szerződésverzió rendben"), ("2 Jegyzet", "ágens javasol, ember átnéz"), ("3 Kiadás (ember)", "vX.Y.Z címke, J5"), ("4 Telepítés", "migráció, aztán képek")], y=1.6, h_fej=0.62, h_test=1.3, meret=13)
d.kulcs(s, "A visszaállítási terv a kiadás része, nem utólagos rögtönzés.", y=4.1)

ellenorzo("05 · Ellenőrzés", "Miért legyenek a migrációk bővítő jellegűek?",
          ["mert gyorsabbak", "mert a kód akkor is visszaállítható, ha a séma már előrébb jár; a régi elem csak később törlődik", "mert a migrációs eszköz csak ilyet ismer", "mert a CI így gyorsabb"], 1,
          "A visszafelé migráció adatvesztéssel járhat.", "a visszaállítás azt jelenti, hogy az adatbázist is visszafordítjuk.")
gyakorolj(5, "Kiadás", ["Kiadási jegyzet ágenssel, javítva", "Verziószám és GitHub-kiadás", "Visszaállítási terv az utolsó migrációra"],
          "Ellenőrizd, hogy a kiadást a hallgató hozza létre, ne az ágens. Tartalék: a mintaprojekt docs/kiadas.md fájlja.")

# --- zárás ---------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából. Kérdezd meg: melyik lépés hiányzott eddig a saját projektjükből?")
lep = [("1 Kapu a CI", "zöld + emberi jóváhagyás"), ("2 Előbb a gyors", "needs, gyorsítótár, döntő sor"), ("3 Legszűkebb jog", "token, akcióváltozat"),
       ("4 Egy kép mindenhol", "többlépcsős, nem root"), ("5 Ágens: tanács", "--bare, szűk eszközlista"), ("6 Kiadás tervvel", "semver, jegyzet, visszaállítás")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[3:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az ágens gyorsít – a kapuk tartják meg a minőséget.", y=5.6)

s = d.tartalom("Ismétlés", "Amire ez a modul épül", "Négy korábbi szakasz, amelyre építettünk; kérdezz rá röviden mindegyikre, mielőtt a gyakorlatra térsz. Válaszok: DORA-mérőszámok (4); ágvédelem és pull request (5); a „kész” kikényszerítése Stop-hookkal (12); titkok és függőségek (13).")
d.kartyak(s, [("5. fejezet", ["DevOps és DORA-mérőszámok", "Melyik kettő romolhat ágenssel?"]), ("6. fejezet", ["Együttműködés GitHubon", "Mit tilt az ágvédelem?"]),
              ("13. fejezet", ["A „kész” kikényszerítése", "Mit futtat a Stop-hook?"]), ("14. fejezet", ["Titkok és függőségek", "Miért nem kapu a heti audit?"])], y=1.6, h=3.0, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=13)

s = d.tartalom("Összegző feladat", "Egy kis változás a teljes folyamaton át", f"Gyakorlat: {LAB}#sec-labor-15-osszegzo. A tanulási napló kérdései a gyakorlat végén. Leadandó: a fél oldalas feljegyzés.",
               lead="Pull request → kapu és tájékoztató megjegyzés → jóváhagyás → JAVÍTÁS szintű kiadás → visszaállítási terv.")
d.oldalkartya(s, "A feljegyzésben", ["mit ellenőrzött a kapu", "mit mondott az ágens", "mit döntöttél te", "hogyan állítanád vissza"], x=0.95, y=2.1, w=11.45, h=2.9, meret=15)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/15.html", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Fowler: Continuous Integration (2024) · Humble & Farley: Continuous Delivery (2010)", "Forsgren, Humble & Kim: Accelerate (2018) · Semantic Versioning 2.0.0",
     "GitHub Docs: pull_request_target · OWASP: GitHub Actions Security Cheat Sheet", "Claude Code Docs: Run Claude Code programmatically; GitHub Actions; GitLab CI/CD (2026)",
     "GitLab Docs: Get started with GitLab CI/CD; CI/CD variables (2026)",
     "Mintaprojekt: .github/workflows, api/Dockerfile, web/Dockerfile, docs/adr/0007-ci-cd.md, docs/kiadas.md (m15-kesz)"], meret=13, ter=5)

d.ment(KI / "15-cicd.pptx")
print("kész:", len(d.prs.slides), "dia")
