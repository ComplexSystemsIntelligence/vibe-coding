#!/usr/bin/env python3
"""Az 5. modul diasora: Verziókezelés és együttműködés gittel."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 5. modul")

d.cimdia("Verziókezelés és együttműködés gittel", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 5. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/05-git.html\nGyakorlat: {WEB}/gyakorlat/laborok/05-git.html\nMintamegoldás: rendezvenynaptar, m05-start → m05-kesz; docs/agkezeles.md, pull request-sablon, hibajegy-űrlap, védett fő ág.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz. A futó eset a rendezvénynaptár valódi git-előzménye: abból olvassuk ki, mi működött, és mit kell a fő ág védelmének biztosítania.")
for i, (a, b) in enumerate([("01", "A git adatmodellje"), ("02", "Ágak, összefésülés, ütközések"), ("03", "Együttműködés GitHubon"), ("04", "Git ágenssel"), ("05", "Hibából vissza")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["elmagyarázza a commit, az ág és a HEAD szerepét", "ágkezelési stratégiát választ", "pull requestet nyit, átnéz, ütközést old fel", "ágenssel biztonságosan dolgozik gitben", "adatvesztés nélkül visszaáll"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A szabály megvolt – a kapu hiányzott", """A rendezvénynaptár CLAUDE.md-je kezdettől kimondja: a main ágra közvetlenül soha. A fejezet írásakor a main ágon 52 commit áll, ebből 14 összefésülés, de csak öt érkezett pull requesten át, és tíz commit közvetlenül került a fő ágra. A K-11 ágat helyben, pull request nélkül fésülték össze; utána a fő ágon a végponttól végpontig tartó tesztek buktak, és a main addig piros maradt, amíg a következő, pull requesten érkező változás után újra zöld nem lett. A tanulság: ami csak kérés, az nyomás alatt elmarad; a fő ágat a kiszolgálónak kell védenie.""",
               lead="A rendezvénynaptár előzménye – úgy olvassuk, mint egy lelőhelyet.")
d.nagyszamok(s, [("52", "commit a main ágon", "a fejezet írásakor"), ("5 / 14", "összefésülés pull requesten át", "#1, #6–#9"), ("10", "commit közvetlenül a fő ágra", "git log --first-parent --no-merges")], y=2.3, h=2.7)
d.kulcs(s, "A git biztonsági háló – ha a lépések kicsik, és a fő ágat a kiszolgáló védi.", y=5.3)

d.szakasz("01", "A git adatmodellje", "Mit tárol a git valójában?",
          ["Elmagyarázza a blob, a tree és a commit szerepét", "Megkülönbözteti az ágat, a címkét és a HEAD-et", "Ismeri a munkakönyvtár, az index és a HEAD viszonyát"], "Szakasznyitó.")

s = d.tartalom("01 · Adatmodell", "Pillanatképek és mutatók", """A git pillanatképeket tárol, nem változáslistát. A blob egy fájl tartalma név nélkül, a tree egy mappa, a commit egy gyökér-tree-re és a szülőire mutat. Minden objektum neve a tartalmából képzett kivonat. Az ábra a 8. pull request valódi összefésülő commitját mutatja: két szülő, rá mutat a main ág és az m11-kesz címke. Az ág egyetlen fájl egy kivonattal – ezért olcsó.""")
d.kep(s, str(KEP / "git-adatmodell.png"), y=1.45, h=4.0)
d.kulcs(s, "Az ág új commitnál továbblép, a címke nem; a HEAD azt mutatja, hol állunk.", y=5.65)

s = d.tartalom("01 · Három hely", "Munkakönyvtár, index, HEAD", """A munkakönyvtár a szerkeszthető példány, az index a következő commit javasolt pillanatképe, a HEAD az utolsó commit. A git add -p darabonként visz az indexbe: így lesz egy commitban egy logikai lépés, akkor is, ha az ágens egyszerre több dolgot módosított. A visszaállító parancsok ugyanezen a három helyen dolgoznak, ezért erre az ötödik szakaszban visszatérünk.""")
d.tablazat(s, ["Parancs", "Mit csinál"], [["git status, git diff, git diff --staged", "mi változott a munkakönyvtárban, illetve az indexben"], ["git add -p", "változás indexbe vétele darabonként"], ["git commit", "új commit az index tartalmából"], ["git log --oneline --graph", "az előzmény gráfként"], ["git switch -c <ág>", "új ág és átállás rá"], ["git restore <fájl>", "a munkakönyvtár változásának eldobása"]], y=1.55, w=7.4, oszlop=[3.4, 4.0], meret=12.5, sormag=0.5)
d.oldalkartya(s, "Egy commit belülről", ["git cat-file -p 231243c", "tree 1a5fada…", "parent 2f573f3…", "parent f15c9eb…", "gpgsig: SSH-aláírás"], x=8.6, y=1.55, w=3.8, h=3.8, meret=13)

d.szakasz("02", "Ágak, összefésülés, ütközések", "Hogyan kerül vissza egy ág munkája a fő ágra?",
          ["Megkülönbözteti az összefésülést és az átbázisolást", "Ütközést old fel, és felismeri a szemantikus ütközést", "Ágkezelési stratégiát választ"], "Szakasznyitó.")

s = d.tartalom("02 · Összefésülés", "Előretolás, háromutas összefésülés, átbázisolás", """Ha a fő ág az elágazás óta nem mozdult, a git csak előretolja a mutatót. Ha mindkét oldalon született munka, háromutas összefésülés jön a két csúcs és a közös ős alapján, és egy kétszülős commit rögzíti. Az átbázisolás újrajátssza az ág commitjait – egyenes előzmény, de új commitok. A Pro Git aranyszabálya: amit már megosztottunk, azt nem bázisoljuk át.""")
d.kartyak(s, [("Gyors előretolás", ["a fő ág nem mozdult", "csak a mutató lép előre", "nincs új commit"]),
              ("Háromutas", ["mindkét oldalon van munka", "közös ős + két csúcs", "kétszülős összefésülő commit", "**a mintaprojekt ezt használja**"]),
              ("Átbázisolás", ["az ág commitjai újrajátszva", "egyenes előzmény, új kivonatok", "csak fel nem töltött munkán", "**megosztottat soha**"])], y=1.6, h=3.6, szin=[ZOLD, KEK, NARANCS], meret=13)

s = d.tartalom("02 · Ütközés", "Ütközés – és ütközés ütközés nélkül", """Ha két ág ugyanazt a részt módosította, a git jelölőkkel beírja mindkét változatot; a feloldás: a helyes szöveg, jelölők nélkül, majd git add. Az ágens jól összefoglalja a két oldal szándékát, de a döntés a miénk. A git sorokat fésül, nem jelentést: két azonos sorszámú Alembic-migráció ütközés nélkül összefésülődne, a migráció mégis leállna. Ezt a teszt és a CI fogja meg.""",
               lead="A modul-11 és a K-11 ág ugyanazt a három fájlt módosította – a git mégis ütközés nélkül egyesítette őket.")
d.kod(s, "CLAUDE.md – ütközés a 4. gyakorlatban", ["<<<<<<< HEAD", "- Ág: feature/<azonosító>-<rövid-név>", "=======", "- Ág: <típus>/<azonosító>-<rövid-név>", ">>>>>>> docs/claude-md-b"], y=2.1, h=2.9, meret=12.5)
d.oldalkartya(s, "Feloldás ágenssel", ["előbb a két szándék összefoglalása", "javaslat, még beírás nélkül", "jóváhagyás után feloldás", "make gyors és a migrációs lánc ellenőrzése"], y=2.1, h=2.9)

s = d.tartalom("02 · Stratégia", "GitHub flow és trunk-alapú fejlesztés", """GitHub flow: rövid, beszédes nevű ág, kis commitok, pull request, átnézés, összefésülés, az ág törlése. Trunk-alapú fejlesztés: mindenki egy törzsön dolgozik, a rövid ágak csak az átnézést és a CI-t szolgálják. A DORA szerint magasabb a teljesítmény, ha legfeljebb három aktív ág van, az ágak naponta visszakerülnek, és nincs kódfagyasztás. Rövid ágakkal a két stratégia ugyanoda vezet.""")
d.tablazat(s, ["Szempont", "GitHub flow", "Trunk-alapú fejlesztés"], [["Fő ág", "main, mindig kiadható", "a törzs, mindig kiadható"], ["Munkaág", "rövid, egy változás", "nagyon rövid vagy nincs"], ["Visszafésülés", "pull requesttel", "legalább naponta"], ["A rendezvénynaptárban", "igen: feature/, fix/, modul-NN", "a rövid ágak révén közel áll hozzá"]], y=1.65, oszlop=[3.0, 4.2, 4.25], meret=13, sormag=0.55)
d.kulcs(s, "Ágnévminták, élettartam, törlés: docs/agkezeles.md (m05-kesz).", y=4.75)

d.szakasz("03", "Együttműködés GitHubon", "Hogyan lesz egy ágból átnézett, ellenőrzött változás?",
          ["Pull requestet nyit a sablon szerint", "Összefésülési módot választ", "Bekapcsolja a fő ág védelmét"], "Szakasznyitó.")

s = d.tartalom("03 · Folyamat", "A GitHub flow a mintaprojekt 8. pull requestjén", """Ág a main ágból, kis commitok, pull request a sablon szerint, CI, emberi jóváhagyás, összefésülés, címke. Piros CI vagy átnézői kérés esetén új commit kerül ugyanarra az ágra, a pull request frissül. A Claude-átnézés tájékoztató. A védett ág minden közvetlen feltöltést elutasít; kényszerített feltöltés és törlés alapból tiltott. Szabálykészlettel ugyanez rugalmasabban állítható be; mindkettő ingyenes nyilvános tárolóhoz.""")
d.kep(s, str(KEP / "github-flow.png"), y=1.45, h=3.6)
d.kulcs(s, "Összefésülés összefésülő committal: a modul kis lépései megmaradnak (nem squash, nem rebase).", y=5.35)

s = d.tartalom("03 · Futó eset", "Sablon, amelyet senki nem töltött ki", """A tárolóban kezdettől volt pull request-sablon, a 8. pull request leírása mégis szabad szöveg lett, követelmény–teszt tábla nélkül, és sem a 8., sem a 9. pull requesten nincs jóváhagyás. Az m05-kesz állapot három fájlt hoz: a sablont a kockázattal és a hibajeggyel bővíti, a hibabejelentést kötelező mezős űrlappá teszi, és az ágkezelési szabályban rögzíti, hogy az ágens is a sablonból írja a leírást. Az átnézést a védett ág követeli meg.""",
               lead="Amit csak kérünk, elmarad; amit a kiszolgáló megkövetel, az megtörténik.")
d.kartyak(s, [("pull_request_template.md", ["mit és miért, SPEC, hibajegy", "követelmény–teszt tábla", "kockázat: szerződés, migráció, adat", "MI-közreműködés, átnéző"]),
              ("ISSUE_TEMPLATE/hiba.yml", ["hol jelentkezik (lista)", "lépések, várt, tapasztalt", "környezet, naplórészlet", "adatvédelmi nyilatkozat"]),
              ("docs/agkezeles.md", ["ágnévminták, élettartam", "commitüzenet, lábléc", "a main ág védelme", "az ágens szabályai"])], y=2.3, h=3.0, szin=[KEK, NARANCS, ZOLD], meret=12.5, cimmeret=13.5)

d.szakasz("04", "Git ágenssel", "Milyen szabályokkal marad átnézhető és visszavonható az ágens munkája?",
          ["Kis, konvencionális commitokat kér és ellenőriz", "Tudja, mit véd a helyi tiltás és mit a kiszolgáló", "Párhuzamos munkát worktree-ben szervez"], "Szakasznyitó.")

s = d.tartalom("04 · Commitok", "Egy commit, egy logikai lépés – olvasható üzenettel", """Conventional Commits 1.0.0: típus, hatókör, leírás, törzs, lábléc. A feat mellékszámot, a fix javítószámot jelent, a ! vagy a BREAKING CHANGE: lábléc főszámot. A hatókör a szabvány szerint a kódbázis egy része; a követelményt láblécbe tesszük. A Co-Authored-By lábléc jelzi az ágens közreműködését; a Claude Code az attribution beállítással módosítható. A fő ág 38 nem összefésülő commitjából 34 követi a formát.""")
d.kod(s, "Commitüzenet a docs/agkezeles.md szerint", ["feat(ertesites): teendő-emlékeztető a határidő", "  előtt három munkanappal", "", "A munkás rendezvényenként egy levelet küld", "a felelősöknek; teendőnként és határidőnként egyszer.", "", "Refs: REQ-211, K-11", "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"], y=1.55, h=3.6, meret=12)
d.oldalkartya(s, "A szabály röviden", ["típus: feat, fix, docs, test, ci, chore …", "hatókör: api, web, ertesites …", "törés: ! és BREAKING CHANGE:", "követelmény: Refs: REQ-…", "nagy változás: git add -p"], y=1.55, h=3.6)

s = d.tartalom("04 · Futó eset", "Egy commit, amelynek hatnak kellett volna lennie", """A 604e81f commit 80 fájlt módosít, hat követelményt valósít meg, migrációt hoz, és a szerződést nem visszafelé kompatibilisen 0.5.0-ra emeli. Az üzenetnek nincs típusa, a törést semmi nem jelzi, így egy kiadásijegyzet-eszköz nem venné észre. A törzse viszont példás. Jobb lett volna hat commit, az elsőn feat(karbantartas)!: fejléccel és BREAKING CHANGE: lábléccel.""")
d.kartyak(s, [("Ami volt", ["Közös karbantartás: témák, campusok, háttérdokumentumok", "80 fájl, egy commit", "nincs típus, nincs törésjelzés"]),
              ("Ami lett volna", ["feat(karbantartas)!: állapotgép jóváhagyás nélkül", "feat(karbantartas): módosítási napló", "feat(rendezvenyek): témák és campusok", "… és még három kis commit"])], y=1.6, h=3.4, szin=[NARANCS, ZOLD], meret=12.5)
d.kulcs(s, "Ágenstől kérd: „Bontsd logikai lépésekre, és mutasd a commitlistát, mielőtt commitolsz.”", y=5.25)

s = d.tartalom("04 · Védelem", "A kérés nem kapu", """Négy réteg, különböző erővel. A CLAUDE.md kérés. A .claude/settings.json tiltása (git push --force *, git push origin main) a parancs szövegére illeszkedik: a dokumentáció szerint egy Bash(git push *) tiltás sem állítja meg a git -C . push origin main alakot, és a szabályok nem biztonsági határok. A PreToolUse-hook a teljes parancsot vizsgálhatja. A döntő réteg a kiszolgáló: a védett ág minden feltöltést elutasít, bárki és bárhogyan küldi.""")
d.tablazat(s, ["Réteg", "Kit köt?", "Megkerülhető?"], [["CLAUDE.md szabálya", "az ágenst, kérésként", "igen"], ["settings.json tiltás", "az ágenst, a parancs szövege alapján", "más alakú paranccsal"], ["PreToolUse-hook", "az ágenst, a teljes parancs alapján", "a fejlesztőt nem köti"], ["védett ág a GitHubon", "mindenkit", "nem (rendszergazdai kivétel nélkül)"]], y=1.6, oszlop=[3.4, 4.6, 3.45], meret=13, sormag=0.55)
d.kulcs(s, "A tíz közvetlen commit egyetlen akadályba sem ütközött – ezért kell az m05-kesz védett ága.", y=4.8)

s = d.tartalom("04 · Worktree", "Két ágens, két munkakönyvtár", """Egy tárolóhoz több munkakönyvtár tartozhat, mindegyik saját HEAD-del és indexszel; ugyanaz az ág alapból nem lehet két helyen. A claude --worktree név a .claude/worktrees/név mappába, worktree-név ágon indít munkamenetet. Friss másolat: a függőségeket telepíteni kell, a .env-et a .worktreeinclude másolja. Kilépéskor, ha munka maradt, a Claude Code megkérdezi, megtartsa-e; a gitignore-olt fájlok nem számítanak munkának.""")
d.kod(s, "Két terminál, két munkamenet", ["$ claude --worktree req-212-export", "$ claude --worktree fix-ical-idozona", "", "$ git worktree list", ".../rendezvenynaptar                       [main]", ".../.claude/worktrees/req-212-export       [worktree-req-212-export]", ".../.claude/worktrees/fix-ical-idozona     [worktree-fix-ical-idozona]"], y=1.55, w=8.2, h=3.0, meret=11)
d.oldalkartya(s, "Mire figyelj", ["egy worktree, egy feladat, egy pull request", "közös fájlnál: jelezz és várj", ".claude/worktrees/ a .gitignore-ban", "alágens: isolation: worktree"], x=9.35, y=1.55, w=3.05, h=3.0, meret=12.5)
d.kulcs(s, "GitHub-integráció: @claude egy pull requestben vagy hibajegyben – írási joggal indítható, nem hagy jóvá.", y=4.85)

d.szakasz("05", "Hibából vissza", "Hogyan csinálunk vissza egy rossz lépést úgy, hogy közben ne okozzunk nagyobb kárt?",
          ["Eldönti: feltöltött-e már a hiba", "Revertet, resetet, reflogot a helyén használ", "Titoknál előbb cserél, aztán ír át"], "Szakasznyitó.")

s = d.tartalom("05 · Visszaállás", "Előbb nézz, aztán nyúlj", """A reset három lépésben ír felül: ág (--soft), index (--mixed, ez az alapértelmezés), munkakönyvtár (--hard). A --hard az egyetlen veszélyes alak: a nem commitolt munka elvész. A revert új commitot ír; összefésülésnél -m 1, és utána az ág újbóli összefésülése nem hozza vissza a visszavont változást. A reflog feljegyzi, hová mutatott a HEAD: csak helyi, és a bejegyzések alapból 90, illetve 30 nap után lejárnak. Titoknál az első lépés a csere; az előzmény átírása a klónokból és a forkokból nem törli.""")
d.tablazat(s, ["Helyzet", "Megoldás", "Kockázat"], [["fel nem töltött commitok újrabontása", "git reset --soft / --mixed", "alacsony"], ["a munkakönyvtár eldobása", "git reset --hard", "a nem commitolt munka elvész"], ["feltöltött hibás commit", "git revert (-m 1 összefésülésnél)", "alacsony, új commit"], ["elveszett commit vagy ág", "git reflog, git branch mentes-…", "a reflog csak helyi"], ["melyik commit rontotta el?", "git bisect", "nincs"], ["titok egy feltöltött commitban", "csere, utána git-filter-repo", "forkok, klónok"]], y=1.5, oszlop=[4.0, 4.3, 3.15], meret=12.5, sormag=0.5)
d.kulcs(s, "Ágenstől: „Semmit ne módosíts; mutasd a reflogot; előbb mentő ág, reset --hard csak kérésre.”", y=5.3)

s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Egy változás, egy ág", "rövid életű, beszédes név"), ("2 Egy commit, egy lépés", "Conventional Commits, Refs, !"), ("3 Pull request sablonnal", "kockázat, MI-közreműködés"),
       ("4 Kapu a kiszolgálón", "zöld CI, emberi jóváhagyás"), ("5 Párhuzamosan worktree-ben", "saját ág, saját függőségek"), ("6 Visszaállás nézéssel", "revert, reflog, mentő ág")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.05, meret=12.5)
d.folyam(s, lep[3:], y=3.35, h_fej=0.62, h_test=1.05, meret=12.5, szinek=[NARANCS, ZOLD, TURKIZ])
d.kulcs(s, "Az ágens gyors; a git teszi a gyorsaságot visszafordíthatóvá.", y=5.35)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Az ág csak mutató egy kivonattal. 2. Előretolás: a fő ág nem mozdult; háromutas: mindkét oldalon van munka. 3. Ha a commit már megosztott. 4. Más sorok; a szemantikus ütközést a teszt fogja meg. 5. Kérés és szövegillesztés; a fejlesztőt nem köti. 6. Saját ág és munkakönyvtár, két külön pull request. 7. Revert, mert nem írja át az előzményt. 8. A titok cseréje.""")
d.oldalkartya(s, "Gondold végig", ["Miért olcsó egy ág?", "Előretolás vagy háromutas összefésülés?", "Mikor nem szabad átbázisolni?", "Miért nem jelzett ütközést a git a modul-11-nél?", "Miért kevés a settings.json tiltása?", "Mit ad két worktree?", "Feltöltött hiba: reset vagy revert?", "Titok a tárolóban: mi az első lépés?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/05.html", y=5.8)

s = d.tartalom("Zárás", "Az 5. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/05-git.html · Kiindulás: m05-start · Minta: m05-kesz", lead="Hat feladat az előzmény olvasásától a visszaállításig.")
d.kartyak(s, [("1 Előzmény", ["összefésülések, közvetlen commitok"]), ("2 Szabály, sablonok", ["agkezeles.md, PR, hiba.yml"]), ("3 Védett ág", ["közvetlen feltöltés próbája"]), ("4 Ütközés", ["két ág, egy sor, feloldás"]), ("5 Két worktree", ["két munkamenet, két PR"]), ("6 Visszaállás", ["reflog, revert"])], y=1.95, h=2.6, meret=12, cimmeret=13)
d.kulcs(s, "Leadandó: védett main, két pull request a sablon szerint, a visszaállítás reflog-kimenete.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Chacon, S., Straub, B.: Pro Git, 2. kiadás (Apress, 2014) · git dokumentáció: git-worktree, git-revert, git-reflog",
     "GitHub Docs: GitHub flow; About protected branches; About rulesets; About merge methods; About code owners; Syntax for issue forms; Removing sensitive data (2026)",
     "Conventional Commits 1.0.0 · Hammant: Trunk Based Development · DORA: Trunk-based development",
     "Claude Code dokumentáció: Worktrees; Common workflows; Configure permissions; GitHub Actions (2026)",
     "Mintaprojekt: git log a main ágon, 1. és 6–9. pull request; docs/agkezeles.md, .github/ (m05-kesz)"], meret=13, ter=5)

d.ment(KI / "05-git.pptx")
print("kész:", len(d.prs.slides), "dia")
