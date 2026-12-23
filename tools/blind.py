# -*- coding: utf-8 -*-
"""ตรวจเฉลยแบบซ่อนคำตอบ
  python3 tools/blind.py export OUT_DIR [chapter ...]      เขียนโจทย์+ตัวเลือก (ไม่มีเฉลย) เป็น OUT_DIR/<chapter>_set<k>.md
  python3 tools/blind.py compare ANS_DIR [chapter ...]     เทียบ ANS_DIR/<chapter>_set<k>.json กับเฉลยจริง
รูปแบบคำตอบ: {"1": 3, ..., "26": 12.5, ...} ; ใช่/ไม่ใช่ = [true,false,true] ; ไม่มีข้อถูก/กำกวม = {"ans": ค่าหรือ null, "flag": "เหตุผล"}
"""
import glob, json, os, re, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)

def files(chs):
    for p in sorted(glob.glob(os.path.join(os.environ.get("BLIND_CONTENT") or os.path.join(ROOT, "content"), "*", "set*.py"))):
        c = os.path.basename(os.path.dirname(p)); k = p[-4]
        if not chs or c in chs or f"{c}_set{k}" in chs: yield f"{c}_set{k}", runpy.run_path(p)["QUESTIONS"]

def deco(s):
    # รูป: เหลือคำบรรยาย + ข้อความในรูป
    f = lambda m: "[รูป: " + re.search(r'aria-label="([^"]*)"', m[0])[1] + " | ข้อความในรูป: " + ", ".join(re.findall(r"<text[^>]*>([^<]*)</text>", m[0])) + "]"
    return re.sub(r"<svg\b.*?</svg>", f, str(s), flags=re.S)

mode, d, chs = sys.argv[1], sys.argv[2], sys.argv[3:]
if mode == "export":
    os.makedirs(d, exist_ok=True)
    for name, qs in files(chs):
        o = []
        for i, q in enumerate(qs, 1):
            o.append(f"## {i}\n{deco(q['q'])}")
            for j, c in enumerate(q.get("choices") or [], 1): o.append(f"({j}) {deco(c)}")
            for j, c in enumerate(q.get("stmts") or [], 1): o.append(f"[{j}] {deco(c)}")
        open(os.path.join(d, name + ".md"), "w").write("\n".join(o)); print(name)
else:
    n = bad = 0
    for name, qs in files(chs):
        p = os.path.join(d, name + ".json")
        if not os.path.exists(p): print("ยังไม่มีคำตอบ", name); continue
        A = json.load(open(p))
        for i, q in enumerate(qs, 1):
            a = A.get(str(i)); flag = ""
            if isinstance(a, dict): flag, a = a.get("flag", ""), a.get("ans")
            k = q["answer"]; n += 1
            ok = a == k if isinstance(k, list) or a is None else (a == k if "choices" in q else abs(float(a) - k) < 0.0051)
            if not ok or flag: bad += 1; print(f"{name}#{i}: ตรวจได้ {a} | เฉลย {k} | {flag}")
    print(f"เทียบ {n} ข้อ ไม่ตรง/ติดธง {bad} ข้อ")
