#!/usr/bin/env python3
"""A 11. modul diasora: Mobil – PWA és natív alkalmazás."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 11. modul")

d.cimdia("Mobil: a progresszív webalkalmazástól a natív appig", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 11. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/11-mobil.html\nGyakorlat: {WEB}/gyakorlat/laborok/11-mobil.html\nMintamegoldás: rendezvenynaptar, m11-start → m11-kesz; 8. pull request; SPEC 005, ADR-0009.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár telepíthető webalkalmazást, Expo-alkalmazást és push-értesítést kap.")
for i, (a, b) in enumerate([("01", "Web, PWA vagy app?"), ("02", "PWA a webes felületből"), ("03", "Natív alkalmazás Expóval"), ("04", "Értesítés és közzététel"), ("05", "Tesztelés mobilon")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["mobilutat választ az igényhez", "PWA-t készít tesztelt stratégiával", "Expo-alkalmazást épít és tesztel", "push-értesítést tervez a szerveren", "felismeri az elavult API-t"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "A gomb ott volt – a teszt mégsem találta", """Az első mobil tesztek fele bukott, pedig a kód jó volt: a tesztkönyvtár 14-es változatában a render és az érintés aszinkron lett, a tesztek pedig a régi írásmóddal készültek – ahogy az ágens ismerte. Ugyanekkor: az Expo csomagtelepítője nem érte el a szerverét, és kiderült, hogy a push Expo Go-ban már nem próbálható ki.""",
               lead="A mobil eszközei gyorsabban változnak, mint a róluk szóló tudás.")
d.nagyszamok(s, [("4 / 8", "bukó teszt elsőre", "egyik sem a logikában"), ("58", "Expo SDK", "2026. október, React Native 0.88"), ("3", "mobilút", "web, PWA, natív – mind a hármat használjuk")], y=2.3, h=2.7)
d.kulcs(s, "Elavult API gyanújánál a telepített változat dokumentációja dönt, nem az ágens emlékezete.", y=5.3)

d.szakasz("01", "Web, PWA vagy app?", "Melyik mobilút illik az igényhez?",
          ["Összeveti a három utat", "Kérdések sorával választ", "Több utat is bejárhat egyszerre"], "Szakasznyitó.")

s = d.tartalom("01 · Választás", "Kérdésről kérdésre", """Egy pillantás: reszponzív web. Rendszeres olvasás, hálózat nélkül is: PWA. Megbízható értesítés, áruházi jelenlét: natív alkalmazás. Az iOS a webes pusht csak a kezdőképernyőre tett webalkalmazásnak adja, felhasználói műveletre – a látogatók többségének ez túl sok lépés. A rendezvénynaptár mindhárom utat használja (ADR-0009).""")
d.kep(s, str(KEP / "mobil-valasztas.png"), y=2.0, h=3.4)
d.kulcs(s, "React Native + Expo: a React- és TypeScript-tudás átvihető; a felületi elemek mások.", y=5.65)

d.szakasz("02", "PWA a webes felületből", "Hogyan lesz a webhely telepíthető és hálózat nélkül olvasható?",
          ["Manifestet ír a telepíthetőséghez", "Tesztelt gyorsítótár-stratégiát készít", "Személyes adatot nem gyorsítótáraz"], "Szakasznyitó.")

s = d.tartalom("02 · Stratégia", "Mit kezel a service worker – és mit nem", """Telepíthetőség (Chromium): HTTPS, manifest névvel, 192 és 512 képpontos ikonnal, kezdőcímmel, megjelenítési móddal. iOS-en nincs felajánlás: Safari-menüből. A stratégia tiszta függvényekben, egységtesztekkel; a gyorsítótár neve építésenként változik, a sw.js no-cache.""")
d.tablazat(s, ["Kérés", "Stratégia"], [["az alkalmazás oldalai", "hálózat előbb, tartalék: index.html"], ["/assets/ (hashelt)", "gyorsítótár előbb"], ["nyilvános lista, témák, campusok", "hálózat előbb, tartalék: utolsó válasz"], ["bejelentkezett és módosító kérés", "érintetlen (NFR-03)"]], y=2.7, oszlop=[5.6, 5.85], meret=13, sormag=0.52)
d.kulcs(s, "Hálózat nélkül szöveges jelzés; a böngészős teszt kikapcsolja a hálózatot és újratölt.", y=5.4)

d.szakasz("03", "Natív alkalmazás Expóval", "Mit veszünk át a webből – és mit nem?",
          ["Szűk hatókörű alkalmazást épít", "A web gondolkodását viszi át, nem a kódját", "SDK-hoz illő függőségeket használ"], "Szakasznyitó.")

s = d.tartalom("03 · Felépítés", "Két nézet, nyilvános API, bejelentkezés nélkül", """Expo SDK 58: lista campusszűrővel, részletek, követés. Navigációs könyvtár nélkül. Átkerül: Europe/Budapest időzóna, szöveges állapot, hozzáférhetőség (accessibilityRole, 44 pontos érintési felület, 16 pontos szöveg). A követett rendezvények az eszközön (AsyncStorage), személyes adat nélkül.""")
d.kartyak(s, [("Lista", ["közelgő nyilvános rendezvények", "campusszűrő – a felirat is mondja", "„Követed” jelzés"]), ("Részletek", ["időpont Budapest zónában", "helyszín, szervező, téma", "Követem / Követés megszüntetése"]), ("Függőség", ["npx expo install", "vagy bundledNativeModules.json", "**nem a legfrissebb változat**"])], y=2.6, h=2.7, szin=[KEK, NARANCS, ZOLD], meret=12.5)

s = d.tartalom("03 · Futó eset", "Amit a mobil tesztek elsőre mutattak", """1. RNTL 14: render és fireEvent aszinkron – await kell. 2. jest.spyOn nem helyettesítette a modult – jest.mock. 3. A tároló tartalma átöröklődött a tesztek között – ürítés minden teszt előtt. 4. Figyelmeztetés: a SafeAreaView elavult – react-native-safe-area-context.""",
               lead="Egyik sem a logikában: mindegyik az eszközök változásából.")
d.kod(s, "src/App.test.tsx (részlet)", ["beforeEach(async () => {", "  jest.clearAllMocks();", "  await AsyncStorage.clear();", "});", "…", "await render(<App />);", 'await fireEvent.press(await screen.findByText("Nyílt nap"));', 'await fireEvent.press(screen.getByRole("button", { name: "Követem" }));'], y=2.5, h=2.9, meret=12)
d.oldalkartya(s, "Mintaprompt", ["nézd meg a telepített változat változásnaplóját", "idézd a vonatkozó sort", "tesztet ne gyengíts – írd át"], y=2.5, h=2.9)

d.szakasz("04", "Értesítés és közzététel", "Hogyan jut el az értesítés a telefonra – és az alkalmazás az áruházba?",
          ["Végigköveti a push útját", "Kezeli a nyugtákat és az érvénytelen tokent", "Közzétételi tervet készít"], "Szakasznyitó.")

s = d.tartalom("04 · Push", "Egy értesítés útja", """Token a kérés törzsében, nem az URL-ben. Lemondás vagy időpont-, helyszínváltozás: üzenet a kimenő push-sorba, ugyanabban a tranzakcióban (ADR-0005 mintájára). A munkás legfeljebb 100 üzenetet küld kérésenként; a jegy azonnal jön, a nyugta 15 perc után; DeviceNotRegistered esetén a token feliratkozásai törlődnek.""")
d.kep(s, str(KEP / "push-folyamat.png"), y=1.95, h=3.6)
d.kulcs(s, "A token eszközt azonosít: csak addig tároljuk, amíg a követéshez kell.", y=5.75)

s = d.tartalom("04 · Buktatók", "Expo Go és áruházak", """Az Expo Go az SDK 53 óta nem támogatja a pusht: fejlesztői build kell. A közzététel: EAS Build (aláírás, kulcsok) és EAS Submit; Apple- és Google-fejlesztői fiók. A Google Play a 2023. november 13. után létrehozott magánfiókoknál zárt tesztet kér: legalább 12 tesztelő, 14 napig folyamatosan.""")
d.kartyak(s, [("Fejlesztés", ["Expo Go: gyors, de push nélkül", "fejlesztői build: push is", "**a token lekérése hibatűrő**"]), ("Közzététel", ["intézményi fejlesztői fiók", "EAS Build és Submit", "**adatkezelési nyilatkozat**"]), ("Google Play", ["új magánfiók: zárt teszt", "12 tesztelő, 14 nap", "**ezért intézményi fiók**"])], y=2.6, h=2.7, szin=[KEK, NARANCS, ZOLD], meret=12.5)

d.szakasz("05", "Tesztelés mobilon", "Milyen szinteken ellenőrizhető egy mobilalkalmazás?",
          ["A tesztpiramist mobilra alkalmazza", "Valódi eszközön ellenőriz", "Tudja, mit nem lát az ágens"], "Szakasznyitó.")

s = d.tartalom("05 · Szintek", "A tesztpiramis mobilon", """Egységteszt: API-kliens, időformázás, service worker döntései. Komponensteszt: szerep, felirat, szöveg szerint, helyettesített hálózattal és tárolóval. Böngészős végponttól végpontig: PWA offline. Valódi eszköz: push, engedélykérés, érintési felület, felolvasó – ember, ellenőrzőlistával.""")
d.tablazat(s, ["Szint", "Eszköz", "A rendezvénynaptárban"], [["egység", "Jest, Vitest", "api, ido, strategia"], ["komponens", "React Native Testing Library", "App: lista, követés, hiba"], ["végponttól végpontig", "Playwright", "PWA: offline újratöltés"], ["valódi eszköz", "telefon, felolvasó", "push, VoiceOver, TalkBack – kézi"]], y=2.7, oszlop=[2.6, 3.9, 4.95], meret=12.5, sormag=0.5)
d.kulcs(s, "Az ágens nem látja a képernyőt: képernyőkép és ember kell.", y=5.3)

s = d.tartalom("Zárás", "A módszer hat lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Igényből indulj", "web, PWA, natív"), ("2 PWA tesztelten", "nincs személyes adat a tárban"), ("3 Szűk natív app", "nyilvános API"),
       ("4 Push sorból", "nyugta, érvénytelen token"), ("5 Közzététel tervvel", "intézményi fiók"), ("6 Szintenként tesztelj", "valódi eszközön is")]
d.folyam(s, lep[:3], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[3:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Ugyanaz a tudás, más eszközök – és a dokumentáció a mai változatról szóljon.", y=5.6)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. Egy pillantás – web; rendszeres, offline – PWA; értesítés, áruház – natív. 2. HTTPS, manifest név, ikonok, kezdőcím, megjelenítés. 3. Személyes adat. 4. A név a tartalomból képzett. 5. Napló, proxy. 6. Átvétel kontra kézbesítés; a token törlése. 7. SDK 53 óta nincs push Expo Go-ban. 8. Képernyő, valódi eszköz.""")
d.oldalkartya(s, "Gondold végig", ["Web, PWA vagy natív?", "Mitől telepíthető?", "Mit nem kezel a service worker?", "Miért tárolható az /assets/?", "Miért a törzsben a token?", "Jegy vagy nyugta?", "Miért nem Expo Go?", "Mit nem lát az ágens?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/11.html", y=5.8)

s = d.tartalom("Zárás", "A 11. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/11-mobil.html · Kiindulás: m11-start · Minta: m11-kesz", lead="Öt feladat a specifikációtól a közzétételi tervig.")
d.kartyak(s, [("1 SPEC 005", ["interjú, feltételezések"]), ("2 PWA", ["manifest, offline teszt"]), ("3 Expo", ["lista, követés, tesztek"]), ("4 Push", ["sor, nyugta, törlés"]), ("5 Közzététel", ["fiók, nyilatkozat, zárt teszt"])], y=1.95, h=2.6, meret=12.5, cimmeret=13.5)
d.kulcs(s, "Leadandó: zöld CI (mobil feladattal), offline PWA-teszt, egyoldalas közzétételi terv.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["MDN: Making PWAs installable · web.dev: Learn PWA (2026)", "WebKit: Web Push for Web Apps on iOS and iPadOS (2023)",
     "Expo: SDK 58 kiadási jegyzet; Send notifications with the Expo Push Service; Push notifications FAQ (2026)", "Google Play Console Help: App testing requirements for new personal developer accounts (2026)",
     "Mintaprojekt: specs/005-mobil, docs/adr/0009-mobil.md, web/src/pwa, mobile/, api/app/push_kuldes.py (m11-kesz)"], meret=13, ter=5)

d.ment(KI / "11-mobil.pptx")
print("kész:", len(d.prs.slides), "dia")
