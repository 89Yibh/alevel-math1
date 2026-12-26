# -*- coding: utf-8 -*-
"""แปลง content/<chapter>/set*.py -> docs/data/<chapter>.json และ docs/data/index.json"""
import json, zlib, os, runpy, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from chapters import CHAPTERS, RESHUFFLED, SUBJECTS, set_name

OUT = os.path.join(ROOT, "docs", "data")
os.makedirs(OUT, exist_ok=True)

# ชื่อระดับของแต่ละชุด (หัวตารางในหน้าวิชา)
def level_names(subj):
    cid = next(c[0] for c in CHAPTERS if c[3] == subj)
    return [set_name(cid, k).split(" · ")[1] for k in range(1, 5)]

index = {"subjects": [{"id": a, "name": b, "full": c, "levels": level_names(a)} for a, b, c in SUBJECTS], "chapters": []}
total = 0
for cid, title, strand, subj in CHAPTERS:
    sets = []
    for k in range(1, 5):
        p = os.path.join(ROOT, "content", cid, f"set{k}.py")
        if not os.path.exists(p):
            continue
        qs = runpy.run_path(p)["QUESTIONS"]
        items = []
        for i, q in enumerate(qs, 1):
            it = {"n": i, "lv": q["level"], "tp": q["topic"], "q": q["q"].strip(), "a": q["answer"], "s": q["sol"].strip()}
            if q.get("choices"):
                it["c"] = q["choices"]
            if q.get("stmts"):
                it["st"] = q["stmts"]
            items.append(it)
        sets.append({"k": k, "name": set_name(cid, k), "v": zlib.crc32("".join(str(q["answer"]) for q in qs).encode()), **({"rs": 1} if f"{cid}/{k}" in RESHUFFLED else {}), "qs": items})
        total += len(items)
    if not sets:
        continue
    with open(os.path.join(OUT, f"{cid}.json"), "w", encoding="utf-8") as f:
        json.dump({"id": cid, "title": title, "strand": strand, "sets": sets}, f, ensure_ascii=False, separators=(",", ":"))
    index["chapters"].append({"id": cid, "title": title, "strand": strand, "subj": subj, "sets": [s["k"] for s in sets],
                              "count": sum(len(s["qs"]) for s in sets)})
index["total"] = total
with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
print(f"built {len(index['chapters'])} chapters, {total} questions")
