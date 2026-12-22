# -*- coding: utf-8 -*-
"""ตัวช่วยวาดรูปประกอบโจทย์เป็น SVG บรรทัดเดียว (ใช้ currentColor จึงเข้ากับโหมดมืด)

ใช้ในไฟล์โจทย์:   from figs import Fig, graph, bars, mol, pedigree
แล้วต่อเข้ากับโจทย์:  q=r'''...ดังกราฟ''' + "\n" + graph(...)
ข้อความในรูปเป็นตัวอักษรธรรมดา (ห้ามใช้ $...$ ในรูป)
"""
import math
from html import escape


def _n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Fig:
    """ผืนวาดอิสระ พิกัดเป็นพิกเซล (0,0) อยู่มุมซ้ายบน y เพิ่มลงล่าง ; alt = คำบรรยายรูปภาษาไทย (จำเป็น)"""

    def __init__(self, w, h, alt):
        self.w, self.h, self.alt, self.p = w, h, alt, []

    def _s(self, dash, width, color):
        c = {"accent": "var(--accent)", "muted": "var(--muted)"}.get(color, "currentColor")
        return f'stroke="{c}" stroke-width="{width}"' + (' stroke-dasharray="5 4"' if dash else "")

    def line(self, x1, y1, x2, y2, dash=False, width=1.6, color=None):
        self.p.append(f'<line x1="{_n(x1)}" y1="{_n(y1)}" x2="{_n(x2)}" y2="{_n(y2)}" {self._s(dash, width, color)}/>')
        return self

    def arrow(self, x1, y1, x2, y2, dash=False, width=1.8, color=None, head=8):
        """ลูกศรจาก (x1,y1) ไปปลาย (x2,y2)"""
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a) * .8, y2 - head * math.sin(a) * .8
        self.line(x1, y1, bx, by, dash, width, color)
        pts = [(x2, y2)] + [(x2 - head * math.cos(a + d), y2 - head * math.sin(a + d)) for d in (.42, -.42)]
        return self.poly(pts, fill=True, color=color, width=0)

    def poly(self, pts, fill=False, closed=True, dash=False, width=1.6, color=None):
        """fill: False | True (ทึบ) | 'soft' (โปร่งจาง)"""
        c = {"accent": "var(--accent)", "muted": "var(--muted)"}.get(color, "currentColor")
        f = f'fill="{c}"' if fill is True else (f'fill="{c}" fill-opacity="0.13"' if fill == "soft" else 'fill="none"')
        tag = "polygon" if closed else "polyline"
        self.p.append(f'<{tag} points="{" ".join(_n(x) + "," + _n(y) for x, y in pts)}" {f} {self._s(dash, width, color)} stroke-linejoin="round"/>')
        return self

    def rect(self, x, y, w, h, fill=False, dash=False, width=1.6, color=None):
        return self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, True, dash, width, color)

    def circle(self, cx, cy, r, fill=False, dash=False, width=1.6, color=None):
        c = {"accent": "var(--accent)", "muted": "var(--muted)"}.get(color, "currentColor")
        f = f'fill="{c}"' if fill is True else (f'fill="{c}" fill-opacity="0.13"' if fill == "soft" else 'fill="none"')
        self.p.append(f'<circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r)}" {f} {self._s(dash, width, color)}/>')
        return self

    def arc(self, cx, cy, r, a1, a2, dash=False, width=1.6, color=None):
        """ส่วนโค้ง มุมเป็นองศา วัดทวนเข็มจากแกน +x (แบบคณิตศาสตร์)"""
        n = max(6, int(abs(a2 - a1) / 6))
        pts = [(cx + r * math.cos(math.radians(a1 + (a2 - a1) * i / n)), cy - r * math.sin(math.radians(a1 + (a2 - a1) * i / n))) for i in range(n + 1)]
        return self.poly(pts, closed=False, dash=dash, width=width, color=color)

    def text(self, x, y, s, size=14, anchor="middle", italic=False, bold=False, color=None):
        """anchor: start|middle|end ; ตัวห้อย/ยกใช้ยูนิโค้ด เช่น v₁ m² θ"""
        c = {"accent": "var(--accent)", "muted": "var(--muted)"}.get(color, "currentColor")
        st = (' font-style="italic"' if italic else "") + (' font-weight="700"' if bold else "")
        self.p.append(f'<text x="{_n(x)}" y="{_n(y)}" font-size="{size}" text-anchor="{anchor}" fill="{c}"{st}>{escape(str(s))}</text>')
        return self

    # ---- อุปกรณ์ไฟฟ้า: วาดบนสายจาก (x1,y1) ไป (x2,y2) (แนวนอนหรือแนวตั้ง) รวมสายไฟสองข้างให้แล้ว
    def _part(self, x1, y1, x2, y2, half):
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        self.line(x1, y1, mx - ux * half, my - uy * half); self.line(mx + ux * half, my + uy * half, x2, y2)
        return mx, my, ux, uy

    def _lab(self, mx, my, ux, uy, label, off):
        if label:
            if abs(ux) > abs(uy): self.text(mx, my - off, label, 13)
            else: self.text(mx + off, my + 5, label, 13, "start")

    def resistor(self, x1, y1, x2, y2, label=""):
        mx, my, ux, uy = self._part(x1, y1, x2, y2, 18); pts = [(mx - ux * 18, my - uy * 18)]
        for i in range(6):
            t = -15 + i * 6; s = 6 if i % 2 else -6
            pts.append((mx + ux * t - uy * s, my + uy * t + ux * s))
        pts.append((mx + ux * 18, my + uy * 18)); self.poly(pts, closed=False); self._lab(mx, my, ux, uy, label, 13); return self

    def battery(self, x1, y1, x2, y2, label=""):
        """ขั้วบวก (ขีดยาว) อยู่ฝั่ง (x2,y2)"""
        mx, my, ux, uy = self._part(x1, y1, x2, y2, 4)
        self.line(mx + ux * 4 - uy * 12, my + uy * 4 + ux * 12, mx + ux * 4 + uy * 12, my + uy * 4 - ux * 12)
        self.line(mx - ux * 4 - uy * 6, my - uy * 4 + ux * 6, mx - ux * 4 + uy * 6, my - uy * 4 - ux * 6, width=3.2)
        self._lab(mx, my, ux, uy, label, 18); return self

    def capacitor(self, x1, y1, x2, y2, label=""):
        mx, my, ux, uy = self._part(x1, y1, x2, y2, 4)
        for s in (4, -4): self.line(mx + ux * s - uy * 11, my + uy * s + ux * 11, mx + ux * s + uy * 11, my + uy * s - ux * 11, width=2.2)
        self._lab(mx, my, ux, uy, label, 17); return self

    def meter(self, x1, y1, x2, y2, letter="A"):
        mx, my, ux, uy = self._part(x1, y1, x2, y2, 12); self.circle(mx, my, 12); self.text(mx, my + 5, letter, 13); return self

    def switch(self, x1, y1, x2, y2, label="", closed=False):
        mx, my, ux, uy = self._part(x1, y1, x2, y2, 12)
        ex, ey = (mx + ux * 12, my + uy * 12) if closed else (mx + ux * 9 + uy * 10, my + uy * 9 - ux * 10)
        self.line(mx - ux * 12, my - uy * 12, ex, ey); self._lab(mx, my, ux, uy, label, 17); return self

    def spring(self, x1, y1, x2, y2, turns=8, amp=6):
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; pts = [(x1, y1), (x1 + ux * 6, y1 + uy * 6)]
        for i in range(turns * 2):
            t = 6 + (L - 12) * (i + .5) / (turns * 2); s = amp if i % 2 else -amp
            pts.append((x1 + ux * t - uy * s, y1 + uy * t + ux * s))
        return self.poly(pts + [(x2 - ux * 6, y2 - uy * 6), (x2, y2)], closed=False)

    def ground(self, x1, y, x2):
        """พื้น/เพดาน: เส้นทึบพร้อมขีดเฉียงใต้เส้น"""
        self.line(x1, y, x2, y); x = x1 + 4
        while x < x2 - 2: self.line(x + 6, y, x, y + 7, width=1); x += 10
        return self

    def svg(self):
        return (f'<svg viewBox="0 0 {_n(self.w)} {_n(self.h)}" width="{_n(self.w)}" height="{_n(self.h)}" class="fig" role="img" aria-label="{escape(self.alt, quote=True)}">'
                + "".join(self.p) + "</svg>")

    __str__ = svg


def _fmt(v): return f"{v:g}"


def graph(curves, alt, xlabel="", ylabel="", xticks=(), yticks=(), xlim=None, ylim=None, w=340, h=230, grid=True, marks=(), labels=(), shade=None):
    """กราฟเส้น
    curves: list ของ list จุด [(x,y),...] หรือ dict(pts=[...], dash=bool, color='accent'|None, name='A')
    xticks/yticks: list ค่า หรือ list (ค่า, 'ข้อความ') ; marks: จุดทึบ [(x,y)] ; labels: ข้อความ [(x,y,'s')] ; shade: list จุด polygon
    โค้งเรียบให้ส่งจุดถี่ ๆ เช่น [(t, 5*t**2) for t in ...]"""
    cs = [c if isinstance(c, dict) else dict(pts=c) for c in curves]
    allp = [p for c in cs for p in c["pts"]]
    tk = lambda ts: [(t if isinstance(t, tuple) else (t, _fmt(t))) for t in ts]
    xt, yt = tk(xticks), tk(yticks)
    xs = [p[0] for p in allp] + [t[0] for t in xt] + [0]; ys = [p[1] for p in allp] + [t[0] for t in yt] + [0]
    x0, x1 = xlim or (min(xs), max(xs)); y0, y1 = ylim or (min(ys), max(ys))
    x1 = x1 if x1 > x0 else x0 + 1; y1 = y1 if y1 > y0 else y0 + 1
    L, R, T, B = 52, 34, 30, 44
    X = lambda x: L + (x - x0) / (x1 - x0) * (w - L - R)
    Y = lambda y: h - B - (y - y0) / (y1 - y0) * (h - T - B)
    f = Fig(w, h, alt); ax, ay = X(min(max(0, x0), x1)), Y(min(max(0, y0), y1))
    if grid:
        for t, _ in xt: f.line(X(t), T, X(t), h - B, width=.5, color="muted", dash=True)
        for t, _ in yt: f.line(L, Y(t), w - R, Y(t), width=.5, color="muted", dash=True)
    if shade: f.poly([(X(a), Y(b)) for a, b in shade], fill="soft", width=0, color="accent")
    f.arrow(L, ay, w - R + 14, ay, width=1.3, head=7); f.arrow(ax, h - B, ax, T - 14, width=1.3, head=7)
    for t, s in xt: f.text(X(t), ay + 17 if not (y0 < 0 < y1) else h - B + 17, s, 12)
    for t, s in yt: f.text(ax - 7 if not (x0 < 0 < x1) else L - 7, Y(t) + 4, s, 12, "end")
    if xlabel: f.text((L + w - R) / 2, h - 7, xlabel, 13)
    if ylabel: f.text(ax + 9, T - 13, ylabel, 13, "start")
    for c in cs:
        f.poly([(X(a), Y(b)) for a, b in c["pts"]], closed=False, dash=c.get("dash", False), width=2.2, color=c.get("color", "accent"))
        if c.get("name"):
            a, b = c["pts"][-1]; f.text(X(a) + 5, Y(b) - 5, c["name"], 13, "start", bold=True)
    for a, b in marks: f.circle(X(a), Y(b), 3.4, fill=True)
    for a, b, s in labels: f.text(X(a), Y(b), s, 13)
    return f.svg()


def bars(values, alt, ylabel="", yticks=(), w=340, h=220):
    """กราฟแท่ง values = [('ชื่อ', ค่า), ...]"""
    top = max([v for _, v in values] + list(yticks) + [1e-9]); L, R, T, B = 52, 14, 30, 34; f = Fig(w, h, alt)
    Y = lambda v: h - B - v / top * (h - T - B)
    for t in yticks: f.line(L, Y(t), w - R, Y(t), width=.5, color="muted", dash=True); f.text(L - 7, Y(t) + 4, _fmt(t), 12, "end")
    f.line(L, h - B, w - R, h - B, width=1.3); f.line(L, T - 6, L, h - B, width=1.3); step = (w - L - R) / len(values)
    for i, (s, v) in enumerate(values):
        x = L + step * i + step * .2; f.rect(x, Y(v), step * .6, h - B - Y(v), fill="soft", color="accent"); f.text(x + step * .3, h - B + 17, s, 12)
    if ylabel: f.text(L + 4, T - 12, ylabel, 13, "start")
    return f.svg()


def mol(smiles, alt, w=190, h=120, label=""):
    """สูตรโครงสร้างแบบเส้นจาก SMILES (RDKit) ; alt ห้ามบอกใบ้คำตอบ เช่นใช้ 'โครงสร้างสาร A'"""
    import re
    from rdkit import Chem
    from rdkit.Chem.Draw import rdMolDraw2D
    m = Chem.MolFromSmiles(smiles)
    if m is None: raise ValueError("SMILES ผิด: " + smiles)
    d = rdMolDraw2D.MolDraw2DSVG(w, h); o = d.drawOptions(); o.useBWAtomPalette(); o.clearBackground = False
    o.fixedBondLength = 24; o.bondLineWidth = 1.6; o.minFontSize = 13; o.maxFontSize = 14
    d.DrawMolecule(m); d.FinishDrawing(); s = d.GetDrawingText()
    body = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    body = re.sub(r"<!--.*?-->", "", body); body = re.sub(r"\s*class='[^']*'", "", body)
    body = body.replace("#000000", "currentColor").replace("\n", " "); body = re.sub(r"\s+", " ", body)
    body = re.sub(r"(\d+\.\d)\d+", r"\1", body)
    H = h + (20 if label else 0); t = f'<text x="{w/2:g}" y="{h+14}" font-size="13" text-anchor="middle" fill="currentColor">{escape(label)}</text>' if label else ""
    return f'<svg viewBox="0 0 {w} {H}" width="{w}" height="{H}" class="fig mol" role="img" aria-label="{escape(alt, quote=True)}">{body}{t}</svg>'


def pedigree(gens, couples, alt, w=None):
    """พงศาวลี  gens: list รุ่น แต่ละรุ่นเป็น list (id, 'M'|'F', สถานะ 0 ปกติ | 1 แสดงลักษณะ | 0.5 พาหะ (จุด), ตำแหน่ง x เป็นหน่วย 0,1,2,...)
    couples: list (id พ่อ, id แม่, [id ลูก, ...])  ; คู่ต้องอยู่รุ่นเดียวกัน"""
    U, G, r = 52, 84, 12; pos = {}; mx = 0
    for g, row in enumerate(gens):
        for i, sex, st, x in row: pos[i] = (54 + x * U, 30 + g * G, sex, st); mx = max(mx, 54 + x * U)
    f = Fig(w or mx + 34, 30 + (len(gens) - 1) * G + 42, alt)
    for a, b, kids in couples:
        (x1, y1, *_), (x2, y2, *_) = pos[a], pos[b]; f.line(min(x1, x2) + r, y1, max(x1, x2) - r, y1); m = (x1 + x2) / 2
        if kids:
            ky = pos[kids[0]][1]; by = ky - 32; f.line(m, y1, m, by); xs = [pos[k][0] for k in kids] + [m]; f.line(min(xs), by, max(xs), by)
            for k in kids: f.line(pos[k][0], by, pos[k][0], ky - r)
    for g, row in enumerate(gens):
        f.text(16, 35 + g * G, ["I", "II", "III", "IV", "V"][g], 13)
        for i, *_ in row:
            x, y, sex, st = pos[i]; fill = True if st == 1 else False
            f.rect(x - r, y - r, 2 * r, 2 * r, fill) if sex == "M" else f.circle(x, y, r, fill)
            if st == 0.5: f.circle(x, y, 3.5, True)
            f.text(x, y + r + 16, i, 12)
    return f.svg()


def row(*figs):
    """วางหลายรูปเรียงกัน (ตกบรรทัดเองบนมือถือ)"""
    return '<div class="figrow">' + "".join(str(x) for x in figs) + "</div>"
