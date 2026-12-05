#!/usr/bin/env python3
"""A 9. modul diasora: Frontend."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 9. modul")

d.cimdia("Frontend: felület React-tel és TypeScripttel", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 9. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/09-frontend.html\nGyakorlat: {WEB}/gyakorlat/laborok/09-frontend.html\nMintamegoldás: rendezvenynaptar, m09-kesz, web/ mappa.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz a kézikönyv szerint; a futó esetben elkészül a rendezvénynaptár webes felülete a 8. modul backendjére.")
for i, (a, b) in enumerate([("01", "Komponensek és állapot"), ("02", "A szerződéstől a felületig"), ("03", "Design system ágenssel"), ("04", "Akadálymentesség"), ("05", "Ellenőrzés felhasználói szemmel")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["helyére teszi az állapotot", "szerződésből generál klienst", "megtervezi a nem boldog utakat", "WCAG 2.2 AA szerint épít", "felhasználói szemmel tesztel"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Szép a bemutatón, használhatatlan a valóságban", """„Készíts egy szép felületet.” – kártyák, árnyékok, ikonok. Aztán: üres mező → a mentés után semmi (a 422-t senki nem dolgozza fel); lassú hálózat → üres képernyő; képernyőolvasó → nincs címke, a hiba csak piros keret; Lisszabon → egy órával korábbi kezdés.
Az ágens a boldog utat rajzolja meg, mert a kérés azt írja le, és mert a képernyőképen az látszik.""",
               lead="A nem boldog utak csak akkor kerülnek bele, ha kérjük, és ha teszt őrzi.")
d.kartyak(s, [("Hiba", ["a szerver 422-es válasza nem jelenik meg"]), ("Betöltés", ["fél percig üres képernyő"]), ("Akadálymentesség", ["nincs címke; a hiba csak szín"]), ("Időzóna", ["a böngésző zónájában számol"])],
          y=1.95, h=2.8, szin=[PIROS, NARANCS, PIROS, NARANCS], meret=14)
d.kulcs(s, "A jó felületet a felhasználó észre sem veszi: tudja, hol van, mit tehet, és mi történt.", y=5.05)

d.szakasz("01", "Komponensek és állapot", "Hol éljen az állapot, és mi az, amit nem kell tárolni?",
          ["Komponensekre bont, az állapotot helyére teszi", "Kerüli a fölösleges effektet", "Kötött időzónában kezeli az időpontot"], "Szakasznyitó.")

s = d.tartalom("01 · Állapot", "Háromféle állapot", """React: komponens = függvény a propokból és az állapotból; adat lefelé, esemény felfelé. A mintaprojekt: Vite, React Router; src/oldalak és src/komponensek.
TanStack Query (gyorsítótár, érvénytelenítés) tudatosan későbbre maradt: kis alkalmazásnál a függőség ára nagyobb – architektúradöntés, mint a 7. modulban.""")
d.kartyak(s, [("Szerveroldali adat", ["rendezvények, felhasználó, médiaigények", "", "**A backend a gazdája; a felület másolata elavulhat.**"]),
              ("Felületi állapot", ["mezők értéke, nyitott párbeszédrész", "", "**Komponensen belül.**"]),
              ("Címben tárolt", ["/?nezet=havi&egyseg=2", "", "**Megosztható, könyvjelzőzhető.**"])], y=1.5, h=3.3, szin=[KEK, TURKIZ, NARANCS], meret=14)
d.kulcs(s, "Ami kiszámítható, azt rajzoláskor számoljuk – nem tároljuk és nem szinkronizáljuk effekttel.", y=5.1)

s = d.tartalom("01 · Időpont", "Budapesti idő, bárhonnan nézzük", """REQ-004: megjelenítés Europe/Budapest zónában. A böngésző alapértelmezésben a saját zónájában számol – a lisszaboni dékán egy órával korábbi kezdést látna.
Megoldás: minden időpont egy modulon (src/ido.ts) megy át; Intl.DateTimeFormat kötött zónával; a datetime-local mező budapesti faliidő, eltolással küldve. A képernyőképek lisszaboni időzónájú böngészőben készültek.""")
d.kod(s, "src/teszt/ido.test.ts (részlet)", ["it(\"AC-004a: az átállás napján 10:00", "    már nyári idő\", () => {", "  expect(budapestiIso(\"2027-03-28T10:00\"))", "    .toBe(\"2027-03-28T10:00:00+02:00\");",
      "  expect(budapestiIso(\"2027-03-28T01:30\"))", "    .toBe(\"2027-03-28T01:30:00+01:00\");", "});"], h=3.4, meret=12.5)
d.oldalkartya(s, "Szabály a CLAUDE.md-ben", ["időpont csak src/ido.ts-en át", "a böngésző zónájára építeni tilos", "az átállás napjára teszt"], h=3.4)

d.szakasz("02", "A szerződéstől a felületig", "Hogyan lesz a jóváhagyott szerződésből típusos kliens, és hogyan jutnak el a hibák a felhasználóig?",
          ["Szerződésből klienst generál", "RFC 9457 hibát mezőnként megjelenít", "Betöltési, üres és hibaállapotot tervez"], "Szakasznyitó.")

s = d.tartalom("02 · Szerződés", "Egy dokumentum, két oldal", """openapi-typescript → schema.d.ts; openapi-fetch → csak a szerződés útvonalai, paraméterei és törzsei hívhatók. A szerződés változását a fordító jelzi a felületen; a backendet a szerződésteszt köti ugyanide.""",
               lead="A két oldal nem egymáshoz, hanem ugyanahhoz a jóváhagyott dokumentumhoz kötött.")
d.kep(s, str(KEP / "szerzodes-felulet.png"), y=1.9, h=3.5)
d.kulcs(s, "Kézzel írt API-típus nincs – a felületi tesztek hamis API-ja is a generált típusokat követi.", y=5.55)

s = d.tartalom("02 · Futó eset", "Amikor a generátor nem indult el", """A friss Vite-sablon a TypeScript 7 natív fordítóját telepítette; a típusgenerátor a TypeScript JavaScript-felületét használja, amely ezzel nem volt elérhető. Az ágens első javaslata: az egész projekt visszaléptetése. A választott megoldás: a generátor saját, TypeScript 6-os környezetben fut.""",
               lead="A „legfrissebb minden” sablon és az ágens csomagjai nem mindig működnek együtt.")
d.kartyak(s, [("Az ágens javaslata", ["a projekt fordítóját régebbire cserélni", "", "**Nagy beavatkozás, minden fájlt érint.**"]),
              ("A választott megoldás", ["pnpm api-tipusok: generátor TS 6-os környezetben", "a projekt marad TS 7-en", "", "**Legkisebb beavatkozás, dokumentálva.**"])], y=1.95, h=3.2, szin=[NARANCS, ZOLD], meret=14)
d.kulcs(s, "A döntés és az oka a web/README.md-ben – a következő fejlesztő (és ágens) is látja.", y=5.4)

s = d.tartalom("02 · Hibák", "Három nem boldog állapot, szerveroldali hibák a mezőnél", """adat(): válaszból adat vagy hiba (RFC 9457 Problema); mezoHibak(): a hibak tömb mezőnkénti szótárrá. A kliensoldali ellenőrzés ugyanazt a szabályt követi, de csak kényelem: a szerver a mérvadó. Fejlesztésben a Vite proxyja: /api → localhost:8000, így a munkamenet-süti működik.""")
d.kartyak(s, [("Betöltés", ["„Betöltés…”, aria-live: a képernyőolvasó is hallja"]), ("Üres", ["„A kiválasztott időszakban nincs nyilvános rendezvény.”"]),
              ("Hiba", ["szöveges üzenet, role=\"alert\"; 409 és 422 a szerver szavaival"]), ("Mezőhiba", ["felelosok.0.email → a Felelősök mező mellett és az összegzésben"])], y=1.5, h=3.2, meret=13)
d.kulcs(s, "A felület csak a használható gombokat mutatja – de a jogosultságot mindig a backend dönti el.", y=5.0)

d.szakasz("03", "Design system ágenssel", "Hogyan kérjünk felületet úgy, hogy ne csak a bemutatón legyen jó?",
          ["Kicsi, közös design systemre épít", "Követelményekkel és korlátokkal kér nézetet", "Képernyőképet használ visszajelzésként"], "Szakasznyitó.")

s = d.tartalom("03 · Prompt", "Mintaprompt: nézet a nem boldog utakkal", """Design system a mintaprojektben: PE-színek CSS-változóként, két betűcsalád, három komponens (Mezo, HibaOsszegzo, AllapotCimke). A CLAUDE.md szerint új nézet ezekből épül. Visszajelzés: képernyőkép – a Claude Code legjobb gyakorlatai szerint vizuális cél és összevetés.""")
d.kod(s, "Mintaprompt (rövidítve)", ["Készítsd el a rendezvény adatlapját a meglévő", "komponensekből és a src/api/kliens.ts-sel.", "REQ-020…027 a SPEC szerint. A műveletek",
      "állapottól és szerepkörtől függenek. Kezeld a", "betöltési, a „nincs ilyen” és a hibaállapotot;", "a 409-et és a 422-t szövegesen mutasd.", "Lemondás: megerősítés párbeszédablak nélkül.",
      "WCAG 2.2 AA; az állapotváltásról a képernyő-", "olvasó is értesüljön. Testing Library + MSW", "tesztek. Ikont és új színt ne vezess be."], h=4.2, meret=11.5)
d.oldalkartya(s, "Amit a „szép felület” kérés nem tesz", ["megnevezi a követelményeket", "felsorolja a nem boldog állapotokat", "korlátozza az eszköztárat", "akadálymentességi szintet kér", "tesztet kér"], h=4.2)

s = d.tartalom("03 · Futó eset", "Az űrlap és az adatlap", "Képernyőkép a mintaprojektből, valódi backenddel (Playwright). Balra: üres beküldés után a hibaösszegzés kap fókuszt; jobbra: a jóváhagyó nézete, visszaküldés kötelező indoklással.")
d.kep(s, str(KEP / "rn-urlap.png"), x=0.95, y=1.35, w=5.6, h=4.4)
d.kep(s, str(KEP / "rn-adatlap.png"), x=6.8, y=1.35, w=5.6, h=4.4)

d.szakasz("04", "Akadálymentesség", "Melyik néhány szabály előzi meg a legtöbb akadálymentességi hibát?",
          ["Szemantikus HTML-t használ, ARIA-t csak ha kell", "Címkét, szöveges hibát, fókuszt ad", "Automatikusan és kézzel is ellenőriz"], "Szakasznyitó.")

s = d.tartalom("04 · WCAG 2.2 AA", "Hat szabály, közös komponensekben", "WCAG 2.2: észlelhető, kezelhető, érthető, robusztus. NFR-02: AA szint. A szabályok egyszer, a közös komponensekben vannak megoldva.")
d.tablazat(s, ["Szabály", "WCAG", "Megoldás a mintaprojektben"], [
    ["Szemantikus HTML előbb", "4.1.2", "button, nav, table felirattal; ARIA csak pótlásra"], ["Minden mezőnek címke", "1.3.1", "Mezo: label + aria-describedby + aria-invalid"],
    ["Szöveges hiba, fókusz", "3.3.1", "HibaOsszegzo fókuszt kap mentéskor"], ["Látható fókusz, ugrás", "2.4.7", "narancs fókuszkeret; „Ugrás a tartalomra”"],
    ["Nem csak szín", "1.4.1", "„Jóváhagyásra vár”, „Elmarad” + áthúzás"], ["Célterület", "2.5.8", "gombok ≥ 44 képpont"]],
    y=1.5, oszlop=[3.3, 1.2, 6.95], meret=12.5, sormag=0.58)
d.kulcs(s, "Az axe a géppel felismerhetőt találja meg – az érthetőséget billentyűzettel és képernyőolvasóval nézzük.", y=5.75)

s = d.tartalom("04 · Futó eset", "A havi nézet: valódi táblázat", "Felirattal (caption) és oszlopfejlécekkel – a képernyőolvasó cellánként megmondja, melyik napnál tartunk. A nézet és a szűrő az URL-ben.")
d.kep(s, str(KEP / "rn-havi.png"), y=1.4, h=4.45)

d.szakasz("05", "Ellenőrzés felhasználói szemmel", "Mit teszteljünk a felületen, és hogyan?",
          ["Szerepkör és felirat szerint tesztel", "Hamis API-t használ a szerződés típusaival", "Képernyőképpel ellenőriz a valódi backenddel"], "Szakasznyitó.")

s = d.tartalom("05 · Tesztek", "Testing Library, MSW, axe", """Testing Library: a teszt úgy használja a felületet, mint a felhasználó – szerepkör és felirat szerint keres. Haszon: nem törik el átszervezéskor, és a hiányzó címkét is jelzi. MSW: a hálózati kéréseket a tesztkörnyezetben fogja el; a válaszok a generált típusokat követik.""")
d.kod(s, "src/teszt/rendezveny.test.tsx (részlet)", ["it(\"AC-024a: indoklás nélkül a visszaküldés", "    el sem indul\", async () => {", "  …", "  await userEvent.click(screen.getByRole(", "    \"button\", { name: \"Visszaküldés a szervezőnek\" }));",
      "  expect(screen.getByText(/indoklás kell/))", "    .toBeInTheDocument();", "  expect(hivas).toBe(0);", "});"], h=3.7, meret=12)
d.oldalkartya(s, "24 felületi teszt", ["időkezelés, DST-nappal", "naptár: lista, havi, szűrő, Elmarad", "űrlap: hiányzó mezők, szerverhibák", "adatlap: szerepkör, 409", "axe három nézeten"], h=3.7)
d.kulcs(s, "A Playwright-szkript a valódi backenddel is végigjátszotta a fő forgatókönyvet – a 12. modulban állandó teszt lesz belőle.", y=5.85)

s = d.tartalom("05 · Futó eset", "Amikor egyetlen teszt sem érte el a hamis API-t", """Tünet: kapcsolódási hiba egy nem létező szerverhez – félrevezető. Ok: a kliens a modul betöltésekor elmentette a fetch-et, az MSW csak később cserélte le. Javítás: egy sor, hívásonkénti feloldás. Második lecke: a kezeletlen kérés beállítását az MSW új főváltozata átnevezte – a régi név csendben hatástalan volt.""",
               lead="A tesztkörnyezet is legyen úgy beállítva, hogy hangosan bukjon el.")
d.kartyak(s, [("1 · Időzítés", ["fetch: (keres) => globalThis.fetch(keres)", "", "**hívásonként feloldva**"]), ("2 · Csendes beállítás", ["onUnhandledFrame: \"error\"", "", "**a nem várt kérés hiba**"])], y=1.95, h=3.0, szin=[KEK, NARANCS], meret=14)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Állapot helye", "szerver, felület, URL; ami számolható, nem tárolt"), ("2 Generált kliens", "kézzel írt API-típus nincs"), ("3 Nem boldog utak", "betöltés, üres, hiba; 422 a mezőnél"), ("4 Időzóna", "egy modul, kötött zóna, DST-teszt"),
       ("5 Kérés korlátokkal", "REQ, állapotok, komponensek, képernyőkép"), ("6 Akadálymentesség", "szemantika, címke, fókusz; axe + kézi"), ("7 Felhasználói szem", "szerepkör szerint; hamis API; hangos bukás")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A felület a backend szerződését mutatja meg az embernek – a hibáival együtt.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Megosztható állapot – az URL része. 2. A szerződés változását a fordító jelzi. 3. A kliens csak kényelem, a szerver a mérvadó. 4. Egy modul, kötött zóna, eltolással küldve. 5. Érthetőség, fókuszsorrend, jsdomban a kontraszt. 6. Felhasználóként keres; nem törik el; a címkehiányt is jelzi.""")
d.oldalkartya(s, "Gondold végig", ["Miért az URL-ben van a naptár nézete és szűrője?", "Mit nyerünk a szerződésből generált típusokkal?", "Miért kell a 422-t is megjeleníteni?", "Hogyan lesz budapesti idő Lisszabonban is?", "Mit nem ellenőriz az axe?", "Miért szerepkör és felirat szerint keres a teszt?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/09.html", y=5.8)

s = d.tartalom("Zárás", "A 9. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/09-frontend.html · Kiindulás: m09-start · Minta: m09-kesz", lead="Hat feladat a projektváztól a képernyőképig.")
d.kartyak(s, [("1 Váz", ["Vite, típusos kliens, proxy"]), ("2 Naptár", ["lista, havi, szűrő, billentyűzet"]), ("3 Űrlap", ["Mezo, HibaOsszegzo, DST"]), ("4 Adatlap", ["műveletek szerepkör szerint"]),
              ("5 Tesztek", ["Testing Library, MSW, axe"]), ("6 Képernyőkép", ["Playwright, Lisszabon, PR"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: zöld make ellenorzes, képernyőkép és kézi akadálymentességi ellenőrzés a pull requestben.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["React dokumentáció (react.dev): Thinking in React; You Might Not Need an Effect", "Vite dokumentáció: server.proxy · openapi-ts: openapi-typescript és openapi-fetch",
     "W3C (2023): Web Content Accessibility Guidelines (WCAG) 2.2 · W3C WAI: ARIA Authoring Practices Guide", "Deque Systems: axe-core",
     "Testing Library: Guiding Principles · Mock Service Worker dokumentáció", "Anthropic: Claude Code best practices (vizuális cél, képernyőkép)",
     "Mintaprojekt: web/ (m09-kesz), web/README.md"], meret=13, ter=5)

d.ment(KI / "09-frontend.pptx")
print("kész:", len(d.prs.slides), "dia")
