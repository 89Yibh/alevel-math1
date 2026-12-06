# -*- coding: utf-8 -*-
"""แปลง content/<chapter>/set*.py -> docs/data/<chapter>.json และ docs/data/index.json"""
import json, os, runpy, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from chapters import CHAPTERS, SET_NAMES

OUT = os.path.join(ROOT, "docs", "data")
os.makedirs(OUT, exist_ok=True)

index = {"chapters": []}
total = 0
for cid, title, strand in CHAPTERS:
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
            items.append(it)
        sets.append({"k": k, "name": SET_NAMES[k], "qs": items})
        total += len(items)
    with open(os.path.join(OUT, f"{cid}.json"), "w", encoding="utf-8") as f:
        json.dump({"id": cid, "title": title, "strand": strand, "sets": sets}, f, ensure_ascii=False, separators=(",", ":"))
    index["chapters"].append({"id": cid, "title": title, "strand": strand, "sets": [s["k"] for s in sets],
                              "count": sum(len(s["qs"]) for s in sets)})
index["total"] = total
with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
print(f"built {len(CHAPTERS)} chapters, {total} questions")
