#!/usr/bin/env python3
"""A 12. modul diasora: Mobil – PWA és natív alkalmazás (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/12-mobil.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 12. modul")


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevhit):
    """Egy kérdés a kérdésbankból; a válasz és a magyarázat az előadói jegyzetben."""
    betuk = "ABCD"
    jegyzet = (f"Tedd fel a kérdést, adj egy kis gondolkodási időt, és kérj kézfeltartást vagy szavazást. "
               f"Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevhit}")
    s = d.tartalom(rovat, "Ellenőrizd magad", jegyzet, lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.85
        d.doboz(s, 0.95, y, 11.45, 0.7, SZURKE)
        t = d.tb(s, 1.1, y, 0.6, 0.7, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.75, y, 10.5, 0.7, v, anchor=MSO_ANCHOR.MIDDLE, meret=15)
    return s


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=mit)
    d.kulcs(s, f"Gyakorlati útmutató, 12. gyakorlat, {n}. feladat", y=4.6)
    return s


# --- Címdia, nyitó eset, napirend -------------------------------------------
d.cimdia("Mobil: a progresszív webalkalmazástól a natív appig", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 12. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/12-mobil.html\nGyakorlat: {LAB}\nKiindulás: m12-start; mintamegoldás: m12-kesz és a mintaprojekt 8. pull requestje; SPEC 005, ADR-0009.")

s = d.tartalom("Nyitó eset", "Az ötéves útikönyv",
               """Indítsd a kérdéssel: járt-e már valaki úgy, hogy egy régi útikönyv vagy térkép alapján indult el, és a busz már másképp járt? Az útikönyv nem hazudott – csak elavult. Az jár jól, aki a fontos dolgokat a helyszínen ellenőrzi. Vezesd át: a mobilfejlesztésben az ágens tudása ilyen útikönyv – széles, magabiztos, helyenként elavult. A modul végére tudni fogják, mikor és miből ellenőrizzék.""",
               lead="A mobil eszközei gyorsabban változnak, mint a róluk szóló tudás.")
d.kartyak(s, [("Az útikönyv", ["magabiztos és részletes", "öt éve igaz volt", "", "**A helyszínen ellenőrizzük.**"]),
              ("Az ágens", ["magabiztos és széles tudású", "a tanításakor volt igaz", "", "**A telepített változat dokumentációja dönt.**"])],
          y=1.95, h=3.0, szin=[NARANCS, KEK], meret=14.5)
d.kulcs(s, "A kérdés: hogyan jut el a szolgáltatás a telefonra – és hogyan nem kerül elavult tudás a kódba?", y=5.25)

s = d.tartalom("Napirend", "Öt egység", "Mutasd meg a napirendet: minden egység egy tanulási eredmény, ellenőrző kérdéssel és gyakorlati feladattal. A 3. egységben mindenki a saját telefonján próbálja ki az alkalmazást – kérd, hogy legyen náluk telefon az Expo Go alkalmazással.")
for i, (a, b) in enumerate([("1", "Web, PWA vagy natív alkalmazás"), ("2", "PWA a webes felületből"), ("3", "Natív alkalmazás a telefonon"), ("4", "Értesítés és közzététel"), ("5", "Tesztelés mobilon")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Egységenként", ["cél", "rövid magyarázat", "ellenőrző kérdés", "gyakorlati feladat"], x=7.8, y=1.5, w=4.6, h=4.0, meret=15)

# --- 1. egység --------------------------------------------------------------
d.szakasz("1", "Web, PWA vagy natív alkalmazás", "Melyik mobilút illik az igényhez?",
          ["Összeveti a reszponzív web, a PWA és a natív alkalmazás előnyeit és korlátait, és egy adott igényhez választ"],
          "Kérdezd meg: hány alkalmazást telepítettek az elmúlt hónapban, és hány weboldalt nyitottak meg telefonon? A válasz mutatja, miért nem mindig kell natív alkalmazás.")

s = d.tartalom("1 · Választás", "Kérdésről kérdésre", """Reszponzív web: nincs telepítés, azonnal frissül, hálózat nélkül üres. PWA: ugyanaz a webhely manifesttel és service workerrel – telepíthető, hálózat nélkül is olvasható. Natív: áruház, minden képesség, megbízható push; cserébe aláírás és áruházi folyamat. Az iOS a webes pusht csak a kezdőképernyőre tett webalkalmazásnak adja, felhasználói műveletre. A rendezvénynaptár mindhárom utat bejárja (ADR-0009). React Native + Expo: a React- és TypeScript-tudás átvihető.""",
               lead="Egy pillantás: web. Rendszeres olvasás, hálózat nélkül is: PWA. Értesítés és áruház: natív.")
d.kep(s, str(KEP / "mobil-valasztas.png"), y=1.95, h=3.4)
d.kulcs(s, "A három út nem zárja ki egymást – egy szolgáltatás többet is bejárhat.", y=5.6)

ellenorzo("1 · Ellenőrizd magad", "Melyik igényhez illik leginkább a natív alkalmazás?",
          ["egy-egy pillantásnyi, alkalmi használathoz", "hálózat nélküli olvasáshoz, ha a webes kód már megvan",
           "megbízható értesítéshez és áruházi jelenléthez", "ahhoz, hogy minden kiadás azonnal mindenkihez eljusson"], 2,
          "Alkalmi használatra a reszponzív web, hálózat nélküli olvasásra a PWA elég.",
          "„mobilon mindenhez app kell” – a legtöbb igényt a web és a PWA kevesebb munkával kiszolgálja.")
gyakorolj(1, "specifikáció", "Interjú a mobil igényekről; összevetés a SPEC 005-tel: mi feltételezés, és miért nem követelmény?",
          "Hívd fel a figyelmet a mintaprompt mondatára: amit nem mondok ki, azt ne döntsd el.")

# --- 2. egység --------------------------------------------------------------
d.szakasz("2", "PWA a webes felületből", "Hogyan lesz a webhely telepíthető és hálózat nélkül olvasható?",
          ["Telepíthető, hálózat nélkül is olvasható PWA-t készít, úgy, hogy személyes adat ne kerüljön a gyorsítótárba"],
          "Kérdezd meg: mit kezeljen a service worker? A tipikus válasz: mindent, ami GET. Ez a 2. egység fő tévképzete.")

s = d.tartalom("2 · Stratégia", "Mit kezel a service worker – és mit nem", """Telepíthetőség (Chromium): HTTPS, manifest névvel, 192 és 512 képpontos ikonnal, kezdőcímmel, megjelenítési móddal; iOS-en a Safari menüjéből. A stratégia tiszta függvényekben, egységtesztekkel. A gyorsítótár neve építésenként változik, a service worker fájlja gyorsítótár nélkül megy. Hálózat nélkül szöveges jelzés, amelyet a felolvasó is bemond.""",
               lead="A legfontosabb kérdés: mit nem kezel a service worker?")
d.tablazat(s, ["Kérés", "Stratégia"], [["az alkalmazás oldalai", "hálózat előbb, tartalék: a mentett kezdőoldal"], ["hashelt fájlok", "gyorsítótár előbb"],
           ["nyilvános, bejelentkezés nélküli adat", "hálózat előbb, tartalék: utolsó válasz"], ["bejelentkezett és módosító kérés", "érintetlen"]], y=2.1, oszlop=[5.6, 5.85], meret=13, sormag=0.52)
d.kulcs(s, "Engedélylista, nem tiltólista: ami nincs megnevezve, az érintetlen marad.", y=5.0)

ellenorzo("2 · Ellenőrizd magad", "Melyik kérést ne kezelje gyorsítótárral a service worker?",
          ["a nyilvános, bejelentkezés nélküli lista lekérését", "a hashelt JavaScript-fájl letöltését",
           "az alkalmazás egy oldalára navigálást", "a bejelentkezett felhasználó adatait lekérő kérést"], 3,
          "Bejelentkezett és személyes adat nem kerülhet a böngésző gyorsítótárába.",
          "„minden GET-et gyorsítótárazhatunk” – a GET is hozhat személyes adatot.")
gyakorolj(2, "PWA", "Manifest és service worker az Application lapon; újratöltés lekapcsolt hálózattal; a böngészős PWA-teszt.",
          "Élő bemutató: Chrome fejlesztői eszközök, Network → Offline, újratöltés. Tartalék: git diff m12-start m12-kesz -- web/src/pwa")

# --- 3. egység --------------------------------------------------------------
d.szakasz("3", "Natív alkalmazás a telefonon", "Mit veszünk át a webből – és hogyan jut el az alkalmazás a telefonra?",
          ["Expo-alapú alkalmazást épít egy meglévő API-ra, és a fejlesztő gépéről valódi telefonon kipróbálja"],
          "Kérdezd meg: mit jelent a localhost egy telefonon? Sokan a fejlesztő gépére gondolnak – ez a 3. egység fő tévképzete.")

s = d.tartalom("3 · Felépítés", "Szűk hatókör, átvitt gondolkodás", """Kicsi első alkalmazás: két nézet, navigációs könyvtár nélkül, csak a nyilvános API (bejelentkezés nélkül nem kell a munkamenetet átültetni). Átkerül: rögzített időzóna, szöveges állapot, hozzáférhetőség (accessibilityRole, 44 pontos érintési felület). Függőség: npx expo install, vagy az SDK bundledNativeModules listája – nem a legfrissebb változat. A rendezvénynaptárban az Expo 58-as SDK-ja (2026. október).""")
d.kartyak(s, [("Szűk hatókör", ["két nézet", "csak nyilvános API", "**tudatos, a specifikáció kimondja**"]), ("Átvitt gondolkodás", ["Europe/Budapest", "szöveges állapot", "**hozzáférhetőség**"]), ("Függőség", ["npx expo install", "vagy bundledNativeModules", "**nem a legfrissebb**"])], y=1.6, h=2.9, szin=[KEK, NARANCS, ZOLD], meret=13)
d.kulcs(s, "A webből a gondolkodás kerül át, nem a kód.", y=4.85)

s = d.tartalom("3 · A telefon és a gép", "Nem localhost: a gép hálózati címe", """Három szabály. A localhost a telefonon a telefon maga – az API címe a gép hálózati címe (Windows: ipconfig, macOS: ipconfig getifaddr en0), EXPO_PUBLIC_API_CIM változóban; PowerShellben $env:-vel. Ugyanaz a Wi-Fi. Egyetemi hálózaton az eszközök gyakran nem látják egymást: npx expo start --tunnel a kódhoz, az API-hoz közös hálózat, például a telefon hotspotja. Konténerből: alagút, az API Compose-zal; részletek a „Ha elakadsz” függelékben. Az API-t --host 0.0.0.0 kapcsolóval kell indítani.""")
d.kep(s, str(KEP / "telefonos-teszt.png"), y=1.45, h=3.7)
d.kulcs(s, "Ha elakadsz: gyakorlat/fuggelek/ha-elakadsz.html", y=5.4)

ellenorzo("3 · Ellenőrizd magad", "Mit jelent a localhost egy telefonon futó alkalmazásban?",
          ["a fejlesztő gépét", "magát a telefont – a gépet a hálózati címén kell megadni", "az Expo felhőszolgáltatását", "a legközelebbi Wi-Fi-routert"], 1,
          "Az API címe például http://192.168.1.23:8000, a gép saját címével.",
          "„a localhost mindig a fejlesztő gépe” – csak azon a gépen, ahol a program fut.")
gyakorolj(3, "Expo-alkalmazás a saját telefonodon", "Az alkalmazás megépítése, a gép címének megkeresése, indítás bash- vagy PowerShell-változóval, szükség esetén alagúttal.",
          "Számíts rá, hogy egyetemi Wi-Fi-n a gépek nem látják egymást: legyen kész a hotspot és a --tunnel. Járj körbe, és nézd meg, mindenkinél megjelent-e a lista.")

# --- 4. egység --------------------------------------------------------------
d.szakasz("4", "Értesítés és közzététel", "Hogyan jut el az értesítés a telefonra – és az alkalmazás az áruházba?",
          ["Push-értesítést tervez a szerver és az eszköz oldalán, és ismeri az áruházi közzététel lépéseit"],
          "Kérdezd meg: ki juttatja el a push-értesítést a telefonra? Tipikus válasz: a mi szerverünk. Valójában a platform szolgáltatása.")

s = d.tartalom("4 · Push", "Egy értesítés útja", """FCM és APNs, előttük az Expo push szolgáltatása. Token a kérés törzsében, nem az URL-ben. A változás és az üzenet sorba állítása ugyanabba a tranzakcióba tartozik – ugyanaz a kimenő sor, mint a 11. modulban; a küldés a munkásé, legfeljebb 100 üzenet kérésenként. Jegy: az Expo átvette; nyugta 15 perc után: mi lett vele. DeviceNotRegistered: a token feliratkozásai törlődnek. Expo Go az SDK 53 óta nem tud pusht: fejlesztői build kell. Közzététel: EAS Build és Submit; a Google Play új magánfióknál zárt tesztet kér (12 tesztelő, 14 nap) – ezért intézményi fiók.""")
d.kep(s, str(KEP / "push-folyamat.png"), y=1.45, h=3.5)
d.kartyak(s, [("Jegy és nyugta", ["átvette ≠ kézbesítette"]), ("Expo Go", ["nincs push: fejlesztői build"]), ("Közzététel", ["intézményi fiók, adatkezelési nyilatkozat"])], y=5.05, h=0.9, szin=[KEK, PIROS, ZOLD], meret=11.5, cimmeret=12.5)

ellenorzo("4 · Ellenőrizd magad", "Mit jelent az Expo push szolgáltatásának „ok” jegye?",
          ["hogy a felhasználó elolvasta az üzenetet", "hogy a telefon megkapta az üzenetet",
           "hogy az Expo átvette az üzenetet; a kézbesítés eredményét a nyugta mutatja", "hogy a token örökre érvényes"], 2,
          "Az Expo a nyugtát 15 perc után javasolja lekérdezni, és 24 óra után törli.",
          "„ok = megérkezett” – a jegy csak az átvételt igazolja.")
gyakorolj(4, "push a szerveren és közzétételi terv", "Feliratkozás és küldés kimenő sorral és nyugtakezeléssel, helyettesített Expóval; egyoldalas közzétételi terv.",
          "Kérdezd meg a terv megbeszélésénél: melyik lépést nem bíznák ágensre? Várható válasz: az aláírást és a fiók kezelését.")

# --- 5. egység --------------------------------------------------------------
d.szakasz("5", "Tesztelés mobilon", "Milyen szinteken ellenőrizhető egy mobilalkalmazás, és mit nem lát belőle az ágens?",
          ["Mobilfelületet tesztel szintenként és valódi eszközön, és felismeri az ágens elavult válaszát"],
          "Kérdezd meg: mit nem lát az ágens a mobilfelületből? Vezesd rá: a képernyőt és a valódi eszköz szolgáltatásait.")

s = d.tartalom("5 · Szintek és elavult tudás", "A tesztpiramis mobilon", """Egység: API-kliens, időformázás, service worker döntései. Komponens: szerep, felirat, szöveg szerint, helyettesített hálózattal és tárolóval. Böngészős végponttól végpontig: PWA offline. Valódi eszköz: push, engedélykérés, érintési felület, felolvasó – ember, ellenőrzőlistával. Futó eset: a rendezvénynaptár első mobil tesztjeiből négy bukott, egyik sem a logikában – a tesztkönyvtár 14-es változatában a render és a fireEvent aszinkron lett. A telepített változat változásnaplója dönt.""",
               lead="Elavult API gyanújánál: változásnapló, típusok, hibaüzenet – nem az ágens emlékezete.")
d.tablazat(s, ["Szint", "Eszköz", "Mit ellenőriz"], [["egység", "Jest, Vitest", "tiszta logika"], ["komponens", "React Native Testing Library", "a felület viselkedése"],
           ["végponttól végpontig", "Playwright", "PWA hálózat nélkül"], ["valódi eszköz", "telefon, felolvasó", "push, VoiceOver, TalkBack – kézi"]], y=2.05, oszlop=[2.6, 3.9, 4.95], meret=12.5, sormag=0.5)
d.kulcs(s, "Az ágens nem látja a képernyőt: képernyőkép és ember kell.", y=4.75)

ellenorzo("5 · Ellenőrizd magad", "A mobil tesztek egy könyvtárfrissítés után bukni kezdtek, a kód nem változott. Mi az első lépés?",
          ["a bukó tesztek törlése", "a telepített könyvtár változásnaplójának vagy típusainak átnézése",
           "a könyvtár visszaállítása a legrégebbi változatra", "az ágens első javaslatának elfogadása"], 1,
          "Elavult API gyanújánál a telepített változat dokumentációja dönt.",
          "„ha az ágens magabiztos, akkor igaza van” – a magabiztosság nem bizonyíték.")
gyakorolj(5, "tesztek, elavult API és valódi eszköz", "make test-mobil; a változásnapló idézése; nincs gyengített teszt; felolvasó és képernyőkép a telefonon.",
          "Kérd, hogy a git diff kimenetében keressék meg, eltűnt-e expect vagy került-e be skip – ez a tesztgyengítés jele.")

# --- Zárás ------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer hét lépésben", "Foglald össze a hét lépést; kérdezd meg, melyik lépésnél adott az ágens elavult választ a gyakorlatban.")
lep = [("1 Igényből indulj", "web, PWA, natív"), ("2 PWA tesztelten", "nincs személyes adat a tárban"), ("3 Szűk natív app", "SDK-hoz illő függőség"), ("4 Hálózati cím", "nem localhost; alagút"),
       ("5 Push sorból", "nyugta, érvénytelen token"), ("6 Közzététel tervvel", "intézményi fiók"), ("7 Szintenként tesztelj", "valódi eszközön is")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Ugyanaz a tudás, más eszközök – és a dokumentáció a mai változatról szóljon.", y=5.6)

s = d.tartalom("Ismétlés", "Amire ez a modul épít", "Térközös ismétlés, gyors válaszokkal a csoporttól. Válaszok: 1. a tanítóadatok egy időpontig tartanak; 2. címkézett elemek, szöveges állapot, fókusz; 3. szerep, felirat és szöveg szerint; 4. a változás tranzakciójában, a munkás küldi.")
d.oldalkartya(s, "Korábbi fejezetekből", ["2. Miért lehet elavult egy nyelvi modell tudása?", "9. Mitől hozzáférhető egy felület?",
                                          "9. Hogyan keresünk elemet egy felhasználói szemmel írt tesztben?", "10. Hogyan lesz megbízható egy értesítés?"], x=0.95, y=1.45, w=11.45, h=4.0, meret=15)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/12.html", y=5.75)

s = d.tartalom("Gyakorlat", "Összegző feladat és napló", f"Az összegző feladat a mobil út bemutatása bizonyítékokkal. A napló két saját kérdése: hol adott az ágens elavult választ, és mi okozta a legtöbb gondot a telefonos kipróbálásnál. Gyakorlat: {LAB}",
               lead="A mobil út bizonyítékokkal: PWA hálózat nélkül, app a saját telefonon, push-tesztek, ellenőrzőlista, közzétételi terv.")
d.kartyak(s, [("PWA", ["telepítve, offline", "böngészős teszt"]), ("Telefon", ["gép címe vagy alagút", "a választás indoka"]), ("Push", ["nyugta és törlés tesztje"]),
              ("Valódi eszköz", ["ellenőrzőlista", "felolvasó"]), ("Elavult API", ["a forrás, amely alapján javítottál"])], y=2.1, h=2.4, meret=12, cimmeret=13)
d.kulcs(s, "Ami csak valódi eszközön ellenőrizhető, annál az is szerepeljen, ki ellenőrizte.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["MDN: Making PWAs installable · web.dev: Learn PWA (2026)", "WebKit: Web Push for Web Apps on iOS and iPadOS (2023)",
     "Expo: SDK 58 kiadási jegyzet; Start developing; Expo CLI (tunneling); Send notifications with the Expo Push Service (2026)", "Google Play Console Help: App testing requirements for new personal developer accounts (2026)",
     "Mintaprojekt: specs/005-mobil, docs/adr/0009, web/src/pwa, mobile/, api/app/push_kuldes.py (m12-kesz)"], meret=13, ter=5)

d.ment(KI / "12-mobil.pptx")
print("kész:", len(d.prs.slides), "dia")
