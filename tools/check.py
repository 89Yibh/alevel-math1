# -*- coding: utf-8 -*-
"""ตรวจไฟล์ชุดข้อสอบ

ใช้:  python3 tools/check.py content/ch01_sets/set1.py   (ไฟล์เดียว)
      python3 tools/check.py content/ch01_sets           (ทั้งบท + ตรวจข้อซ้ำข้ามชุด)
      python3 tools/check.py                             (ทุกบท)
"""
import json, os, re, subprocess, sys, runpy, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from chapters import CHAPTERS, SET_LEVELS

ALLOWED_TAGS = {"table", "thead", "tbody", "tr", "td", "th", "b", "i", "u", "br", "sup", "sub", "div", "span", "small"}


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
    lo, hi = SET_LEVELS.get(setno, (1, 5))
    prev = {"mc": 0, "num": 0}
    mc_answers = []
    for idx, q in enumerate(qs, 1):
        tag = f"{rel}#{idx}"
        if not isinstance(q, dict):
            errors.append(f"{tag}: ไม่ใช่ dict"); continue
        for k in ("level", "topic", "q", "answer", "sol"):
            if k not in q:
                errors.append(f"{tag}: ขาด key '{k}'")
        unknown = set(q) - {"level", "topic", "q", "choices", "answer", "sol"}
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
            if not (isinstance(ans, int) and 1 <= ans <= 5):
                errors.append(f"{tag}: answer ต้องเป็น int 1-5")
            else:
                mc_answers.append(ans)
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
        if got is None:
            errors.append(f"{tag}: ท้ายเฉลยต้องมี " + ("'ตอบ ข้อ N'" if is_mc else "'ตอบ <ตัวเลข>'"))
        elif ans is not None and isinstance(ans, (int, float)) and abs(got - ans) > 1e-6:
            errors.append(f"{tag}: เฉลยเขียนว่าตอบ {got} แต่ answer={ans}")
        # math + html checks
        fields = [("q", q.get("q", ""))] + [(f"c{i+1}", c) for i, c in enumerate(q.get("choices") or [])] + [("sol", sol)]
        for fname, text in fields:
            text = str(text)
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
                    if "<" in seg or ">" in seg:
                        errors.append(f"{tag}.{fname}: ในคณิตห้ามใช้ < > ให้ใช้ \\lt \\gt \\le \\ge")
                    katex_items.append([f"{tag}.{fname}", seg, kindp == "display"])
        texts.append((tag, re.sub(r"\s+", "", str(q.get("q", "")))))
    if len(mc_answers) == 25:
        cnt = [mc_answers.count(k) for k in range(1, 6)]
        if max(cnt) > 8 or min(cnt) < 2:
            warnings.append(f"{rel}: การกระจายเฉลยข้อ 1-25 เบ้ {cnt} (ควรประมาณ 5 ต่อช่อง)")


def main(args):
    if not args:
        targets = sorted(glob.glob(os.path.join(ROOT, "content", "ch*", "set*.py")))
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
