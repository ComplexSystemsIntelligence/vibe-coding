#!/usr/bin/env python3
"""A 10. modul diasora: Frontend – felhasználói felület React-tel és TypeScripttel (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/10-frontend.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 10. modul")


def ellenorzo(rovat, kerdes, valaszok, jo, magyarazat, tevkep=""):
    """Ellenőrző dia: egy kérdés a kérdésbankból; a válasz és a magyarázat az előadói jegyzetben."""
    s = d.tartalom(rovat, "Ellenőrizd magad", f"""Kérdezd meg a csoportot, adj fél percet, majd szavaztass.
Helyes válasz: {jo}. {magyarazat}
{tevkep}""", lead=kerdes)
    d.kartyak(s, [("ABCD"[i], [v]) for i, v in enumerate(valaszok)], y=2.1, h=2.6, meret=14, cimmeret=16)
    d.kulcs(s, "A kérdés a fejezet „Ellenőrizd magad” kérdései közül való; a teljes kérdéssor a tesztoldalon.", y=5.2)
    return s


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 10. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Mit csinálsz?", mit, x=0.95, y=2.0, w=11.45, h=3.0, meret=15)
    d.kulcs(s, "Nézd meg a böngészőben is – a kivételes állapotokat szándékosan idézd elő.", y=5.35)
    return s


# 1 Címdia
d.cimdia("Frontend: felhasználói felület\nReact-tel és TypeScripttel", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 10. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/10-frontend.html\nGyakorlat: {LAB}\nKiindulás: m10-start (a 9. modul kész backendje); mintamegoldás: m10-kesz, web/ mappa.")

# 2 Nyitó eset
s = d.tartalom("Nyitó eset", "A szép felület, amely senkinek nem működik", """Ráhangolás: meséld el az esetet, és kérdezd meg: „Ki tapasztalt már ilyet felhasználóként?” Gyűjts két-három példát.
Átvezetés: az ágens azt a helyzetet rajzolja meg, amikor minden rendben megy, mert a kérés ezt írja le. A mai alkalom arról szól, hogyan kérjük és ellenőrizzük a többit is.""",
               lead="„Készíts egy szép felületet.” A bemutatón tökéletes – aztán jönnek a valódi felhasználók.")
d.kartyak(s, [("Üres mező", ["a szerver elutasít, a felület hallgat"]), ("Lassú hálózat", ["fél percig üres képernyő"]),
              ("Képernyőolvasó", ["nincs felolvasható mezőnév, a hiba csak piros keret"]), ("Külföldön", ["egy órával korábbi kezdés: a laptop időzónája"])], y=2.0, h=2.8, szin=[PIROS, NARANCS, KEK, TURKIZ], meret=14)
d.kulcs(s, "A kivételes állapotok, az akadálymentesség és az időzóna csak akkor kerül bele, ha kérjük, és teszt őrzi.", y=5.2)

# 3 Napirend
s = d.tartalom("Napirend", "Öt egység: cél, magyarázat, ellenőrzés, gyakorlás",
               "Mutasd meg a napirendet: minden egység végén egy ellenőrző kérdés és egy gyakorlati feladat jön, azonos sorszámmal. A felület a 9. modul backendjére épül.")
for i, (a, b) in enumerate([("1", "Komponensek és állapot"), ("2", "A szerződéstől a felületig"), ("3", "Felület ágenssel"), ("4", "Akadálymentesség"), ("5", "Felhasználói szemmel írt tesztek")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.0, y, 5.1, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "A végén", ["összegző feladat: végigjátszás a valódi backenddel, képernyőkép, pull request", "tanulási napló", "fejezetteszt"], x=7.8, y=1.5, w=4.6, h=3.8, meret=14)

# ---- 1. egység
d.szakasz("01", "Komponensek és állapot", "Hol éljen az állapot – és miért ezen múlik a felületi hibák jelentős része?",
          ["Komponensekből épít felületet", "Szétválasztja a háromféle állapotot", "Kód előtt állapottervet kér"],
          "Céldia. Kérdezd meg: „Ha elküldöm a barátomnak a naptár hivatkozását, ugyanazt a nézetet látja?” Ebből jön a címben tárolt állapot.")

s = d.tartalom("01 · Elv és hogyan", "Háromféle állapot", """Elv: a komponens a bemenetéből és állapotából írja le, mi jelenjen meg; az adat lefelé, az esemény felfelé. A React-módszer: komponensek → statikus változat → legkisebb állapot → a helye.
Tipikus tévképzet: „minden legyen state, és egy useEffect szinkronizál”. Ami kiszámítható (például szűrt lista), azt rajzoláskor számoljuk.
Ágenssel: a komponensfát és az állapottervet kód előtt kérjük; a TanStack Query bevezetése architekturális döntés.""")
d.kartyak(s, [("Szerveroldali adat", ["a backend a gazdája", "a felület csak másolatot mutat, amely elavulhat"]), ("Felületi állapot", ["űrlapmezők, nyitott párbeszédablak", "a komponensé"]),
              ("Címben tárolt állapot", ["nézet és szűrő: ?nezet=havi&egyseg=2", "megosztható, könyvjelzővel menthető"])], y=1.5, h=3.3, szin=[KEK, ZOLD, NARANCS], meret=14)
d.kulcs(s, "Ami a meglévő állapotból kiszámítható, azt nem tároljuk – rajzoláskor számoljuk.", y=5.1)

ellenorzo("01 · Ellenőrzés", "Mit javasol a React dokumentációja egy szűrt listára, amely a meglévő állapotból kiszámítható?",
          ["rajzoláskor kiszámítani, nem külön állapotban tárolni", "külön állapotban tárolni, useEffecttel szinkronizálni", "a szerveren kiszámítani, és kész listaként lekérni", "a böngésző helyi tárában (localStorage) őrizni"],
          "A", "A fölösleges effekt újrarajzolást és nehezen követhető hibákat okoz.")
gyakorolj(1, "projektváz, komponensek és állapot", ["Vite + React + TypeScript váz, React Router, Vite-proxy az /api-ra", "komponensfa és állapotterv kód előtt, plan módban", "a naptár statikus változata; a nézet és a szűrő az URL-ben"],
          "Élő bemutató: plan módban a „Komponensfa és állapotterv” prompt. Tipikus elakadás: a make web cél még nincs a m10-start Makefile-jában – a feladat 3. lépése veszi fel.")

# ---- 2. egység
d.szakasz("02", "A szerződéstől a felületig", "Hogyan lesz a jóváhagyott szerződésből típusos kliens, és hogyan jutnak el a hibák a felhasználóig?",
          ["Szerződésből klienst generál", "Hibát mezőnként, kivételes állapotot szövegesen mutat", "Időpontot kötött zónában kezel"],
          "Céldia. Kérdezd meg: „Mi történik a felülettel, ha a backend átnevez egy mezőt?” Kézzel írt típusoknál: semmi – egészen futásig.")

s = d.tartalom("02 · Elv", "Egy dokumentum, két oldal", """Elv: openapi-typescript → típusok; openapi-fetch → csak a szerződés útvonalai hívhatók. A szerződés változását a fordító jelzi; a backendet a szerződésteszt köti ugyanide.
Futó eset: a rendezvénynaptárban a generátor a TypeScript 7 natív fordítójával nem indult; az ágens a teljes visszaléptetést javasolta, a választott megoldás szűkebb: a generátor saját TypeScript 6-os környezetben fut. A legkisebb beavatkozást érdemes választani.""")
d.kep(s, str(KEP / "szerzodes-felulet.png"), y=1.45, h=3.6)
d.kulcs(s, "Futó eset: a generátor nem indult – a legkisebb beavatkozás egy saját környezet volt, nem a projekt visszaléptetése.", y=5.35)

s = d.tartalom("02 · Hogyan", "Kivételes állapotok és az időpont a határon", """Minden adatot kérő nézet: betöltés, üres eredmény, hiba – mindhárom szöveges, a képernyőolvasónak is. A szerver egységes hibáiból a mezőhibák a mezők mellé, összegzés a lap tetejére. A kliensoldali ellenőrzés kényelem, nem védelem.
Időpont: egyetlen modul, kötött zóna (Intl.DateTimeFormat timeZone), a bevitt helyi idő eltolással együtt megy el; teszt az átállás napjára. Futó eset: a képernyőképek lisszaboni időzónájú böngészőben készültek.""")
d.kod(s, "Futó eset · src/teszt/ido.test.ts (részlet)", ["it(\"AC-004a: az átállás napján 10:00", "    már nyári idő\", () => {", "  expect(budapestiIso(\"2027-03-28T10:00\"))", "    .toBe(\"2027-03-28T10:00:00+02:00\");",
      "  expect(budapestiIso(\"2027-03-28T01:30\"))", "    .toBe(\"2027-03-28T01:30:00+01:00\");", "});"], h=3.4, meret=12.5)
d.oldalkartya(s, "Három kivételes állapot", ["betöltés – bejelentett szöveg", "üres – értelmes mondat", "hiba – szöveges, azonnal felolvasva", "a promptban kérni kell"], h=3.4)
d.kulcs(s, "A gomb elrejtése sem védelem: a döntést mindig a backend hozza.", y=5.6)

ellenorzo("02 · Ellenőrzés", "Miért kell a felületnek a szerver 422-es válaszát is megjelenítenie, ha kliensoldalon már ellenőriz?",
          ["mert a kliensoldali ellenőrzés kényelem; a szerver a mérvadó, és többet ellenőriz", "mert a kliensoldali ellenőrzés sok böngészőben nem fut", "mert a 422 hálózati hibát jelez", "mert a szerver felülírja a kliens üzeneteit"],
          "A", "A mezőhibák a szerver egységes hibaválaszából a mezők mellé kerülnek.")
gyakorolj(2, "típusos kliens, kivételes állapotok, időzóna", ["típusok generálása a szerződésből; TypeScript 7-gond esetén a legkisebb beavatkozás", "kliens és időmodul teszttel (2027. március 28.)", "a naptár bekötése; hiba, üres és betöltés szándékos előidézése"],
          "Kérd meg a csoportot, hogy állítsa le a backendet, és nézze meg, mit mutat a naptár. Ha üres képernyőt: hiányzik a hibaállapot. Tartalék: git diff m10-start m10-kesz -- web/src/api web/src/ido.ts.")

# ---- 3. egység
d.szakasz("03", "Felület ágenssel", "Hogyan kérjünk felületet úgy, hogy ne csak a bemutatón legyen jó?",
          ["Követelményeket és kivételes állapotokat nevez meg", "A meglévő komponensekre korlátoz", "Képernyőképpel ad visszajelzést"],
          "Céldia. Tegyél fel egy szavazást: „Ki írt már olyan promptot, hogy »legyen szép«?” A következő dia megmutatja, mi hiányzik belőle.")

s = d.tartalom("03 · Elv és hogyan", "Követelmény, korlát, visszajelzés", """Elv: a jó felületkérés megnevezi a követelményeket, felsorolja a kivételes állapotokat, és korlátozza az eszköztárat (meglévő komponensek, nincs új szín és ikon). A design system a közös szókincs; kicsi is lehet.
Visszajelzés: vizuális cél és képernyőkép az ágens saját eredményéről (a Claude Code ajánlott gyakorlata). Ehhez böngészőt kell vezérelnie, a valódi backenddel.
Futó eset: a rendezvénynaptár három közös komponense: Mezo, HibaOsszegzo, AllapotCimke.""")
d.kod(s, "Mintaprompt (rövidítve)", ["Készítsd el a rendezvény adatlapját a meglévő", "komponensekből és a src/api/kliens.ts-sel.", "REQ-020…027 a SPEC szerint. A műveletgombok", "az állapottól és a szerepkörtől függenek.",
      "Kezeld a betöltési, a „nincs ilyen” és a", "hibaállapotot; a 409-et és 422-t szövegesen.", "WCAG 2.2 AA. Testing Library + MSW tesztek.", "Ikont és új színt ne vezess be."], h=3.9, meret=12)
d.oldalkartya(s, "A három elem", ["követelmények azonosítóval", "kivételes állapotok felsorolva", "korlátok: meglévő komponensek", "+ akadálymentességi szint és tesztek ugyanebben a kérésben"], h=3.9)

s = d.tartalom("03 · Futó eset", "Képernyőkép a valódi backenddel", """A rendezvénynaptár űrlapja üres beküldés után (bal) és az adatlap a jóváhagyó szemével (jobb). A képek böngészőautomatizálással, valódi backenddel készültek; az ágens ezeket vetette össze a kért viselkedéssel.
Kérdezd meg: „Mit látunk a bal oldali képen, ami a nyitó esetből hiányzott?” Várt válasz: hibaösszegzés fókusszal, szöveges hibák a mezők mellett.""")
d.kep(s, str(KEP / "rn-urlap.png"), x=0.95, y=1.35, w=5.6, h=4.4)
d.kep(s, str(KEP / "rn-adatlap.png"), x=6.8, y=1.35, w=5.6, h=4.4)

ellenorzo("03 · Ellenőrzés", "Mi a leghasznosabb visszajelzés az ágensnek felületi munkánál?",
          ["vizuális cél és képernyőkép a saját eredményéről", "a hibás elem forráskódjának sorszáma", "a CSS-fájlok mérete és a betöltési idő", "a színek részletes szöveges leírása"],
          "A", "Ehhez az ágensnek böngészőt kell vezérelnie, és a felületet a valódi backenddel kell látnia.")
gyakorolj(3, "űrlap és adatlap ágenssel", ["közös komponensek: Mezo, HibaOsszegzo, AllapotCimke", "űrlap: üres és hibás beküldés; az időpont eltolása a hálózati fülön", "adatlap a mintapromptból; képernyőképes visszajelzés"],
          "Élő bemutató: a „Nézet kérése a betöltési, üres és hibaállapottal együtt” prompt. Bővítés: a másik egység jóváhagyójaként (gtk@pelda.hu) közvetlen fetch hívás a konzolból – a backend 404/403-at ad.")

# ---- 4. egység
d.szakasz("04", "Akadálymentesség", "Mitől használható egy felület billentyűzettel és képernyőolvasóval – és mit tud ebből ellenőrizni a gép?",
          ["Szemantikus HTML-t és címkéket használ", "A fókuszt a figyelemhez igazítja", "Automatikus és kézi ellenőrzést kombinál"],
          "Céldia. Kérj meg valakit, hogy próbálja meg kivetítve, egér nélkül elérni a naptár szűrőjét. Ez a legjobb nyitány.")

s = d.tartalom("04 · Elv és hogyan", "Hat szabály, amely a hibák többségét megelőzi", """WCAG 2.2: észlelhető, kezelhető, érthető, robusztus; a szokásos cél az AA szint.
Tipikus tévképzet: „az ARIA mindent megold”. Előbb natív elem (button, nav, table), ARIA csak a hiányok pótlására.
Az axe-core a géppel felismerhető hibákat találja meg; az érthetőséget és a fókusz logikáját nem – ezért kézi ellenőrzés is kell. A kontrasztot a jsdom nem méri.""")
d.kartyak(s, [("Szemantika", ["előbb natív elem, ARIA csak akkor, ha kell"]), ("Címke", ["minden mezőnek; a hiba szövegesen, a mezőhöz kötve"]), ("Fókusz", ["hibaösszegzésre ugrik; mindig látható"]),
              ("Nem csak szín", ["az állapot szövegesen is"]), ("Értesítés", ["aria-live az új állapotról"]), ("Célterület", ["kényelmesen eltalálható gombok"])], y=1.5, h=3.1, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Automatikus ellenőrzés minden fő nézetre – mellette kézi ellenőrzés billentyűzettel és képernyőolvasóval.", y=4.9)

ellenorzo("04 · Ellenőrzés", "Mit nem tud megítélni az automatikus akadálymentességi ellenőrzés?",
          ["hogy a hibaüzenet érthető-e, és a fókusz sorrendje logikus-e", "hogy minden mezőnek van-e címkéje", "hogy helyes-e az ARIA-használat", "hogy a képeknek van-e alternatív szövege"],
          "A", "Ezért kézi ellenőrzés is kell billentyűzettel és képernyőolvasóval.")
gyakorolj(4, "akadálymentesség", ["a naptár és az űrlap csak billentyűzettel", "a havi nézet valódi táblázat-e?", "akadálymentességi átnézés promptból és axe-ellenőrzés; jegyzet: mit talált a gép, mit csak te"],
          "Képernyőolvasó: macOS VoiceOver (Cmd+F5), Windows Narrátor (Ctrl+Win+Enter) vagy NVDA. Ha nincs mód rá, a billentyűzetes bejárás is sokat mutat.")

# ---- 5. egység
d.szakasz("05", "Felhasználói szemmel írt tesztek", "Mit teszteljünk a felületen, és hogyan, hogy a teszt a használhatóságról is szóljon?",
          ["Szerepkör és felirat szerint keres", "Hamis API-t használ a szerződés típusaival", "A nem várt kérést hibának állítja be"],
          "Céldia. Kérdezd meg: „Mi történik a CSS-osztály szerint kereső teszttel egy átszervezés után?”")

s = d.tartalom("05 · Elv és futó eset", "Testing Library, MSW, és ami félrevezetett", """Elv: a teszt azt ellenőrzi, amit a felhasználó tapasztal; szerepkör és felirat szerint keres – így a hiányzó címkét is jelzi. Az MSW a kéréseket a tesztkörnyezetben fogja el; a kezeletlen kérés legyen hiba.
Futó eset: kezdetben egyetlen teszt sem érte el a hamis API-t – a kliens betöltéskor elmentette a fetch-et. Tünet: kapcsolódási hiba egy nem létező szerverhez. Javítás: hívásonkénti feloldás; a kezeletlen kérés beállítását a könyvtár új főváltozata átnevezte.""")
d.kod(s, "Futó eset · src/teszt/rendezveny.test.tsx (részlet)", ["it(\"AC-024a: indoklás nélkül a visszaküldés", "    el sem indul\", async () => {", "  …", "  await userEvent.click(screen.getByRole(", "    \"button\", { name: \"Visszaküldés a szervezőnek\" }));",
      "  expect(screen.getByText(/indoklás kell/))", "    .toBeInTheDocument();", "  expect(hivas).toBe(0);", "});"], h=3.7, meret=12)
d.oldalkartya(s, "Hangosan bukjon", ["kezeletlen kérés = hiba", "a hamis válasz a generált típusokat követi", "valódi böngészős végigjátszás a backenddel – a 13. fejezetben állandó teszt"], h=3.7)
d.kulcs(s, "Ha a teszt nem találja a mezőt a címkéje alapján, a képernyőolvasó sem fogja.", y=5.85)

ellenorzo("05 · Ellenőrzés", "Miért keressenek a felületi tesztek szerepkör és felirat szerint, nem CSS-osztály szerint?",
          ["mert így nem törnek el átszervezéskor, és a hiányzó címkét is jelzik", "mert a CSS-osztály szerinti keresés lassú", "mert a React futás közben törli a CSS-osztályokat", "mert így kevesebb tesztre van szükség"],
          "A", "A teszt úgy használja a felületet, mint a felhasználó.")
gyakorolj(5, "tesztek felhasználói szemmel", ["Vitest + jsdom + Testing Library + MSW, a kezeletlen kérés hiba", "tesztek a követelmények szerint és axe-teszt", "szándékos hiba: törölt htmlFor – melyik teszt jelez?"],
          "Élő bemutató: a „Felületi tesztek hamis API-val” prompt, majd a htmlFor törlése kivetítve. Tipikus elakadás: kapcsolódási hiba nem létező szerverhez – nézzétek meg, mikor oldja fel a kliens a fetch-et.")

# Módszer
s = d.tartalom("Összefoglalás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából. Kérd meg a csoportot, hogy rendeljék a nyitó eset négy hibáját a lépésekhez (3., 4., 6.).")
lep = [("1 Állapot helye", "szerver, felület, URL; kiszámíthatót nem tárolunk"), ("2 Kliens a szerződésből", "kézzel írt API-típus nincs"), ("3 Kivételes állapotok", "betöltés, üres, hiba; szerverhibák a mezőknél"), ("4 Időpont egy helyen", "kötött zóna, teszt az átállásra"),
       ("5 Felületkérés", "követelmény, korlát, képernyőkép"), ("6 Akadálymentesen", "szemantika, címke, fókusz, axe + kézi"), ("7 Felhasználói szemmel", "szerepkör, felirat, hamis API")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A felület a bemutatón könnyű – a valóságban a kivételes állapotokon és az akadálymentességen dől el.", y=5.6)

# Ismétlés
s = d.tartalom("Ismétlés", "Amire ez a modul épített", """Térközös ismétlés: egy-egy kérdés a korábbi fejezetekből.
Válaszok: 1. a jóváhagyott leírás a mérce, a felület is ehhez igazodik. 2. a jogosultságot a szolgáltatásréteg ellenőrzi, a gomb elrejtése nem védelem. 3. problem+json, mezőhibák listájával. 4. a modell kimenetét ellenőrizhető formában kérjük, bizonyítékkal.""")
d.oldalkartya(s, "Gondold végig", ["8. fejezet: mit jelent a „szerződés előbb” módszer?", "9. fejezet: hol ellenőrizzük a jogosultságot?", "9. fejezet: milyen formában ad hibát a backend?", "2. fejezet: hogyan kérünk ellenőrizhető kimenetet?"], x=0.95, y=1.45, w=11.45, h=4.0, meret=16)

# Összegző feladat
s = d.tartalom("Összegző feladat", "Végigjátszás a valódi backenddel", f"Gyakorlat: {LAB}#sec-labor-10-osszegzo. A napló két saját kérdése: melyik kivételes állapotot vagy akadálymentességi szabályt hagyta ki az ágens; mit talált meg a képernyőkép, amit a tesztek nem.",
               lead="Playwright-szkript a fő forgatókönyvre, lisszaboni időzónájú böngészővel, képernyőképekkel és pull requesttel.")
d.kartyak(s, [("Forgatókönyv", ["létrehozás, beküldés, jóváhagyás, nyilvános naptár"]), ("Időzóna", ["Europe/Lisbon böngésző – budapesti idő a felületen?"]),
              ("Képernyőkép", ["összevetés a kézikönyv ábráival; eltérés vissza az ágensnek"]), ("Pull request", ["kép, kézi akadálymentességi ellenőrzés, MI-közreműködés"])], y=2.0, h=2.6, meret=13, cimmeret=14)
d.kulcs(s, "Találd meg a hibát: effekttel szinkronizált szűrt lista, címke nélküli select, kattintható div – mit javítanál?", y=4.9)

# Források
s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["React dokumentáció (2026): Thinking in React; You Might Not Need an Effect · Vite: Server Options (proxy)",
     "openapi-typescript és openapi-fetch dokumentáció (2026)", "W3C (2023): Web Content Accessibility Guidelines (WCAG) 2.2 · WAI-ARIA Authoring Practices Guide",
     "Deque: axe-core · Testing Library: Guiding Principles · Mock Service Worker dokumentáció",
     "Anthropic (2026): Best practices for Claude Code – vizuális cél és képernyőkép-összevetés",
     "Mintaprojekt: web/, web/README.md (m10-kesz)"], meret=14, ter=6)

d.ment(KI / "10-frontend.pptx")
print("kész:", len(d.prs.slides), "dia")
