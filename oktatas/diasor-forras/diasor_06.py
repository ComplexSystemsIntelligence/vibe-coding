#!/usr/bin/env python3
"""A 6. modul diasora: Verziókezelés és együttműködés gittel (óravázlat-szerkezet: egységenként cél, tartalom, ellenőrzés, gyakorlás)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/06-git.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú fejlesztésig · 6. modul")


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
    d.kulcs(s, f"Több kérdés: {WEB}/oktatas/tesztek/06.html", y=5.55)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 6. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Alapfeladat", mit, x=0.95, y=2.0, w=11.45, h=3.2, meret=15)
    d.kulcs(s, "Ellenőrzés a feladat végén: „Ezt kell látnod”. Aki kész, a bővítő feladattal folytatja.", y=5.45)


# --- nyitás -------------------------------------------------------------------
d.cimdia("Verziókezelés és együttműködés gittel", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 6. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/06-git.html\nGyakorlat: {LAB}\nKiindulás: m06-start · Mintamegoldás: m06-kesz (docs/agkezeles.md, .github/pull_request_template.md, .github/ISSUE_TEMPLATE/hiba.yml).\nA 3. feladattól saját GitHub-tároló kell, rendszergazdai joggal; ezt előre jelezd.")

s = d.tartalom("Nyitó eset", "A pénteki gyors javítás", """Meséld el szakszavak nélkül: egy kutatócsoport közös mappájában egy doktorandusz pénteken egy MI-asszisztenssel „gyorsan” kijavít egy hibát, az asszisztens húsz fájlt alakít át. Hétfőn megváltoznak az eredmények, és senki sem tudja, mi módosult, miért, és melyik változtatás okozza. A csütörtöki állapotot sem lehet visszahozni. Kérdezd meg: mi hiányzott? Várható válaszok: mentés, napló a változásokról, átnézés – ez a verziókezelés három ígérete.""",
               lead="A hiba egy délután alatt keletkezett; a bizonytalanság hetekig tart.")
d.nagyszamok(s, [("20", "fájl egyetlen javításban", "átnézés nélkül"), ("0", "mentés a jó állapotról", "nincs mihez visszatérni"), ("?", "mi változott és miért", "nincs, aki megmondja")], y=2.3, h=2.7)
d.kulcs(s, "A git biztonsági háló – ha a lépések kicsik, és a közös változatot a kiszolgáló védi.", y=5.3)

s = d.tartalom("Napirend", "Öt egység: cél, tartalom, ellenőrzés, gyakorlás", "Mutasd meg az utat: minden egység egy tanulási eredményhez tartozik, a végén ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata. Kösd az 5. modulhoz: itt kap technikai alapot a J3 (commit) és a J4 (átnézés és beolvasztás).")
for i, (a, b) in enumerate([("01", "A git adatmodellje"), ("02", "Ágak, összefésülés, ütközések"), ("03", "Együttműködés GitHubon"), ("04", "Git ágenssel"), ("05", "Visszaállás hibás állapotból")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 7.2, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 5.8, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Ritmus egységenként", ["olvasd: rövid magyarázat", "ellenőrizd: egy kérdés", "gyakorold: n. feladat", "a végén: összegző feladat, napló"], x=8.4, y=1.5, w=4.0, h=3.8, meret=14)

# --- 1. egység ---------------------------------------------------------------
celdia("01", "A git adatmodellje", "Mit tárol a git valójában?",
       "Elmagyarázza a git alapfogalmait (commit, ág, címke, távoli tároló) és a mögöttük álló adatmodellt.",
       "Kérdezd meg: szerintetek a git változásokat vagy teljes állapotokat tárol? A többség a változásokra tippel.")

s = d.tartalom("01 · Adatmodell", "Pillanatképek és mutatók", """A git pillanatképeket tárol, nem változáslistát. A blob egy fájl tartalma név nélkül, a tree egy mappa, a commit egy gyökér-tree-re és a szülőire mutat; minden objektum neve a tartalmából képzett kivonat. Az ág egy 40 karakteres kivonatot tartalmazó fájl – ezért olcsó. A HEAD azt mutatja, hol állunk; a címke állandó név. Három munkaterület: munkakönyvtár, index, HEAD; a git add -p darabonként visz az indexbe. Futó eset: az ábra a mintaprojekt egy valódi összefésülő commitja (231243c), két szülővel.""")
d.kep(s, str(KEP / "git-adatmodell.png"), y=1.45, h=4.0)
d.kulcs(s, "Az ág új commitnál továbblép, a címke nem; a HEAD azt mutatja, hol állunk.", y=5.65)

ellenorzo("01 · Ellenőrzés", "Miért olcsó egy ág létrehozása a gitben?",
          ["mert a git az ágat tömörítve tárolja", "mert az ág egyetlen fájl, benne egy commit kivonatával", "mert az ág csak a távoli tárolón létezik", "mert az ág a fájlok különbségeit tárolja"], 1,
          "Az ág mutató; a pillanatképek már a tárolóban vannak.", "az ág a teljes projekt másolata.")
gyakorolj(1, "Az előzmény és egy commit belülről", ["Összefésülések és közvetlen commitok megszámolása", "git cat-file és git ls-tree: commit → tree → blob", "Rajz: commit, tree, két szülő, címke"],
          "Windows-on a head helyett Select-Object -First; a fejlesztői konténerben bash fut. Figyelj, hogy a számokat összevessék az ágensével.")

# --- 2. egység ---------------------------------------------------------------
celdia("02", "Ágak, összefésülés, ütközések", "Hogyan kerül vissza egy ág munkája a fő ágra?",
       "Ágakkal dolgozik, összefésül, ütközést old fel, és egyszerű ágkezelési stratégiát választ.",
       "Kérdezd meg: ki oldott már fel ütközést? Mi alapján döntött?")

s = d.tartalom("02 · Összefésülés és stratégia", "Előretolás, háromutas összefésülés, átbázisolás", """Ha a fő ág nem mozdult: gyors előretolás. Ha mindkét oldalon van munka: háromutas összefésülés, kétszülős commit. Átbázisolás: egyenes előzmény, új kivonatok – megosztott commitot soha. Ütközés: jelölők, feloldás, git add; az ágens összefoglalja a két oldal szándékát, a döntés a miénk. A git sorokat fésül össze, nem jelentést: két azonos sorszámú adatbázis-módosító lépés ütközés nélkül összeférhet, mégis hibás – ezt a teszt fogja meg. GitHub flow és trunk-alapú fejlesztés: rövid ágak; a DORA szerint legfeljebb három aktív ág, napi visszafésülés.""")
d.kartyak(s, [("Gyors előretolás", ["a fő ág nem mozdult", "csak a mutató lép előre", "nincs új commit"]),
              ("Háromutas", ["mindkét oldalon van munka", "közös ős + két csúcs", "kétszülős összefésülő commit"]),
              ("Átbázisolás", ["az ág commitjai újrajátszva", "egyenes előzmény, új kivonatok", "**megosztottat soha**"])], y=1.55, h=2.75, szin=[ZOLD, KEK, NARANCS], meret=13)
d.kulcs(s, "Rövid ág, gyakori visszafésülés: ugyanazt szolgálja, mint a kis commit – az átnézhetőséget.", y=4.6)

ellenorzo("02 · Ellenőrzés", "Két ág más-más sorokat módosított, a git ütközés nélkül összefésülte őket. Mi igaz?",
          ["az eredmény biztosan helyes", "az eredmény lehet hibás: a git sorokat fésül össze, nem jelentést; a teszt és a CI fogja meg", "ilyen nem fordulhat elő", "a git ilyenkor automatikusan teszteket futtat"], 1,
          "Szemantikus ütközés: például két azonos sorszámú adatbázis-módosító lépés.", "ütközés nélkül = helyes.")
gyakorolj(2, "Ág, összefésülés, ütközés", ["Két ág, ugyanaz a sor eltérően módosítva", "Első összefésülés: gyors előretolás – miért?", "Második: ütközés feloldása ágenssel, a döntés a tiéd"],
          "Helyben, GitHub nélkül. Kérdezz rá: hány szülője van az utolsó commitnak, és miért nem lett gyors előretolás?")

# --- 3. egység ---------------------------------------------------------------
celdia("03", "Együttműködés GitHubon", "Hogyan lesz egy ágból átnézett, ellenőrzött változás – és mi védi a fő ágat?",
       "Pull requestet nyit, átnéz és összefésül, és a fő ágat a kiszolgálón védi.",
       "Kérdezd meg: ha a projektszabály kimondja, hogy a fő ágra közvetlenül soha, mi akadályozza meg, hogy valaki mégis megtegye?")

s = d.tartalom("03 · Folyamat", "A GitHub flow a jóváhagyási pontokkal", """Ág, kis commitok (J3), pull request a sablon szerint, CI, emberi jóváhagyás és összefésülés (J4), címke és kiadás (J5). Piros CI vagy átnézői kérés: új commit ugyanarra az ágra, a pull request frissül. A CI minden feltöltött változáson ugyanazt az ellenőrzést futtatja. A Claude-átnézés tájékoztató. Három összefésülési mód: összefésülő commit, összevonás, átbázisoló összefésülés.""")
d.kep(s, str(KEP / "github-flow.png"), y=1.5, h=3.9)
d.kulcs(s, "A kapu a 4. és az 5. lépés: zöld ellenőrzés és emberi jóváhagyás nélkül nincs összefésülés.", y=5.6)

s = d.tartalom("03 · Védett ág", "A kérés nem kapu: védelem a kiszolgálón", """Ágvédelem és szabálykészlet: jóváhagyó átnézés, állapotellenőrzés, lezárt beszélgetések; kényszerített feltöltés és törlés alapból tiltva; több szabálykészletnél a legszigorúbb érvényes; ingyenes csomagban nyilvános tárolóhoz. CODEOWNERS: útvonalanként felelős átnéző. Futó eset: a mintaprojekt fő ágán a fejezet írásakor 60 commit, 15 összefésülés, ebből hat pull requesten át, tíz közvetlen commit; egy helyben összefésült ág után a CI megbukott. A szabály megvolt, a kapu hiányzott.""")
d.tablazat(s, ["A fő ág védelme", "Előírás"], [["összefésülés csak pull requesttel", "igen"], ["legalább egy jóváhagyás (kritikus változtatásnál kettő)", "igen"], ["kötelező állapotellenőrzés: a CI feladatai", "igen"], ["kényszerített feltöltés, az ág törlése", "nem engedélyezett"], ["kivétel a rendszergazdáknak", "nincs"]], y=1.6, w=7.4, oszlop=[5.4, 2.0], meret=12.5, sormag=0.5)
d.oldalkartya(s, "Futó eset", ["60 commit, 15 összefésülés", "6 pull requesten át", "10 közvetlen commit", "a szabály kérés volt"], x=8.6, y=1.6, w=3.8, h=3.0, meret=13)
d.kulcs(s, "A projektszabály kérés; kapu csak a kiszolgáló beállításából lesz.", y=4.85)

ellenorzo("03 · Ellenőrzés", "Hol érvényesülnek a védett ág szabályai?",
          ["csak a fejlesztő gépén, a helyi git-beállításokban", "csak az ágens munkameneteiben", "a kiszolgálón, minden feltöltésre, bárki küldi", "csak a pull request leírásában, ajánlásként"], 2,
          "Ezért erősebb a projektszabálynál és a helyi tiltásnál.", "a CLAUDE.md szabálya elég.")
gyakorolj(3, "Szabály, sablonok, védett ág, pull request", ["docs/agkezeles.md, pull request-sablon, hibajegy-űrlap ágenssel", "A main ág védelme a saját GitHub-tárolóban", "Próba: közvetlen feltöltés – mit válaszol a kiszolgáló?"],
          "Rendszergazdai jog kell a tárolón. Ha valakinek nincs saját tárolója, párban dolgozzanak egy elágaztatott másolaton.")

# --- 4. egység ---------------------------------------------------------------
celdia("04", "Git ágenssel", "Hogyan marad átnézhető és visszavonható az ágens minden lépése?",
       "Ágenssel biztonságosan dolgozik gitben: kis konvencionális commitok, worktree a párhuzamos munkához, kiszolgálóoldali kapu.",
       "Kérdezd meg: mekkora volt a legnagyobb commit, amit valaha átnéztél? Mennyit értettél belőle?")

s = d.tartalom("04 · Commitok", "Egy commit, egy logikai lépés – három szint a védelemben", """Kis, atomi commit: átnézhető, egyenként visszavonható, a git bisect pontos okot talál; ez a J3 tárgya. Conventional Commits 1.0.0: típus, hatókör, leírás; ! és BREAKING CHANGE: a törésre; hibajegy vagy követelmény a láblécben. Co-authored-by: az előzmény mutatja, hol dolgozott ágens; a Claude Code alapból írja. Futó eset: egy 80 fájlos, típus nélküli commit, amely jelöletlenül törte a nyilvános API-t – hat commit lett volna jó. Három szint: projektszabály (kérés), helyi tiltás és hook (a parancs szövegére illeszkedik – git -C . push megkerüli), kiszolgálóoldali kapu (minden feltöltésre).""")
d.kod(s, "Egy jó commitüzenet", ["feat(export)!: az iCal-export időpontjai", "             mindig budapesti időzónában", "", "BREAKING CHANGE: TZID=Europe/Budapest", "Refs: #57", "Co-authored-by: Claude <…>"], y=1.55, w=6.4, h=3.0, meret=12)
d.oldalkartya(s, "Erősség szerint", ["1 kérés: CLAUDE.md", "2 helyi tiltás, hook: csak a parancs szövegére", "3 kapu: a védett ág – minden feltöltésre"], x=7.6, y=1.55, w=4.8, h=3.0, meret=13)
d.kulcs(s, "Az ágens nem tölt fel a fő ágra, nem használ push --force-ot, nem írja át az előzményt.", y=4.85)

s = d.tartalom("04 · Worktree", "Két munkamenet, két munkakönyvtár", """A worktree csatolt munkakönyvtár: közös tároló, saját HEAD és index; egy ág egyszerre egy helyen. claude --worktree <név>: .claude/worktrees/<név>/, worktree-<név> ág. Friss másolat: függőségek telepítése, .worktreeinclude a .env-hez; kilépéskor a Claude Code rákérdez a megmaradt munkára, a gitignore-olt fájlok elveszhetnek. A GitHubon a Claude Code @claude említésre tájékoztató átnéző – nem fésül össze, nem hagy jóvá. Tipikus tévképzet: annyi worktree, ahány gép bírja.""")
d.kod(s, "Két terminál", ["# 1. terminál", "claude --worktree export-csv", "", "# 2. terminál", "claude --worktree fix-ical-idozona", "", "# 3. terminál", "git worktree list"], y=1.55, w=6.4, h=3.3, meret=12)
d.oldalkartya(s, "A párhuzamosság határa", ["gépi oldal: a szerkesztések nem keverednek", "emberi oldal: minden worktree egy újabb pull request", "a korlát az átnézési kapacitás (5. modul, Little)"], x=7.6, y=1.55, w=4.8, h=3.3, meret=13)

ellenorzo("04 · Ellenőrzés", "Miért nem elég a fő ág védelméhez a .claude/settings.json „Bash(git push origin main)” tiltása?",
          ["mert a Claude Code a tiltásokat figyelmen kívül hagyja", "mert a tiltás csak a webes felületen érvényes", "mert a szabály a parancs szövegére illeszkedik, és a fejlesztő saját parancsait sem érinti", "mert a git push-t a Claude Code nem tudja futtatni"], 2,
          "A dokumentáció szerint a szabályok nem biztonsági határok; a döntő védelem a kiszolgálón van.", "a helyi tiltás biztonsági határ.")
gyakorolj(4, "Konvencionális commitok és két worktree", ["Nem konvencionális commitok keresése (bash: grep, PowerShell: Select-String)", "Egy nagy commit felbontásának terve", "Két Claude Code-munkamenet két worktree-ben, két pull request"],
          "A worktree-próbánál kérd, hogy a git elutasítását (ugyanaz az ág két helyen) mindenki maga is lássa.")

# --- 5. egység ---------------------------------------------------------------
celdia("05", "Visszaállás hibás állapotból", "Melyik paranccsal lehet egy rossz lépést visszacsinálni – és melyikkel lehet kárt okozni?",
       "Hibás állapotból adatvesztés nélkül visszaáll (revert, reset, reflog).",
       "Kérdezd meg: veszett már el munkátok gitben? Mi történt pontosan? Sokszor kiderül, hogy a reflog megmentette volna.")

s = d.tartalom("05 · Visszaállítás", "Előbb nézz, aztán nyúlj", """Az első kérdés: feltöltöttük-e már? Ha igen, revert (új commit, az előzmény marad; összefésülésnél -m 1). Ha nem, reset a legkíméletesebb alakban: --soft, --mixed; a --hard az egyetlen veszélyes alak. A reflog a mentőöv: helyi, 90 és 30 napig. Ágenssel a sorrend: csak olvasó parancsok, mentő ág, majd jóváhagyással módosítás. Titoknál előbb a csere, az előzmény átírása nem pótolja.""")
d.tablazat(s, ["Helyzet", "Megoldás", "Kockázat"], [["fel nem töltött commitot bontanék", "git reset --soft / --mixed", "alacsony"], ["a munkakönyvtárat is eldobnám", "git reset --hard", "a nem commitolt munka elvész"], ["feltöltött commitot vonnék vissza", "git revert <commit>", "alacsony, új commit"], ["melyik commit rontotta el?", "git bisect", "nincs"], ["elveszett egy commit", "git reflog + git branch mentes", "a reflog csak helyi"]], y=1.6, oszlop=[4.0, 4.0, 3.45], meret=12.5, sormag=0.5)
d.kulcs(s, "reset --hard, push --force és előzményátírás csak kifejezett emberi kérésre.", y=4.9)

ellenorzo("05 · Ellenőrzés", "Hogyan vonjunk vissza egy már feltöltött, hibás commitot?",
          ["git reset --hard, majd git push --force", "git revert, mert új commitot ír, és nem írja át a megosztott előzményt", "git commit --amend", "git stash"], 1,
          "A megosztott előzményt nem írjuk át.", "a reset tisztább, mert eltünteti a hibát.")
gyakorolj(5, "Visszaállás hibás állapotból", ["Három commit elvesztése reset --hard-dal", "Visszahozás a reflogból mentő ággal, ágenssel", "Hibás összefésülés visszavonása git revert -m 1-gyel"],
          "Figyelj, hogy az ágens előbb csak olvasson; ha azonnal resetet javasol, ez jó vitaindító.")

# --- zárás ---------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából. Kérdezd meg: melyik lépést kényszeríti ki a kiszolgáló, és melyiket csak a jó szándék?")
lep = [("1 Egy változás, egy ág", "rövid életű"), ("2 Egy commit, egy lépés", "J3, konvencionális"), ("3 Pull request", "sablon szerint"),
       ("4 Kapu a kiszolgálón", "J4: jóváhagyás + zöld CI"), ("5 Külön worktree", "annyi, amennyit átnézünk"), ("6 Visszaállás", "előbb nézz, mentő ág")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.1, meret=12.5)
d.folyam(s, lep[3:], y=3.4, h_fej=0.62, h_test=1.1, meret=12.5, szinek=[TURKIZ, ZOLD, NARANCS])
d.kulcs(s, "A git biztonsági háló – ha a lépések kicsik, és a fő ágat a kiszolgáló védi.", y=5.5)

s = d.tartalom("Ismétlés", "Amire ez a modul épül", "Négy korábbi szakasz; kérdezz rá röviden mindegyikre. Válaszok: a tiltó szabály a parancs szövegére illeszkedik (3); a fejlesztői konténerben bash fut, ez az ajánlott út (3); J3 commit, J4 átnézés és beolvasztás (4); R2-nél két emberi átnéző (4).")
d.kartyak(s, [("3. fejezet", ["Engedélyezési módok, beállítások", "Mire illeszkedik egy tiltó szabály?"]), ("3. fejezet", ["Fejlesztői konténer", "Miért ez az ajánlott út?"]),
              ("5. fejezet", ["Fázisok, jóváhagyások", "Mi a J3 és a J4?"]), ("5. fejezet", ["Kockázati osztályok", "Hány átnéző kell R2-nél?"])], y=1.6, h=3.0, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=13)

s = d.tartalom("Összegző feladat", "Egy kis változtatás a teljes úton", f"Gyakorlat: {LAB}#sec-labor-06-osszegzo. A tanulási napló kérdései a gyakorlat végén. Leadandó: a hibajegy, a pull request és a commitok linkje, a címke, a revert, és egy bekezdés arról, mit kényszerített ki a kiszolgáló.",
               lead="Hibajegy → ág → kis commitok → pull request → zöld CI és jóváhagyás → összefésülés → címke → revert.")
d.oldalkartya(s, "Amiről ember dönt", ["az ütközés feloldása", "a jóváhagyás (J4)", "a címke és a kiadás (J5)", "minden előzményátírás"], x=0.95, y=2.1, w=11.45, h=2.9, meret=15)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/06.html", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Chacon és Straub: Pro Git (2. kiadás) · git dokumentáció: git-worktree, git-revert, git-reflog",
     "GitHub Docs: GitHub flow, merge methods, protected branches, rulesets, CODEOWNERS, issue forms, co-authored commits, removing sensitive data",
     "Conventional Commits 1.0.0 · Hammant: trunkbaseddevelopment.com · DORA: trunk-based development",
     "Claude Code dokumentáció: worktrees, common workflows, permissions, hooks, settings, GitHub Actions",
     "Mintaprojekt: docs/agkezeles.md, .github/pull_request_template.md, .github/ISSUE_TEMPLATE/hiba.yml (m06-kesz)"], meret=13, ter=5)

d.ment(KI / "06-git.pptx")
print("kész:", len(d.prs.slides), "dia")
