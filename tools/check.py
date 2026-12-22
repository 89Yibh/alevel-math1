# -*- coding: utf-8 -*-
"""ตรวจไฟล์ชุดข้อสอบ

ใช้:  python3 tools/check.py content/ch01_sets/set1.py   (ไฟล์เดียว)
      python3 tools/check.py content/ch01_sets           (ทั้งบท + ตรวจข้อซ้ำข้ามชุด)
      python3 tools/check.py                             (ทุกบท)
"""
import json, warnings, os, re, subprocess, sys, runpy, glob

warnings.filterwarnings("ignore", category=SyntaxWarning)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from chapters import CHAPTERS, SUBJECT_OF, set_levels

ALLOWED_TAGS = {"table", "thead", "tbody", "tr", "td", "th", "b", "i", "u", "br", "sup", "sub", "div", "span", "small"}
SVG_TAGS = {"svg", "line", "polygon", "polyline", "circle", "path", "text", "rect", "ellipse", "g"}


def split_math(s):
    """คืน list ของ (kind, text) โดย kind = text|inline|display ; \\$ = ดอลลาร์จริง"""
    out, buf, i, n = [], "", 0, len(s)
    while i < n:
        if s[i] == "\\" and i + 1 < n and s[i + 1] == "$":
            buf += "$"; i += 2; continue
        if s.startswith("$$", i):
            j = s.find("$$", i + 2)
            if j < 0:
                raise ValueError("$$ ไม่ปิด")
            out.append(("text", buf)); buf = ""
            out.append(("display", s[i + 2:j])); i = j + 2; continue
        if s[i] == "$":
            j = i + 1
            while j < n and not (s[j] == "$" and s[j - 1] != "\\"):
                j += 1
            if j >= n:
                raise ValueError("$ ไม่ปิด ใกล้: " + s[i:i + 40])
            out.append(("text", buf)); buf = ""
            out.append(("inline", s[i + 1:j])); i = j + 1; continue
        buf += s[i]; i += 1
    out.append(("text", buf))
    return [x for x in out if x[1] != "" or x[0] != "text"]


def last_answer_in_sol(sol, is_mc):
    if is_mc:
        m = re.findall(r"ตอบ\s*(?:ข้อ|ตัวเลือก(?:ที่)?)\s*\(?\s*(\d)", sol)
        return int(m[-1]) if m else None
    m = re.findall(r"ตอบ\s*\$?\s*([-\d.,]+)", sol)
    if not m:
        return None
    try:
        return float(m[-1].replace(",", "").rstrip("."))
    except ValueError:
        return None


def split_svg(s):
    """แยก <svg>...</svg> ออกจากข้อความ คืน (ข้อความที่ไม่มีรูป, list รูป)"""
    figs = re.findall(r"<svg\b.*?</svg>", s, flags=re.S)
    return re.sub(r"<svg\b.*?</svg>", "", s, flags=re.S), figs


def last_tf(sol):
    m = re.findall(r"ตอบ\s*((?:ไม่ใช่|ใช่)\s*,\s*(?:ไม่ใช่|ใช่)\s*,\s*(?:ไม่ใช่|ใช่))", sol)
    return [x.strip() == "ใช่" for x in m[-1].split(",")] if m else None


def num_value(c):
    """ค่าตัวเลขของตัวเลือกแบบง่าย (เศษส่วน ราก π ทศนิยม) หรือ None"""
    import math
    m = re.fullmatch(r"\s*\$([^$]+)\$\s*", str(c))
    t = (m[1] if m else str(c)).replace("{,}", "").replace("\\,", "").replace("\\tfrac", "\\frac").replace("\\dfrac", "\\frac").replace(" ", "").replace(",", "")
    for _ in range(4):
        t = re.sub(r"\\sqrt\[3\]\{([^{}]*)\}", r"*((\1)~(1/3))", t); t = re.sub(r"\\sqrt\{([^{}]*)\}", r"*((\1)~0.5)", t); t = re.sub(r"\\sqrt(\d)", r"*(\1~0.5)", t)
        t = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"*((\1)/(\2))", t); t = re.sub(r"\\frac(\d)(\d)", r"*(\1/\2)", t)
    t = t.replace("\\pi", "*(pi)").replace("\\times", "*").replace("\\cdot", "*"); t = re.sub(r"\^\{(-?\d+)\}", r"~(\1)", t); t = re.sub(r"\^(\d)", r"~\1", t)
    t = re.sub(r"(^|[(+\-*/])\*", r"\1", t); t = re.sub(r"\)(?=[\d(])", ")*", t)
    t = t.replace("~", "**")
    if not re.fullmatch(r"[\d.()+\-*/pi]+", t): return None
    try: return float(eval(t, {"__builtins__": {}, "pi": math.pi}))
    except Exception: return None


def check_file(path, katex_items, errors, warnings, texts):
    rel = os.path.relpath(path, ROOT)
    try:
        mod = runpy.run_path(path)
    except Exception as e:
        errors.append(f"{rel}: import ไม่ได้: {e}")
        return
    qs = mod.get("QUESTIONS")
    setno = mod.get("SET")
    m = re.search(r"set(\d)\.py$", path)
    if setno is None and m:
        setno = int(m.group(1))
    if not isinstance(qs, list):
        errors.append(f"{rel}: ไม่มี QUESTIONS"); return
    if len(qs) != 30:
        errors.append(f"{rel}: มี {len(qs)} ข้อ (ต้องมี 30)")
    cid = os.path.basename(os.path.dirname(path))
    bio = SUBJECT_OF.get(cid) == "bio"
    lo, hi = set_levels(cid, setno)
    prev = {"mc": 0, "num": 0}
    mc_answers = []
    for idx, q in enumerate(qs, 1):
        tag = f"{rel}#{idx}"
        if not isinstance(q, dict):
            errors.append(f"{tag}: ไม่ใช่ dict"); continue
        for k in ("level", "topic", "q", "answer", "sol"):
            if k not in q:
                errors.append(f"{tag}: ขาด key '{k}'")
        unknown = set(q) - {"level", "topic", "q", "choices", "stmts", "answer", "sol"}
        if unknown:
            errors.append(f"{tag}: key แปลก {unknown}")
        is_mc = idx <= 25
        kind = "mc" if is_mc else "num"
        lv = q.get("level")
        if not isinstance(lv, int) or not (lo <= lv <= hi):
            errors.append(f"{tag}: level={lv} ต้องอยู่ช่วง {lo}-{hi} สำหรับชุด {setno}")
        elif lv < prev[kind]:
            errors.append(f"{tag}: level {lv} ลดลงจากข้อก่อนหน้า ({prev[kind]}) — ต้องเรียงง่ายไปยาก")
        else:
            prev[kind] = lv
        ans = q.get("answer")
        if is_mc:
            ch = q.get("choices")
            if not (isinstance(ch, list) and len(ch) == 5):
                errors.append(f"{tag}: ข้อ 1-25 ต้องมี choices 5 ตัวเลือก")
            else:
                norm = [re.sub(r"\s+", "", str(c)) for c in ch]
                if len(set(norm)) != 5:
                    errors.append(f"{tag}: ตัวเลือกซ้ำกัน")
                vals = [num_value(c) for c in ch]
                for a in range(5):
                    for b in range(a):
                        sig = all(re.fullmatch(r"\$?[\d.]+(\\s*\\?\\?times\s*\d+)?.*\$?", str(c)) and "frac" not in c and "sqrt" not in c for c in (ch[a], ch[b]))  # เลขนัยสำคัญ/มิติเมทริกซ์
                        if not sig and vals[a] is not None and vals[b] is not None and abs(vals[a] - vals[b]) <= 1e-9 * max(1e-30, abs(vals[a])):
                            errors.append(f"{tag}: ตัวเลือก {b+1} กับ {a+1} มีค่าเท่ากัน ({ch[b]} = {ch[a]})")
            if not (isinstance(ans, int) and 1 <= ans <= 5):
                errors.append(f"{tag}: answer ต้องเป็น int 1-5")
            else:
                mc_answers.append(ans)
        elif bio:
            stm = q.get("stmts")
            if "choices" in q or not (isinstance(stm, list) and len(stm) == 3):
                errors.append(f"{tag}: ชีววิทยาข้อ 26-30 ต้องมี stmts 3 ข้อความ และไม่มี choices")
            if not (isinstance(ans, list) and len(ans) == 3 and all(isinstance(a, bool) for a in ans)):
                errors.append(f"{tag}: answer ต้องเป็น list bool 3 ค่า เช่น [True, False, True]")
            elif last_tf(q.get("sol", "")) != ans:
                errors.append(f"{tag}: ท้ายเฉลยต้องเป็น 'ตอบ ใช่, ไม่ใช่, ใช่' ให้ตรงกับ answer={ans}")
        else:
            if "choices" in q:
                errors.append(f"{tag}: ข้อ 26-30 เป็นแบบเติมคำตอบ ห้ามมี choices")
            if not isinstance(ans, (int, float)) or isinstance(ans, bool):
                errors.append(f"{tag}: answer ต้องเป็นตัวเลข")
            else:
                if not (0 <= ans <= 9999.99):
                    errors.append(f"{tag}: คำตอบเติม {ans} ต้องอยู่ 0-9999.99")
                if abs(round(ans, 2) - ans) > 1e-9:
                    errors.append(f"{tag}: คำตอบเติม {ans} ต้องมีทศนิยมไม่เกิน 2 ตำแหน่ง (ออกแบบให้ลงตัว)")
        sol = q.get("sol", "") or ""
        if len(sol) < 150:
            warnings.append(f"{tag}: เฉลยสั้น ({len(sol)} ตัวอักษร) ควรละเอียดกว่านี้")
        got = last_answer_in_sol(sol, is_mc)
        if bio and not is_mc:
            pass
        elif got is None:
            errors.append(f"{tag}: ท้ายเฉลยต้องมี " + ("'ตอบ ข้อ N'" if is_mc else "'ตอบ <ตัวเลข>'"))
        elif ans is not None and isinstance(ans, (int, float)) and abs(got - ans) > 1e-6:
            errors.append(f"{tag}: เฉลยเขียนว่าตอบ {got} แต่ answer={ans}")
        # math + html checks
        fields = [("q", q.get("q", ""))] + [(f"c{i+1}", c) for i, c in enumerate(q.get("choices") or [])] + [(f"st{i+1}", c) for i, c in enumerate(q.get("stmts") or [])] + [("sol", sol)]
        for fname, text in fields:
            text, figs = split_svg(str(text))
            for fg in figs:
                if "\n" in fg or "$" in fg:
                    errors.append(f"{tag}.{fname}: SVG ต้องอยู่บรรทัดเดียวและไม่มี $")
                if 'aria-label="' not in fg:
                    errors.append(f"{tag}.{fname}: SVG ต้องมีคำบรรยาย (alt)")
                bad = {t for t in re.findall(r"<\s*([a-zA-Z]+)", fg)} - SVG_TAGS
                if bad:
                    errors.append(f"{tag}.{fname}: แท็กใน SVG ไม่อนุญาต {bad}")
            try:
                parts = split_math(text)
            except ValueError as e:
                errors.append(f"{tag}.{fname}: {e}"); continue
            for kindp, seg in parts:
                if kindp == "text":
                    for t in re.findall(r"</?\s*([a-zA-Z0-9]+)", seg):
                        if t.lower() not in ALLOWED_TAGS:
                            errors.append(f"{tag}.{fname}: แท็ก HTML <{t}> ไม่อนุญาต")
                    if re.search(r"<(?![/a-zA-Z])", seg) or re.search(r"(?<![a-zA-Z\"'/ 0-9])>", seg.replace("->", "")):
                        pass
                else:
                    chk = re.sub(r"<=>>?|<<=>|<-->|<->|->|<-", "", seg) if "\\ce{" in seg else seg
                    if "<" in chk or ">" in chk:
                        errors.append(f"{tag}.{fname}: ในคณิตห้ามใช้ < > ให้ใช้ \\lt \\gt \\le \\ge")
                    katex_items.append([f"{tag}.{fname}", seg, kindp == "display"])
        texts.append((tag, re.sub(r"\s+", "", str(q.get("q", "")) + ("".join(map(str, q.get("choices") or q.get("stmts") or [])) if SUBJECT_OF.get(cid) != "math1" else ""))))
    if len(mc_answers) == 25:
        cnt = [mc_answers.count(k) for k in range(1, 6)]
        if max(cnt) > 8 or min(cnt) < 2:
            warnings.append(f"{rel}: การกระจายเฉลยข้อ 1-25 เบ้ {cnt} (ควรประมาณ 5 ต่อช่อง)")


def main(args):
    if not args:
        targets = sorted(glob.glob(os.path.join(ROOT, "content", "*", "set*.py")))
    else:
        targets = []
        for a in args:
            a = os.path.abspath(a)
            if os.path.isdir(a):
                targets += sorted(glob.glob(os.path.join(a, "set*.py")))
            else:
                targets.append(a)
    errors, warnings, katex_items, texts = [], [], [], []
    for p in targets:
        check_file(p, katex_items, errors, warnings, texts)
    seen = {}
    for tag, t in texts:
        if len(t) > 25 and t in seen:
            errors.append(f"{tag}: โจทย์ซ้ำกับ {seen[t]}")
        seen.setdefault(t, tag)
    if katex_items:
        r = subprocess.run(["node", os.path.join(HERE, "katex_check.js")], input=json.dumps(katex_items),
                           capture_output=True, text=True, cwd=HERE)
        for line in r.stdout.splitlines():
            if line.strip():
                errors.append(line)
        if r.returncode not in (0, 1):
            errors.append("katex_check ล้มเหลว: " + r.stderr[:300])
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"ตรวจ {len(targets)} ไฟล์: {len(errors)} error, {len(warnings)} warning")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
