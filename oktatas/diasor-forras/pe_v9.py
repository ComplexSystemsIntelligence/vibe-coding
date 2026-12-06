"""A kurzus diasorainak közös építőkockái – a „Claude Code a fejlesztői munkában” (v9) diasor
vizuális nyelvén: PE-mesterdiák, Raleway Black címek, IBM Plex Serif szöveg, #285780 kék,
türkiz rovatcím, szürke kártyák, kulcsüzenet-sáv, részletes előadói jegyzet.

A sablon a v9 diasor mesterdiáit és elrendezéseit használja (sablon.pptx), a diák tartalma
teljesen programból készül.
"""
from copy import deepcopy
from pptx import Presentation
from pptx.util import Emu, Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from PIL import Image

KEK = RGBColor(0x28, 0x57, 0x80)
SOTET = RGBColor(0x1B, 0x3D, 0x5C)
TURKIZ = RGBColor(0x00, 0x7F, 0x88)
TURKIZ2 = RGBColor(0x00, 0xB0, 0xB9)
SZOVEG = RGBColor(0x1F, 0x2A, 0x36)
LEAD = RGBColor(0x5A, 0x66, 0x73)
SZURKE = RGBColor(0xF2, 0xF4, 0xF6)
HALVANY = RGBColor(0xEA, 0xF0, 0xF6)
KODHAT = RGBColor(0xF1, 0xF4, 0xF8)
KERET = RGBColor(0xD5, 0xDC, 0xE4)
NARANCS = RGBColor(0xE0, 0x7B, 0x39)
NARANCSH = RGBColor(0xFB, 0xE7, 0xD9)
ZOLD = RGBColor(0x3E, 0x8E, 0x63)
ZOLDH = RGBColor(0xDD, 0xEF, 0xE4)
PIROS = RGBColor(0xB8, 0x3A, 0x3A)
PIROSH = RGBColor(0xF6, 0xDE, 0xDE)
FEHER = RGBColor(0xFF, 0xFF, 0xFF)

CIMBETU, BETU, BETUL, RALEWAY, MONO = "Raleway Black", "IBM Plex Serif", "IBM Plex Serif Light", "Raleway", "IBM Plex Mono"
L_CIM, L_SZAKASZ, L_TARTALOM = "1_Címdia", "Kép képaláírással", "2_Cím és tartalom"


def _futam(p, szoveg, meret, szin=SZOVEG, betu=BETU, felkover=False, dolt=False):
    r = p.add_run()
    r.text = szoveg
    f = r.font
    f.size = Pt(meret); f.bold = felkover; f.italic = dolt; f.name = betu; f.color.rgb = szin
    return r


def szoveg(tf, sorok, meret=14, szin=SZOVEG, betu=BETU, igazit=PP_ALIGN.LEFT, sorkoz=1.08, ter=4, felsorolas=False, felkover=False):
    """Szöveg egy szövegkeretbe. A sorok lehetnek sztringek vagy (szöveg, {opciók}) párok;
    a **kiemelés** félkövér futamot ad."""
    tf.clear(); tf.word_wrap = True
    elso = True
    for s in sorok:
        opt = {}
        if isinstance(s, tuple):
            s, opt = s
        p = tf.paragraphs[0] if elso else tf.add_paragraph()
        elso = False
        p.alignment = opt.get("igazit", igazit)
        p.line_spacing = sorkoz
        p.space_after = Pt(opt.get("ter", ter))
        m = opt.get("meret", meret); sz = opt.get("szin", szin); b = opt.get("betu", betu)
        # üres sor: térköz, felsorolásjel nélkül
        elo = "• " if (opt.get("felsorolas", felsorolas) and s.strip()) else ""
        darabok = (elo + s).split("**")
        for i, d in enumerate(darabok):
            if d:
                r = _futam(p, d, m, sz, b, felkover=opt.get("felkover", felkover) or i % 2 == 1, dolt=opt.get("dolt", False))
                if opt.get("link"):  # kattintható hivatkozás rövid, olvasható szöveggel
                    r.hyperlink.address = opt["link"]
                    r.font.underline = True
                    r.font.color.rgb = opt.get("szin", KEK if sz == SZOVEG else sz)
    return tf


class Diasor:
    def __init__(self, sablon, labjegyzet):
        self.prs = Presentation(sablon)
        sld = self.prs.slides._sldIdLst
        for sid in list(sld):
            self.prs.part.drop_rel(sid.rId); sld.remove(sid)
        self.lay = {l.name: l for l in self.prs.slide_layouts}
        self.labjegyzet = labjegyzet
        self.W, self.H = self.prs.slide_width, self.prs.slide_height

    # --- alapok -----------------------------------------------------------
    def _uj(self, layout):
        s = self.prs.slides.add_slide(self.lay[layout])
        for ph in list(s.placeholders):
            if ph.placeholder_format.type not in (1, 3, 4):  # cím, középcím, alcím marad
                ph._element.getparent().remove(ph._element)
        return s

    def doboz(self, s, x, y, w, h, kitoltes=None, keret=None, alak=MSO_SHAPE.RECTANGLE):
        sh = s.shapes.add_shape(alak, Inches(x), Inches(y), Inches(w), Inches(h))
        sh.shadow.inherit = False
        if kitoltes is None:
            sh.fill.background()
        else:
            sh.fill.solid(); sh.fill.fore_color.rgb = kitoltes
        if keret is None:
            sh.line.fill.background()
        else:
            sh.line.color.rgb = keret; sh.line.width = Pt(0.75)
        return sh

    def tb(self, s, x, y, w, h, sorok, anchor=MSO_ANCHOR.TOP, **kw):
        t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = t.text_frame
        tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = Inches(0.02)
        tf.vertical_anchor = anchor
        szoveg(tf, sorok if isinstance(sorok, list) else [sorok], **kw)
        return t

    def jegyzet(self, s, szoveg_):
        s.notes_slide.notes_text_frame.text = szoveg_.strip()

    def _keret(self, s, rovat, cim):
        s.shapes.title.text = cim
        p = s.shapes.title.text_frame.paragraphs[0]
        for r in p.runs:
            r.font.size = Pt(28); r.font.name = CIMBETU; r.font.color.rgb = KEK
        self.tb(s, 0.95, 0.18, 9.5, 0.28, rovat.upper(), meret=10, szin=TURKIZ, betu=RALEWAY, felkover=False) \
            .text_frame.paragraphs[0].runs[0].font.bold = True
        self.tb(s, 8.6, 7.06, 3.7, 0.3, self.labjegyzet, meret=9, szin=FEHER, betu=RALEWAY, igazit=PP_ALIGN.RIGHT)
        n = len(self.prs.slides)
        t = self.tb(s, 12.35, 7.06, 0.6, 0.3, str(n), meret=10, szin=FEHER, betu=RALEWAY, igazit=PP_ALIGN.RIGHT)
        t.text_frame.paragraphs[0].runs[0].font.bold = True

    def lead(self, s, szoveg_, y=1.38):
        self.tb(s, 0.95, y, 11.45, 0.5, szoveg_, meret=15, szin=LEAD, betu=BETUL)

    def kulcs(self, s, szoveg_, y=5.6):
        self.doboz(s, 0.95, y, 11.45, 0.55, HALVANY)
        self.doboz(s, 0.95, y, 0.09, 0.55, KEK)
        self.tb(s, 1.15, y, 11.15, 0.55, szoveg_, anchor=MSO_ANCHOR.MIDDLE, meret=14, felkover=False)

    # --- diatípusok -------------------------------------------------------
    def cimdia(self, cim, alcim, jegyzet=""):
        s = self._uj(L_CIM)
        tf = s.shapes.title.text_frame; tf.clear()
        for i, sor in enumerate(cim.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            _futam(p, sor, 40, KEK, CIMBETU)
        sub = [ph for ph in s.placeholders if ph.placeholder_format.type == 4][0]
        szoveg(sub.text_frame, alcim.split("\n"), meret=19, szin=SZOVEG, igazit=PP_ALIGN.CENTER)
        for p in sub.text_frame.paragraphs:
            for r in p.runs: r.font.italic = True
        self.doboz(s, 5.9, 5.02, 1.5, 0.05, NARANCS)
        self.jegyzet(s, jegyzet)
        return s

    def szakasz(self, szam, cim, kerdes, eredmenyek, jegyzet=""):
        s = self._uj(L_SZAKASZ)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        self.tb(s, 0.6, 0.75, 5.0, 1.2, szam, meret=72, szin=FEHER, betu=CIMBETU)
        self.tb(s, 0.6, 2.05, 4.9, 2.4, cim, meret=30, szin=FEHER, betu=CIMBETU, sorkoz=1.0)
        t = self.tb(s, 6.9, 0.85, 5.6, 0.4, "A SZAKASZ KÉRDÉSE", meret=12, szin=TURKIZ, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        self.tb(s, 6.9, 1.25, 5.6, 1.6, kerdes, meret=20, szin=SOTET)
        t = self.tb(s, 6.9, 3.0, 5.6, 0.4, "TANULÁSI EREDMÉNYEK", meret=12, szin=TURKIZ, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        for i, e in enumerate(eredmenyek):
            y = 3.5 + i * 0.86
            self.doboz(s, 6.9, y, 0.32, 0.32, KEK, alak=MSO_SHAPE.OVAL)
            t = self.tb(s, 6.9, y, 0.32, 0.32, str(i + 1), anchor=MSO_ANCHOR.MIDDLE, meret=11, szin=FEHER, betu=RALEWAY, igazit=PP_ALIGN.CENTER)
            t.text_frame.paragraphs[0].runs[0].font.bold = True
            self.tb(s, 7.35, y - 0.08, 5.15, 0.8, e, meret=15)
        self.jegyzet(s, jegyzet)
        return s

    def tartalom(self, rovat, cim, jegyzet="", lead=None):
        s = self._uj(L_TARTALOM)
        self._keret(s, rovat, cim)
        if lead:
            self.lead(s, lead)
        self.jegyzet(s, jegyzet)
        return s

    def kartyak(self, s, kartyak, y=1.5, h=3.8, szin=KEK, meret=13.5, cimmeret=15):
        """Felül színes csíkos kártyák: [(cím, [sorok])]."""
        n = len(kartyak); gap = 0.22; w = (11.45 - gap * (n - 1)) / n
        for i, (c, sor) in enumerate(kartyak):
            x = 0.95 + i * (w + gap)
            self.doboz(s, x, y, w, h, SZURKE)
            self.doboz(s, x, y, w, 0.07, szin if not isinstance(szin, list) else szin[i])
            t = self.tb(s, x + 0.14, y + 0.15, w - 0.28, 0.42, c, meret=cimmeret, szin=SOTET, betu=RALEWAY)
            t.text_frame.paragraphs[0].runs[0].font.bold = True
            self.tb(s, x + 0.14, y + 0.62, w - 0.28, h - 0.75, sor, meret=meret)

    def folyam(self, s, lepesek, y=2.0, h_fej=0.7, h_test=2.4, meret=13.5, szinek=None):
        """Vízszintes folyamat: fejléc-doboz + szöveges kártya, nyilakkal."""
        n = len(lepesek); gap = 0.27; w = (11.45 - gap * (n - 1)) / n
        for i, (c, t) in enumerate(lepesek):
            x = 0.95 + i * (w + gap)
            szin = szinek[i] if szinek else KEK
            fej = self.doboz(s, x, y, w, h_fej, szin)
            tf = fej.text_frame; tf.word_wrap = True
            szoveg(tf, [c], meret=13.5, szin=FEHER, betu=RALEWAY, igazit=PP_ALIGN.CENTER)
            tf.paragraphs[0].runs[0].font.bold = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            self.doboz(s, x, y + h_fej + 0.12, w, h_test, SZURKE)
            self.tb(s, x + 0.08, y + h_fej + 0.18, w - 0.16, h_test - 0.12, t, meret=meret)
            if i < n - 1:
                c_ = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x + w + 0.02), Inches(y + h_fej / 2), Inches(x + w + gap - 0.02), Inches(y + h_fej / 2))
                c_.line.color.rgb = SOTET; c_.line.width = Pt(1.5)
                c_.line._get_or_add_ln().append(deepcopy(_NYILVEG))

    def tablazat(self, s, fej, sorok, x=0.95, y=1.95, w=11.45, oszlop=None, meret=12.5, sormag=0.42):
        t = s.shapes.add_table(len(sorok) + 1, len(fej), Inches(x), Inches(y), Inches(w), Inches(sormag * (len(sorok) + 1))).table
        if oszlop:
            for i, cw in enumerate(oszlop): t.columns[i].width = Inches(cw)
        for j, f in enumerate(fej):
            c = t.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = KEK
            szoveg(c.text_frame, [f], meret=meret, szin=FEHER, betu=RALEWAY); c.text_frame.paragraphs[0].runs[0].font.bold = True
        for i, sor in enumerate(sorok, 1):
            for j, v in enumerate(sor):
                c = t.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = FEHER if i % 2 else SZURKE
                szoveg(c.text_frame, [v] if not isinstance(v, list) else v, meret=meret, szin=SZOVEG if j else SOTET)
                if j == 0:
                    for r in c.text_frame.paragraphs[0].runs: r.font.bold = True
                c.margin_top = c.margin_bottom = Inches(0.04)
        return t

    def kod(self, s, cim, sorok, x=0.95, y=1.95, w=7.55, h=4.2, meret=12):
        self.doboz(s, x, y, w, h, KODHAT, KERET)
        self.doboz(s, x, y, w, 0.36, SOTET)
        t = self.tb(s, x + 0.15, y + 0.02, w - 0.3, 0.32, cim, meret=11.5, szin=FEHER, betu=RALEWAY, anchor=MSO_ANCHOR.MIDDLE)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        self.tb(s, x + 0.15, y + 0.44, w - 0.3, h - 0.5, sorok, meret=meret, betu=MONO, sorkoz=1.0, ter=1)

    def oldalkartya(self, s, cim, sorok, x=8.8, y=1.95, w=3.6, h=4.2, meret=13.5):
        self.doboz(s, x, y, w, h, HALVANY)
        self.doboz(s, x, y, w, 0.07, TURKIZ2)
        t = self.tb(s, x + 0.2, y + 0.18, w - 0.4, 0.5, cim, meret=15, szin=SOTET, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        self.tb(s, x + 0.2, y + 0.7, w - 0.4, h - 0.85, sorok, meret=meret, felsorolas=True)

    def kep(self, s, fajl, x=0.95, y=1.95, w=11.45, h=3.55):
        im = Image.open(fajl); ar = im.width / im.height
        if w / h > ar:
            ww, hh = h * ar, h
        else:
            ww, hh = w, w / ar
        s.shapes.add_picture(fajl, Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), Inches(ww), Inches(hh))

    def nagyszamok(self, s, adatok, y=1.6, h=3.6):
        n = len(adatok); gap = 0.22; w = (11.45 - gap * (n - 1)) / n
        for i, (szam, cim, forras) in enumerate(adatok):
            x = 0.95 + i * (w + gap)
            self.doboz(s, x, y, w, h, SZURKE); self.doboz(s, x, y, w, 0.07, KEK)
            self.tb(s, x + 0.15, y + 0.25, w - 0.3, 0.9, szam, meret=36, szin=KEK, betu=CIMBETU)
            self.tb(s, x + 0.15, y + 1.25, w - 0.3, h - 1.9, cim, meret=13.5)
            self.tb(s, x + 0.15, y + h - 0.55, w - 0.3, 0.45, forras, meret=9.5, szin=LEAD)

    def ment(self, fajl):
        self.prs.save(fajl)


from lxml import etree
_NYILVEG = etree.fromstring('<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle" w="med" len="med"/>')
