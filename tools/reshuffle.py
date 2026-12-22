# -*- coding: utf-8 -*-
"""สลับตัวเลือกในไฟล์ต้นฉบับแบบปลอดภัย (ข้อความตัวเลือกที่ถูกต้องไม่เปลี่ยน) : python3 tools/reshuffle.py content/x/set1.py ...
ข้ามข้อที่เฉลยอ้างเลขตัวเลือก หรือเป็นตัวเลือกแบบ ก./ข./ค. ที่มีลำดับธรรมชาติ"""
import ast, random, re, runpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
END = re.compile(r"(ตอบ\s*(?:ข้อ|ตัวเลือก(?:ที่)?)\s*\(?\s*)(\d)")
def fixed(q):
    body = END.sub("", q["sol"]) if len(END.findall(q["sol"])) == 1 else None
    if body is None or re.search(r"ตัวเลือก\s*(?:ที่|ข้อ)?\s*\(?\d|ข้อ\s*\(?[1-5]\)?(?!\d)|\([1-5]\)", body): return True
    return any(re.search(r"ก\.|ข\.|ถูก|ผิด|ทุกข้อ|ข้างต้น|ข้อมูลไม่", c) for c in q["choices"])
for p in sys.argv[1:]:
    before = runpy.run_path(p)["QUESTIONS"]; src = open(p, encoding="utf-8").read(); raw = src.encode()
    starts = [0]
    for ln in raw.splitlines(True): starts.append(starts[-1] + len(ln))
    pos = lambda n: (starts[n.lineno - 1] + n.col_offset, starts[n.end_lineno - 1] + n.end_col_offset)
    lst = next(n.value for n in ast.parse(src).body if isinstance(n, ast.Assign) and n.targets[0].id == "QUESTIONS").elts
    rng = random.Random("v2:" + "/".join(p.split("/")[-2:])); ed = []; free = [i for i in range(25) if not fixed(before[i])]
    cnt = [0] * 6
    for i in range(25):
        if i not in free: cnt[before[i]["answer"]] += 1
    tgt = {}
    for i in rng.sample(free, len(free)):
        m = min(cnt[1:]); a = rng.choice([a for a in range(1, 6) if cnt[a] <= m + 1]); cnt[a] += 1; tgt[i] = a
    for i, new in tgt.items():
        kw = {k.arg: k.value for k in lst[i].keywords}; old = before[i]["answer"]; el = kw["choices"].elts
        segs = [raw[slice(*pos(e))] for e in el]; oth = [s for j, s in enumerate(segs, 1) if j != old]; rng.shuffle(oth)
        out = oth[:new - 1] + [segs[old - 1]] + oth[new - 1:]
        for e, s in zip(el, out): ed.append((*pos(e), s))
        ed.append((*pos(kw["answer"]), str(new).encode()))
        a, b = pos(kw["sol"]); ed.append((a, b, END.sub(lambda m: m[1] + str(new), raw[a:b].decode()).encode()))
    for a, b, s in sorted(ed, reverse=True): raw = raw[:a] + s + raw[b:]
    open(p, "wb").write(raw); after = runpy.run_path(p)["QUESTIONS"]
    for x, y in zip(before, after):
        assert x["q"] == y["q"] and {k: v for k, v in x.items() if k not in ("choices", "answer", "sol")} == {k: v for k, v in y.items() if k not in ("choices", "answer", "sol")}
        if "choices" in x:
            assert sorted(x["choices"]) == sorted(y["choices"]) and x["choices"][x["answer"] - 1] == y["choices"][y["answer"] - 1]
            assert END.findall(y["sol"])[-1][1] == str(y["answer"])
    print(p, len(tgt), "สลับ", "".join(str(q["answer"]) for q in after[:25]))
