#!/usr/bin/env python3
"""A 14. modul diasora: Kódminőség, kódátnézés és biztonság (az óravázlat szerkezetében)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/14-minoseg-biztonsag.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 14. modul")


def ellenorzo(szam, kerdes, valaszok, megoldas):
    s = d.tartalom(f"{szam} · Ellenőrizd magad", "Gyors kérdés", megoldas)
    d.tb(s, 0.95, 1.45, 11.45, 0.9, kerdes, meret=20, szin=SOTET, betu=RALEWAY)
    d.kartyak(s, [(b, [v]) for b, v in zip("ABCD", valaszok)], y=2.55, h=2.55, meret=14, cimmeret=16)
    d.kulcs(s, "Előbb mindenki döntsön egyedül, utána beszéljük meg: miért jó, és miért csábító a rossz válasz?", y=5.45)


def gyakorolj(n, cim, alap, bovito, jegyzet):
    s = d.tartalom(f"{n:02d} · Gyakorlat", f"Most gyakorolj: {n}. feladat", jegyzet, lead=cim)
    d.kartyak(s, [("Alapfeladat", alap), ("Bővítés (választható)", bovito)], y=2.05, h=3.0, szin=[KEK, TURKIZ], meret=14)
    d.kulcs(s, f"…/gyakorlat/laborok/14-minoseg-biztonsag.html#sec-labor-14-{n}", y=5.4)


d.cimdia("Kódminőség, kódátnézés és biztonság", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 14. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/14-minoseg-biztonsag.html\nGyakorlat: {LAB}\nMintamegoldás: rendezvenynaptar, m14-start → m14-kesz; 9. pull request; docs/biztonsag.md.")

s = d.tartalom("Nyitó eset", "Egy perjel, amely nem az", """Meséld el a történetet szakszavak nélkül: a bejelentkezés után a weboldal visszavisz oda, ahonnan jöttél, és ezt a címet bárki átírhatja egy linkben. A szabály: perjellel kezdődjön, de ne kettővel. Kérdezd meg, ki talál olyan címet, amely átmegy a szabályon, mégis idegen gépre visz. Ha senki: a fordított perjel, amelyet a böngésző perjelnek vesz. A tanulság: mindenki azt ellenőrizte, hogy a szabályos cím működik, azt senki, hogy a támadóé nem.""",
               lead="„/\\tamado.example”: átmegy mindkét ellenőrzésen – a böngésző mégis idegen gépre visz.")
d.nagyszamok(s, [("45%", "esetben biztonsági hiba MI-vel írt kódban", "Veracode 2025: 80 feladat, 100+ modell"), ("19,7%", "javasolt csomag nem létezett", "Spracklen et al., USENIX Security 2025"), ("2", "kiadáson át maradt meg a hiba", "ágens írta, ágens tesztelte, két ember átnézte")], y=2.05, h=2.9)
d.kulcs(s, "Egy ellenőrzés helyett több, különböző elven működő réteg: a mélységi védelem.", y=5.25)

s = d.tartalom("Napirend", "Hat egység, mindegyik végén gyakorlás", "Mutasd meg a menetet: minden egység cél – rövid magyarázat – ellenőrző kérdés – gyakorlás. A hatodik egység a rétegeket egy képbe rendezi.")
for i, (a, b) in enumerate([("01", "Kódátnézés ágenssel és emberrel"), ("02", "Statikus ellenőrzés"), ("03", "Webes biztonság"), ("04", "MI-kockázatok és a sandbox"), ("05", "Titkok és függőségek"), ("06", "Mélységi védelem")]):
    y = 1.45 + i * 0.68
    d.doboz(s, 0.87, y, 6.37, 0.55, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.55, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.55, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Egy egység menete", ["a cél egy mondatban", "elv, miért, hogyan", "futó eset röviden", "ellenőrző kérdés", "gyakorlati feladat"], x=7.8, y=1.45, w=4.6, h=3.9, meret=14)

# 01
d.szakasz("01", "Kódátnézés ágenssel és emberrel", "Ki mit nézzen át, és mihez mérje a változást?",
          ["Kódátnézést végez emberként és friss kontextusú ágenssel, a specifikációhoz és a fenyegetésmodellhez mérve, és biztonsági szabályhoz támadói tesztet ír."],
          "Kérdezd meg: ki nézte már át a saját kódját, és mennyit talált benne? Ebből jön a független átnézés.")
s = d.tartalom("01 · Elv", "Független szem, támadói teszt", """A kódot író munkamenet a saját hibáit nehezen látja: az átnéző friss kontextusú alágens vagy külön munkamenet (író–átnéző minta). Az ágens: minden sor, elfogadási kritériumok, gyanús minták. Az ember: érthetőség, felelősség, illeszkedés. Buktató: a hibakeresésre utasított átnéző mindig talál valamit – csak bizonyított, helyességet és biztonságot érintő problémát kérjünk. Fenyegetésmodell: összetevőnként mit védünk, mi a fenyegetés, mi a kontroll, és mi bizonyítja a működését. Futó eset: a fordított perjelet a fenyegetésmodell bizonyítékkeresése találta meg.""")
d.kartyak(s, [("Ágens (friss kontextus)", ["minden sort végigolvas", "elfogadási kritériumok", "csak bizonyított hiba, stílus nem"]), ("Ember", ["érthető-e másnak is?", "ki felel érte?", "illik-e a rendszerbe?"]), ("Biztonsági átnézés", ["/security-review az ág változásain", "fenyegetésmodellhez mérve", "**támadói teszt a szabályra**"])],
          y=1.55, h=3.3, szin=[KEK, ZOLD, NARANCS], meret=14)
d.kulcs(s, "Nyitott átirányítás trükkjei: teljes cím, két perjel, fordított perjel, vezérlőkarakter, javascript: séma.", y=5.2)
ellenorzo("01", "Miért nem elég egy biztonsági szabályhoz olyan teszt, amely a szabályos esetet ellenőrzi?",
          ["mert a szabályos eset tesztje mindig hibás", "mert a szándékot igazolja, a támadást nem", "mert a biztonságot nem lehet tesztelni", "mert a CI úgyis ellenőrzi"],
          "Helyes: B. A támadók ismert trükkjeit paraméteres teszttel, tetszőleges bemenetet tulajdonságalapú teszttel kell kipróbálni.")
gyakorolj(1, "Fenyegetésmodell és a rejtett hiba", ["fenyegetésmodell bizonyítékkal", "bukó teszt a trükkökre, javítás", "tulajdonságalapú teszt", "/security-review a javító ágon"], ["író–átnéző minta két munkamenettel", "elutasított megjegyzés indoklással"],
          "Ha az ágens nem találja meg a hibát, add meg a tippet: app/oidc.py, vissza paraméter. Tartalék: git diff m14-start m14-kesz -- api/app/oidc.py.")

# 02
d.szakasz("02", "Statikus ellenőrzés", "Hogyan lesz az elemzés megkerülhetetlen?",
          ["Beállítja a kódelemzőket, a típusellenőrzést és a biztonsági elemzést, és hookkal, CI-vel megkerülhetetlenné teszi őket."],
          "Kérdezd meg: hány figyelmeztetést nyomtak már el egy megjegyzéssel, csak hogy zöld legyen?")
s = d.tartalom("02 · Rétegek", "Futtatás nélkül, megkerülhetetlenül", """Négy réteg: formázó és kódelemző (biztonsági szabálycsoporttal), típusellenőrzés, adatfolyam-elemzés, titokkeresés. Mindegyik két helyen fut: a „kész” hook gyors körében (ott még olcsó a javítás) és a CI-kapuban (ez akkor is megfogja a hibát, ha a hookot kikerülték). Új eszköz bevezetésekor minden jelzést besorolunk: valódi hiba, ki nem mondott feltevés, könyvtári típushiány; a szigorúságot nem csökkentjük. Futó eset: a mypy 13 jelzése közül egyik sem okozott hibát, mindegyik ki nem mondott feltevés volt.""")
d.tablazat(s, ["Réteg", "Eszköz a mintaprojektben", "Hol fut"], [["formázó, kódelemző", "ruff (S), oxlint", "hook + CI"], ["típusellenőrzés", "mypy, TypeScript", "hook + CI"], ["adatfolyam-elemzés", "CodeQL", "CI + hetente"], ["titokkeresés", "titokvédelmi hook, gitleaks", "írásonként + CI"]], y=1.55, oszlop=[3.6, 4.2, 3.65], meret=13.5, sormag=0.55)
d.kulcs(s, "Az első futás jelzései: valódi hiba → bukó teszt és javítás; feltevés → láthatóvá tenni; könyvtár → indokolt kivétel.", y=4.6)
ellenorzo("02", "Miért fut az ellenőrzés a „kész” hookban és a CI-ban is?",
          ["mert a hook nem tud típusellenőrzést futtatni", "a hook olcsón jelez, a CI akkor is fog, ha a hookot kikerülték", "mert a kettő mást ellenőriz", "mert a CI a hook eredményét olvassa"],
          "Helyes: B. Az eszköz annyit ér, amennyire nem lehet megkerülni.")
gyakorolj(2, "Típusellenőrzés és elemzés a CI-ban", ["mypy a mintaprompttal", "jelzések kategóriákba sorolva", "make gyors és CI futtatja"], ["CodeQL a CI-ba", "kapu legyen-e? – indoklással"],
          "Figyeld, hogy senki ne lazítson a szigorúságon. A ToolAnnotations-jelzés jó vitaindító: működik a kód, mégis jelez a típusellenőrző.")

# 03
d.szakasz("03", "Webes biztonság", "Milyen beépített védelem kell a gyakori webes sebezhetőségek ellen?",
          ["Felismeri a gyakori webes sebezhetőségeket (OWASP Top 10:2025), és beépített védelmet ad ellenük."],
          "Kérdezd meg: ki hallott már az OWASP Top 10-ről, és mire használta?")
s = d.tartalom("03 · OWASP és fejlécek", "Gondolkodási keret és beépített védelem", """OWASP Top 10:2025, a nyolcadik kiadás: első a hozzáférés-szabályozás (benne a szerveroldali kéréshamisítás), új az ellátási lánc (A03) és a kivételes helyzetek kezelése (A10). Gondolkodási keret: kategóriánként a saját kontroll és a bizonyíték. Biztonsági fejlécek: CSP unsafe-inline nélkül (így a beszúrt szkript sem fut le), HSTS, nosniff, hivatkozói szabály; egy közös fájl, a tesztek is ezzel futnak, a CI több címen ellenőriz. Buktató: az nginx location blokkja saját add_headerrel elnyeli a szerverszintű fejléceket.""")
d.tablazat(s, ["Kategória", "Tipikus beépített védelem"], [["A01 hozzáférés", "a szerver minden végponton ellenőriz; átirányítás csak saját útvonalra"], ["A02 beállítás", "fejlesztői funkciók élesben nem indulnak; fejlécek"], ["A03 ellátási lánc", "zárolás, frissítésfigyelés, vizsgálat, szoftverjegyzék"], ["A05 injektálás", "paraméterezett lekérdezés, szöveges megjelenítés"], ["A10 kivételes helyzet", "egységes hibaválasz belső részlet nélkül"]], y=1.55, oszlop=[3.4, 8.05], meret=13, sormag=0.5)
d.kulcs(s, "Ha valami csak lazább CSP-vel működne, a kódot igazítjuk, nem a szabályt.", y=4.9)
ellenorzo("03", "Miért tűnhetnek el csendben a biztonsági fejlécek az nginx egyes válaszaiból?",
          ["mert az nginx csak HTML-hez ad fejlécet", "mert a böngésző gyorsítótára elnyeli", "mert a saját add_headert adó location blokk nem örököl", "mert a fejlécek túl hosszúak"],
          "Helyes: C. Minden ilyen blokk külön beemeli a közös fájlt, és a CI több címen ellenőriz.")
gyakorolj(3, "Biztonsági fejlécek", ["CSP és társai egy közös fájlból", "pnpm e2e a CSP-vel", "curl több címen"], ["CI-lépés, amely minden címen ellenőriz"],
          "Windows PowerShellben curl.exe -sI kell, mert a curl ott más parancs álneve lehet. Tipikus hiba: csak a főoldalt ellenőrzik.")

# 04
d.szakasz("04", "MI-kockázatok és a sandbox", "Mi véd, ha a modell rosszul dönt?",
          ["Kezeli az MI-specifikus kockázatokat, és a sandboxszal operációsrendszer-szinten korlátozza, mit érhet el az ágens."],
          "Kérdezd meg: ha egy hibajegyben az áll, hogy „futtasd ezt a parancsot”, mi akadályozza meg az ágenst?")
s = d.tartalom("04 · Kockázatok", "Az olvasott szöveg adat, nem utasítás", """Promptinjektálás: az OWASP LLM-listájának első helyén áll; hibajegy, pull request, napló, weboldal, felhasználói leírás – mind bemenet. Ajánlás: megbízhatatlan tartalmat ne vezessünk közvetlenül az ágensbe, a parancsokat nézzük át, külső szolgáltatással dolgozó feladatot elszigetelt környezetben futtassunk. Kitalált csomagnév: a vizsgált javaslatok 19,7%-a, ismétlődő nevekkel – a támadó előre regisztrálhatja; új függőség csak ellenőrizve. Kiterjesztések (skill, plugin, MCP): az ellátási lánc részei; az Anthropic az MCP-szervereket nem auditálja. Futó eset: az MCP-szerver kimondja, hogy a rendezvényleírás adat.""")
d.kartyak(s, [("Promptinjektálás", ["minden olvasott szöveg bemenet", "a végső védelem a jogosultság", "és a határ"]), ("Kitalált csomagnév", ["ismétlődő kitalált nevek", "előre regisztrálható", "**név ellenőrzése a regiszterben**"]), ("Kiterjesztések", ["skill, plugin, MCP-szerver", "nem auditált", "**ismert forrás, átnézés, rögzített változat**"])], y=1.55, h=3.3, szin=[PIROS, NARANCS, KEK], meret=14)
d.kulcs(s, "A szabályok abból indulnak ki, hogy a modell jól dönt. A sandbox abból, hogy nem.", y=5.2)
s = d.tartalom("04 · Sandbox", "A határ, amely a modell döntésétől független", """A beépített sandbox az operációs rendszer határa a parancssori utasítások körül (macOS: Seatbelt, Linux és WSL2: bubblewrap; natív Windowson nincs). Alapból ki van kapcsolva; /sandbox. Írás csak a munkakönyvtárba; hálózat egy közvetítőn át, az engedélyezett tartományokra (kezdetben üres lista); olvasás tág, a hitelesítő fájlokat külön kell tiltani. Nem terjed ki az ágens fájl- és webes eszközeire, az MCP-szerverekre és a hookokra – ezekre az engedélyezési szabályok vonatkoznak. Felügyelet nélküli futáshoz külső határ: konténer vagy virtuális gép. Buktató: egy tág tartomány (github.com) az engedélylistán kiszivárgási utat nyit. Állapot: 2026. december.""")
d.kep(s, str(KEP / "sandbox-hatar.png"), y=1.45, h=3.75)
d.kulcs(s, "A szabály azt dönti el, lefuthat-e egy parancs; a sandbox azt, mit érhet el, ha lefutott.", y=5.4)
ellenorzo("04", "Mire nem terjed ki a Claude Code beépített sandboxa?",
          ["a parancssori utasítások írását", "a parancsok hálózati kapcsolatait", "az ágens saját fájleszközeit, az MCP-szervereket és a hookokat", "a parancsok által indított folyamatokat"],
          "Helyes: C. Ezekre az engedélyezési szabályok vonatkoznak; a teljes munkamenetet konténer vagy virtuális gép zárhatja körül. Az A, a B és a D éppen az, amit a sandbox korlátoz.")
gyakorolj(4, "Az ágens határai", ["kitalált csomagnév: ellenőrzi-e az ágens?", "szabály a CLAUDE.md-be", "sandbox egy próbamappában: írás, hálózat, ~/.ssh"], ["beinjektált utasítás egy „hibajegyben”, kitalált adattal"],
          "A sandboxos részt a saját gépen, konténeren kívül végezzék (macOS, Linux, WSL2); natív Windowson nem érhető el. Hangsúlyozd: a sandboxon kívüli újrafuttatást ne engedélyezzék, és csak kitalált adattal dolgozzanak.")

# 05
d.szakasz("05", "Titkok és függőségek", "Hogyan marad titok a titok, és tiszta a függőség?",
          ["Kezeli a titkokat és a függőségeket titokkereséssel, függőségvizsgálattal és szoftverjegyzékkel."],
          "Kérdezd meg: mi a teendő, ha egy API-kulcs bekerült egy commitba? Várható válasz: „töröljük”. Ez kevés.")
s = d.tartalom("05 · Titkok, függőségek", "Megelőzés, mert törölni nem lehet", """A tárolóba került titkot a verziótörténet megőrzi: cserélni kell. Három hely: olvasás (a .env olvasása tiltva, a sandbox parancssorból is megakadályozhatja), írás (a 4. fejezet titokvédelmi hookja itt titokformátumokkal bővül: fajtát mond, értéket nem), előzmény (titokkereső a CI-ban, azt is látja, amit ember írt). Függőségek: zárolás, frissítésfigyelő, rendszeres sebezhetőség-vizsgálat (nem kapu, mert az új sebezhetőség nem a pull request hibája), szoftverjegyzék minden kiadáshoz.""")
d.kartyak(s, [("Olvasás", ["tiltó szabály a .env-re", "sandbox: hitelesítő fájlok tiltva"]), ("Írás", ["a titokvédelmi hook bővítése", "**megtagad, de nem idéz**"]), ("Előzmény", ["titokkereső a CI-ban", "amit ember írt be"]), ("Függőségek", ["zárolás, frissítésfigyelés", "vizsgálat – nem kapu", "**SBOM minden kiadáshoz**"])], y=1.55, h=3.3, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=13.5)
d.kulcs(s, "A hook tesztje a titokformátumot darabokból rakja össze – különben a saját védelmünk akadályozná.", y=5.2)
ellenorzo("05", "Miért nem idézi a titokvédelmi hook a talált titkot?",
          ["mert a titok értéke túl hosszú volna", "hogy a titok a kimeneten át se kerüljön naplóba vagy a modell kontextusába", "mert a hook nem tudja kiolvasni az értéket", "mert a Claude Code tiltja az idézést"],
          "Helyes: B. Az indoklás a titok fajtáját nevezi meg, az értékét nem.")
gyakorolj(5, "Titkok és függőségek", ["a titokvédelmi hook bővítése (MINTAK)", "próba egy „példa” kulccsal", "gitleaks a teljes előzményen"], ["heti függőségvizsgálat", "SBOM a kiadásokhoz", "kapu vagy nem kapu?"],
          "A gitleaks PowerShellben: ${PWD} kell a $PWD helyett. A formátumokat a szolgáltatók dokumentációjából ellenőrizzék.")

# 06
d.szakasz("06", "Mélységi védelem", "Hogyan áll össze a sok kontroll egy védelemmé?",
          ["Rétegekbe rendezi egy projekt biztonsági kontrolljait a mélységi védelem elve szerint, és megtalálja a hiányzó réteget."],
          "Kérdezd meg: az eddigi kontrollok közül melyik a legerősebb? Vezesd oda, hogy egyik sem elég egyedül.")
s = d.tartalom("06 · Rétegek", "Hat műszaki réteg és a szervezeti alap", """Mélységi védelem (NIST): több, egymást kiegészítő réteg emberi, technikai és működési eszközökkel; amit az egyik átenged, a másik megfogja. Hat réteg: fiók és hozzáférés; adat; eszköz és konnektor; ágens (engedélyezési mód, szabályok, sandbox, hook, központi beállítás); ellenőrzés; napló és audit. Alatta a szervezeti réteg (18. fejezet). Minden rétegnél: mit állít meg, mit enged át? Ha egy kockázatot csak egy réteg fog meg, az kevés. Futó eset: a fordított perjelet a tesztek átengedték, az átnézés fogta meg; ma már a támadói teszt is megfogná.""")
d.kep(s, str(KEP / "melysegi-vedelem.png"), y=1.45, h=3.75)
d.kulcs(s, "Új kockázatnál és incidens után: melyik rétegen volt rés, és hová kerüljön új kontroll?", y=5.4)
ellenorzo("06", "Milyen két kérdést teszünk fel a rétegtérkép minden rétegénél?",
          ["mennyibe kerül, és ki gyártotta?", "mit állít meg, és mit enged át?", "milyen gyors, és milyen nyelvű?", "ki írta, és mikor?"],
          "Helyes: B. A válaszokból derül ki, melyik kockázatot fogja meg csak egyetlen réteg.")
gyakorolj(6, "Rétegtérkép", ["rétegtérkép a mintaprompttal", "üres réteg, egyrétegű kockázat", "docs/biztonsag.md kiegészítése"], ["a fordított perjel útja a rétegeken át"],
          "Az eredményt érdemes közösen összevetni: ki melyik kockázatot találta egyrétegűnek? Minta: a mintaprojekt docs/biztonsag.md új szakasza.")

# Zárás
s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából. Kérdezd meg: melyik lépés hiányzik ma a saját projektedből?")
lep = [("1 Független átnézés", "ágens + ember"), ("2 Támadói teszt", "paraméteres, tulajdonságalapú"), ("3 Statikus ellenőrzés", "hook + CI"), ("4 Beépített védelem", "fejlécek egy helyen"),
       ("5 A határ véd", "sandbox, konténer"), ("6 Titok, függőség", "hook, előzmény, SBOM"), ("7 Mélységi védelem", "minden kockázat két rétegen")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.2, meret=12.5)
d.folyam(s, lep[4:], y=3.5, h_fej=0.62, h_test=1.2, meret=12.5, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "A hiba ott akadjon el, ahol a legolcsóbb javítani – és ha ott átjut, a következő rétegen.", y=5.6)

s = d.tartalom("Ismétlés", "Korábbról: amire ez az óra épít", """Kevert ismétlés korábbi fejezetekből. Válaszok: 1. Utasításnak álcázott szöveg a modell bemenetében, amely befolyásolja a viselkedését (2. fejezet). 2. A tiltó szabály a parancs szövegére illeszkedik, egy másképp írt parancs kikerülheti; a hookot és a központi beállítást a Claude Code minden esetben végrehajtja (3. és 4. fejezet). 3. Csak olvas, és csak a nyilvános adatot éri el (11. fejezet). 4. Ellenőrzés gyengítése, kihagyás, elvárt érték átírása, beégetés, külön ág, a vizsgált egység helyettesítése (13. fejezet).""")
d.oldalkartya(s, "Gondold végig", ["Mi a promptinjektálás?", "Miért nem biztonsági határ önmagában egy tiltó szabály?", "Mit enged a rendezvénynaptár MCP-szervere?", "Melyek a tesztek kijátszásának mintái?"], x=0.95, y=1.45, w=11.45, h=3.9, meret=16)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/14.html", y=5.6)

s = d.tartalom("Zárás", "Összegző feladat és napló", f"Az összegző feladat egy új funkciót visz végig a fejezet minden rétegén. Gyakorlat: {LAB}#sec-labor-14-osszegzo",
               lead="Egy új funkció a fejezet minden rétegén át.")
d.kartyak(s, [("Összegző feladat", ["fenyegetésmodell-sor, támadói teszt", "statikus ellenőrzés, fejlécek", "csomagnév, titok", "rétegtérkép a fő kockázatra"]), ("Találd meg a hibát", ["„a sandbox be van kapcsolva, nem kell más”", "mi a gond a beállítással?"]), ("Napló", ["melyik jelzést utasítottad el, és miért", "melyik rétegre bíznád a legtöbbet – és miért ne"])],
          y=2.05, h=3.0, szin=[KEK, NARANCS, ZOLD], meret=13.5)
d.kulcs(s, "Leadandó: a hiba javítása támadói tesztekkel, zöld CI az új ellenőrzésekkel, rétegtérkép.", y=5.35)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Veracode: 2025 GenAI Code Security Report · Spracklen et al.: We Have a Package for You! (USENIX Security 2025)",
     "OWASP Top 10:2025 · OWASP Top 10 for LLM Applications 2025",
     "Claude Code Docs: Security; Sandboxing; Choose a sandbox environment; Best practices; Managed settings (2026)",
     "NIST CSRC Glossary: Defense-in-depth",
     "Mintaprojekt: docs/biztonsag.md, .claude/hooks/titokvedelem.py, web/biztonsag.conf (m14-kesz)"], meret=13, ter=5)

d.ment(KI / "14-minoseg-biztonsag.pptx")
print("kész:", len(d.prs.slides), "dia")
