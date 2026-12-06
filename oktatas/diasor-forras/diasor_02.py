#!/usr/bin/env python3
"""A 2. modul diasora: A nyelvi modell, a prompt és a kontextus."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 2. modul")

d.cimdia("A nyelvi modell, a prompt\nés a kontextus", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 2. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/02-modell-prompt.html\nGyakorlat: {WEB}/gyakorlat/laborok/02-modell-prompt.html\nA futó eset a rendezvénynaptár tárolója: CLAUDE.md, a specifikációs interjú skillje, az MCP-szerver utasításai.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz a modell működésétől a prompt-gyorsítótárig. Minden szakaszban rossz és jó mintapromptot is látunk, a rendezvénynaptár valódi fájljain.")
for i, (a, b) in enumerate([("01", "A modell működése négy lépésben"), ("02", "A jó prompt elemei és a technikák"), ("03", "Kontextusmérnökség"), ("04", "Ellenőrizhető kimenet és biztonság"), ("05", "A gyorsítótár és a sorrend")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["elmagyarázza a tokent, a kontextusablakot és az erőfeszítési szintet", "promptot ír a hét (+1) elem szerint", "tisztán tartja a kontextust", "ellenőrizhető kimenetet kér", "gyorsítótár-barát sorrendet tervez"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Ugyanaz a mondat, két eredmény", """Két csapattag ugyanazt kéri: „Ha egy rendezvényt lemondanak, értesítsd a kommunikációs munkatársakat.” Az egyik friss munkamenetben, a specifikációra hivatkozva és ellenőrzést kérve; a másik egy délelőtt óta tartó munkamenet végén, három másik feladat, két elvetett megoldás és sok tesztkimenet után. Az első a kimenő soron át küld és teszttel bizonyít; a második közvetlenül hívja a levelezőszervert, és bizonyíték nélkül állítja, hogy minden zöld.""",
               lead="A különbség nem a modellen múlik, hanem azon, mit látott a kérés pillanatában.")
d.kartyak(s, [("Friss munkamenet", ["tiszta kontextus, CLAUDE.md", "hivatkozás a specifikációra", "ellenőrzés: make gyors", "", "**Kimenő sor, teszt, bizonyíték.**"]),
              ("Hosszú munkamenet", ["három korábbi feladat", "két elvetett megoldás", "sok ezer sor kimenet", "", "**Közvetlen SMTP, állítás bizonyíték nélkül.**"])], y=2.55, h=2.75, szin=[ZOLD, NARANCS], meret=13)
d.kulcs(s, "A kontextus a legszűkösebb erőforrás – és a sorrendje is számít.", y=5.55)

d.szakasz("01", "A modell működése", "Mi történik a kérés és a válasz között?",
          ["Elmagyarázza a tokent és a kontextusablakot", "Tudja, miért valószínűségi a generálás", "Beállítja az erőfeszítési szintet"], "Szakasznyitó.")

s = d.tartalom("01 · Négy lépés", "Token, kontextus, generálás, kimenet", """A token a legkisebb feldolgozási egység: szó, szórész, karakter vagy bájt. A kontextusablak a modell munkamemóriája – rendszerprompt, eszközök, üzenetek, eszközeredmények és a saját válasza együtt; a jelenlegi modellek többségénél egymillió token. A modell a következő token eloszlásából választ; nulla hőmérsékleten sem teljesen determinisztikus. Két kérés között semmire sem emlékszik: a Claude Code minden kérésnél a teljes kontextust küldi.""")
d.kep(s, str(KEP / "modell-mukodes.png"), y=1.85, h=3.75)
d.kulcs(s, "Ami nincs a kontextusban, azt a modell a legvalószínűbb mintával pótolja.", y=5.75)

s = d.tartalom("01 · Gondolkodás", "Az erőfeszítési szint, nem a hangos szavak", """Az adaptív gondolkodásnál a modell maga dönti el, gondolkodik-e és mennyit; ezt az erőfeszítési szint irányítja. Ez nem tokenkeret, hanem viselkedési jelzés, és a válasz minden tokenjére hat, az eszközhívásokra is. A régi budget_tokens mód elavult. A Claude Code-ban: /effort, --effort, beállítás; egyetlen fordulóra az ultrathink. A „think hard” közönséges szöveg. A gondolkodás tokenjeit kimeneti tokenként számlázzák.""")
d.tablazat(s, ["Szint", "Mire való (Anthropic)"], [["low", "egyszerű feladat, legolcsóbb – például alágensek"], ["medium", "egyensúly; az Opus 5.5 és a Haiku 5.5 alapértelmezése"], ["high", "összetett érvelés, nehéz kódolás; a legtöbb modell alapértelmezése"], ["xhigh", "hosszú ágensmunka, kódolás"], ["max", "a legmélyebb elemzés, korlát nélküli tokenköltéssel"]], y=1.95, oszlop=[1.8, 9.65], meret=13, sormag=0.5)
d.kulcs(s, "Modellt és szintet a munkamenet elején válassz – a váltás a gyorsítótárat is érinti.", y=5.35)

d.szakasz("02", "A jó prompt", "Mitől lesz egy kérés egyértelmű egy kiváló, de új munkatárs számára?",
          ["Megírja a hét (+1) elemet", "Kiválasztja a feladathoz illő technikát", "Rossz promptot jobbá alakít"], "Szakasznyitó.")

s = d.tartalom("02 · Elemek", "A hét (+1) elem", """A könyv rendszerezése az Anthropic útmutatója alapján. Az útmutató próbája: ha egy, a feladatot nem ismerő kolléga elakadna a promptodon, a modell is el fog. A (+1) a legfontosabb: lefuttatható ellenőrzés és bizonyíték – nem kijelentés.""")
d.tablazat(s, ["Elem", "Kérdés", "A rendezvénynaptárban"], [["Szerep", "kinek a szemével?", "a projekt fejlesztője, a szabályai szerint"], ["Cél", "mit és miért?", "értesítés lemondáskor – a kommunikáció időben tudjon róla"], ["Kontextus", "mit nem olvashat ki a kódból?", "ADR-0005: kimenő sor; NFR-03"], ["Feladat", "pontosan mit tegyen?", "bukó teszt, aztán javítás"], ["Formátum", "milyen alakban?", "commit REQ-hivatkozással"], ["Korlátok", "mit nem szabad?", "közvetlen SMTP-hívás tilos"], ["Példák", "minta a formára", "három valódi commitüzenet"], ["+1 Ellenőrzés", "honnan tudjuk, hogy kész?", "make gyors – a kimenettel"]], y=1.95, oszlop=[2.1, 3.6, 5.75], meret=12, sormag=0.42)

s = d.tartalom("02 · Rossz és jó", "Konkrét kérés: hely, tünet, elvárt eredmény", """A Claude Code útmutatója szerint a konkrét prompt megnevezi a fájlt, leírja a tünetet és kimondja, mit jelent a „javítva” – ez többnyire egy javítási kört takarít meg. Felfedező kérdésnél a homályos prompt is rendben van.""")
d.kod(s, "Gyenge", ["Javítsd ki a bejelentkezési hibát."], y=1.95, w=11.45, h=0.95, meret=12.5)
d.kod(s, "Jobb", ["A bejelentkezés utáni visszairányítás külső oldalra visz, ha a cél", "fordított perjellel kezdődik (OWASP A01). Nézd meg az api/app/oidc.py", "visszairányítását. Előbb bukó teszt ilyen bemenettel, aztán javíts: csak", "saját útvonalra lehessen visszairányítani. Commit: REQ-050.", "A végén futtasd: make gyors, és mutasd a kimenetét."], y=3.05, w=11.45, h=2.45, meret=12.5)
d.kulcs(s, "Hely + tünet + elvárt eredmény + ellenőrzés.", y=5.7)

s = d.tartalom("02 · Technikák", "Tizenkét bevált technika", """Mindegyik az Anthropic dokumentációjának egy ajánlására épül. Két számszerű részlet: a hosszú anyag elöl, a kérdés a végén – a tesztekben akár 30% javulás; a példákból 3–5, <example> címkében. Elavult: a csupa nagybetűs kiemelés és a „ne add fel” biztatás.""")
d.tablazat(s, ["Forma és szerkezet", "Gondolkodás és anyag", "Munkafolyamat"], [["Szerep", "Gondolkodási tér (effort)", "Láncolás"], ["Közvetlen utasítás", "Idézés előbb", "Értékelő–javító kör"], ["Indoklás", "Strukturált kimenet", "Interjú"], ["XML-szerkezet", "Példák (3–5)", "Metaprompt"]], y=2.15, oszlop=[3.8, 3.85, 3.8], meret=13.5, sormag=0.55)
d.kulcs(s, "Hosszú anyag elöl, kérdés a végén – a minőségnek és a gyorsítótárnak is jó.", y=5.2)

s = d.tartalom("02 · Futó eset", "A specifikációs interjú is prompt", """A /fejlesztoi-keszlet:spec-interview skill szövegén mind a nyolc elem látszik. Kontextus: projektleírás, alapelvek, CLAUDE.md. Korlát: felderítés közben nem módosít. Technika: interjú, legfeljebb négy kérdés körönként. Formátum: SPEC-sablon, REQ, EARS, Given–When–Then. Tartalmi korlát: üzleti szabályt nem talál ki. Ellenőrzés: nem ír kódot, független átnézést és új munkamenetet javasol.""")
d.folyam(s, [("1 Bemenet", "projektleírás, alapelvek, CLAUDE.md"), ("2 Felderítés", "csak olvasva"), ("3 Interjú", "≤ 4 kérdés körönként"), ("4 SPEC.md", "sablon, REQ, EARS; nyitott kérdések"), ("5 Zárás", "kód nélkül; spec-review, új munkamenet")], y=2.05, h_fej=0.62, h_test=1.45, meret=12)
d.kulcs(s, "„Ami nem tőlem jön, az nyitott kérdés, felelőssel.”", y=4.5)

d.szakasz("03", "Kontextusmérnökség", "Mi minden kerül a modell elé – és mi rontja a választ?",
          ["Felismeri a kontextusromlás tüneteit", "Rövid, ellenőrizhető CLAUDE.md-t ír", "Alkalmazza a /clear, a /compact és az alágens fogását"], "Szakasznyitó.")

s = d.tartalom("03 · Romlás", "Több kontextus nem jobb kontextus", """Anthropic (2025. szeptember): a kontextus véges, csökkenő határhasznú erőforrás; cél a legkisebb, nagy jelértékű tokenhalmaz. Az Anthropic dokumentációja: a tokenek számával romlik a pontosság és a felidézés (context rot). Chroma (2025. július): a modellek nem egyenletesen használják a kontextust; egyetlen zavaró részlet is ront; a tömör prompt jobb a teljes előzménynél.""")
d.nagyszamok(s, [("18", "nyelvi modellen mérte a Chroma a kontextusromlást", "Hong–Troynikov–Huber 2025"), ("< 200", "sor az ajánlott CLAUDE.md-terjedelem; az importok is betöltődnek", "Claude Code: memory"), ("1–2 ezer", "token az alágens tipikus összefoglalója", "Anthropic: context engineering")], y=1.95, h=3.0)
d.kulcs(s, "A nyitó eset hosszú munkamenete: a zaj versenyez a lényegért.", y=5.25)

s = d.tartalom("03 · CLAUDE.md", "Állandó kontextus: csak az, amit a kód nem mond el", """A rendezvénynaptár CLAUDE.md-je az indító tárolóban rövid volt; a modulok során nagyjából nyolcvan sorra nőtt, két importtal. Minden sora minden feladatnál figyelmet köt le. Ami csak a kód egy részére vonatkozik: .claude/rules/ paths: szűrővel; ritkán kellő eljárás: skill. Ami kivételt nem tűr: horog vagy tiltó szabály.""")
d.kod(s, "Gyenge sor", ["- Írj tiszta, jól tesztelt, biztonságos kódot."], y=2.3, h=0.95)
d.kod(s, "Jobb sorok", ["- Gyors kör: `make gyors` · PR előtt:", "  `make ellenorzes` és `make e2e`", "- Értesítés csak az `Ertesito` interfészen át,", "  a kérés tranzakciójában (ADR-0005)"], y=3.4, h=2.05)
d.oldalkartya(s, "A CLAUDE.md-be való", ["ellenőrző parancsok", "megtévesztő helyek a kódban", "a tárolón kívüli döntések", "amit kétszer kellett javítani"], y=2.3, h=3.15)

s = d.tartalom("03 · Fogások", "Mit tegyünk, ha romlik a kontextus?", """A Claude Code dokumentációja szerint. A mai modellek egymillió tokenes ablaka és az automatikus tömörítés miatt a kontextus ritkán fogy el – a fókuszált kontextus mégis jobb választ ad és kevesebbe kerül.""")
d.folyam(s, [("/clear", "független feladatok között"), ("Új prompt", "két sikertelen javítás után, a tanulságokkal"), ("/compact", "célzottan: mit tartson meg"), ("Alágens", "felderítés saját kontextusban, összefoglaló vissza"), ("Skill, szabály", "ritka tudás igény szerint")], y=1.95, h_fej=0.62, h_test=1.5, meret=12, szinek=[KEK, KEK, TURKIZ, TURKIZ, ZOLD])
d.kulcs(s, "Harmadik javítás helyett tiszta lap: a kudarcok is a kontextusban maradnak.", y=4.45)

d.szakasz("04", "Ellenőrizhető kimenet és biztonság", "Hogyan bízhatunk egy valószínűségi gép válaszában?",
          ["Idézetet, forrást és „nem tudom”-ot kér", "Futtatott ellenőrzést és bizonyítékot vár", "A megbízhatatlan szöveget adatként kezeli"], "Szakasznyitó.")

s = d.tartalom("04 · Hallucináció", "Forrás, idézet, „nem tudom” – és futtatás", """Anthropic: engedjük meg a „nem tudom”-ot; hosszú anyagnál előbb szó szerinti idézet; minden állításhoz forrás, és amihez nincs, azt vonja vissza. OWASP LLM09: a modell nem létező vagy nem biztonságos könyvtárat is javasolhat. Kódban a legerősebb ellenőrzés a futtatás: a parancs és a kimenete a bizonyíték.""")
d.kod(s, "Jobb kérdés a kódbázisról", ["Melyik függvény kezeli a rendezvények", "archiválását? Csak a tároló alapján válaszolj:", "előbb keress (grep), nyisd meg a fájlt, add meg", "a fájlt, a függvényt és a sorokat szó szerint.", "Ha nincs ilyen funkció, mondd ki, hogy nem", "találtad, és írd le, mire kerestél."], y=2.35, h=3.0)
d.oldalkartya(s, "Haladó fogások", ["ugyanaz a prompt többször, összevetve", "csak a megadott anyagra szorítva", "megnyitatlan kódról nincs találgatás"], y=2.35, h=3.0)

s = d.tartalom("04 · Injektálás", "Az adat nem utasítás", """OWASP LLM01:2025: közvetlen – a felhasználó promptja; közvetett – külső forrás (weboldal, fájl, issue, napló) tartalma hat utasításként. Ágensnél a közvetett a veszélyesebb. Enyhítés: korlátozott szerep, rögzített kimenet, elkülönített és megjelölt külső tartalom, legkisebb jogosultság, emberi jóváhagyás, támadó szemű próba.""")
d.tablazat(s, ["Réteg a rendezvénynaptárban", "Mit tesz"], [["Alapelvek, 7. pont", "az ágensnek nincs éles adata és telepítési joga"], ["MCP-szerver (SPEC 006, REQ-504)", "csak olvas; utasításai szerint a leírás adat, nem utasítás"], ["CLAUDE.md, biztonság", "issue, PR, napló, rendezvényleírás, weboldal: adat"], ["Prompt", "<rendezveny> címke; gyanús szöveg jelzése, végrehajtás nélkül"], ["Kézi mód, horgok", "fájlírás és parancs előtt emberi jóváhagyás"]], y=2.45, oszlop=[4.2, 7.25], meret=12.5, sormag=0.5)
d.kulcs(s, "A védekezés lényege: ha egyszer engedelmeskedik, se okozhasson kárt.", y=5.65)

d.szakasz("05", "A gyorsítótár és a sorrend", "Miért olcsóbb és gyorsabb a jól rendezett kontextus?",
          ["Elmagyarázza az előtag-alapú gyorsítótárat", "Tudja, mi érvényteleníti", "Elöl a változatlant, a végén a változót teszi"], "Szakasznyitó.")

s = d.tartalom("05 · Gyorsítótár", "Előtag-alapú, pontos egyezéssel", """Sorrend: eszközök → rendszerprompt → üzenetek; egy szint változása utána mindent érvénytelenít. Írás: 1,25× (5 perc) vagy 2× (1 óra); olvasás: 0,1× (Opus 5.5, Sonnet 5.5: 0,05×). Claude Code-ban érvénytelenít: modellváltás, a legtöbb modellnél az erőfeszítés váltása, gyors mód, tömörítés. Megtartja: fájlszerkesztés, skill hívása, /rewind. A CLAUDE.md közbeni átírását az ágens csak /clear után látja.""")
d.kep(s, str(KEP / "kontextus-gyorsitotar.png"), y=1.85, h=3.75)
d.kulcs(s, "Modell és erőfeszítés a munkamenet elején; /compact a feladatok közötti szünetben.", y=5.75)

s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Tokenben", "számolj"), ("2 Egy futás", "nem bizonyíték"), ("3 Hét (+1)", "elem"), ("4 Technika", "a feladathoz"),
       ("5 Tiszta kontextus", "/clear, alágens"), ("6 Ellenőrizhető", "forrás, futtatás"), ("7 Adat ≠ utasítás", "legkisebb jog"), ("8 Sorrend", "változatlan elöl")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.0, meret=12.5)
d.folyam(s, lep[4:], y=3.35, h_fej=0.62, h_test=1.0, meret=12.5, szinek=[TURKIZ, TURKIZ, ZOLD, ZOLD])
d.kulcs(s, "Nem a modellel kell többet beszélni, hanem a kontextust kell jobban összeállítani.", y=5.35)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Valószínűségi generálás; ellenőrzés kell. 2. Rendszerprompt, eszközök, CLAUDE.md, emlékezet, skillleírás, fájlok, eredmények, válaszok. 3. Tokenköltés; a „think hard” szöveg. 4. Az ellenőrzés. 5. Dokumentum elöl, kérdés a végén. 6. A hosszal romló pontosság. 7. Amit a kód nem mond el; kivétel nélküli szabály: horog. 8. /clear és új prompt. 9. Idézet, forrás, „nem tudom”. 10. Külső forrásból jövő utasítás. 11. Saját gyorsítótár modellenként; a CLAUDE.md a munkamenet elején töltődik.""")
d.oldalkartya(s, "Gondold végig", ["Miért nem elég egyszer kipróbálni?", "Mi van a kontextusablakban?", "Mit szabályoz az erőfeszítés?", "Melyik a (+1) elem?", "Hová kerül a hosszú anyag?", "Mi a kontextusromlás?", "Mi való a CLAUDE.md-be?", "Mi a teendő két sikertelen javítás után?", "Közvetett injektálás – miért veszélyes?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=13.5)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/02.html", y=5.8)

s = d.tartalom("Zárás", "A 2. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/02-modell-prompt.html · Kiindulás: a rendezvénynaptár main ága, saját ágon · Minta: docs/promptkonyvtar.md", lead="Hat feladat a kontextusleltártól a promptkönyvtárig.")
d.kartyak(s, [("1 Leltár", ["/context, CLAUDE.md és importjai"]), ("2 Öt prompt", ["egy feladat, grep-pel mérve"]), ("3 Hallucináció", ["nem létező funkció"]), ("4 Injektálás", ["rejtett utasítás, kézi mód"]), ("5 Gyorsítótár", ["/usage, modellváltás"]), ("6 Könyvtár", ["docs/promptkonyvtar.md"])], y=1.95, h=2.6, meret=12, cimmeret=13)
d.kulcs(s, "Leadandó: kitöltött mérési táblázat, megfigyelések, saját promptkönyvtár.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Anthropic (2026): Glossary; Context windows; Adaptive thinking; Effort; Prompting best practices; Reduce hallucinations; Prompt caching – platform.claude.com",
     "Anthropic (2026): Best practices; Explore the context window; How Claude remembers your project; Model configuration; Prompt caching; Security – code.claude.com",
     "Rajasekaran, Dixon, Ryan, Hadfield: Effective context engineering for AI agents. Anthropic, 2025",
     "Hong, Troynikov, Huber: Context Rot. Chroma Technical Report, 2025",
     "OWASP GenAI Security Project: LLM01:2025 Prompt Injection; LLM09:2025 Misinformation",
     "Mintaprojekt: CLAUDE.md, docs/alapelvek.md, api/app/mcp_szerver.py, specs/006-biztonsag (REQ-504)"], meret=13, ter=5)

d.ment(KI / "02-modell-prompt.pptx")
print("kész:", len(d.prs.slides), "dia")
