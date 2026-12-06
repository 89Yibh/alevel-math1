# Authoring guide — A-Level 61 Math 1 practice sets

Goal: for every chapter, 4 ORIGINAL practice sets × 30 questions, in the style of the Thai A-Level 61
คณิตศาสตร์ประยุกต์ 1 exam, ordered easy → hard, each with a detailed step-by-step Thai solution.

## Real exam format (match it)
- 30 questions, 90 minutes. Q1–25: multiple choice, 5 options (3 pts each). Q26–30: numeric fill-in (5 pts each).
- Fill-in answers are bubbled as a number 0–9999.99 (non-negative, at most 2 decimal places). Design fill-in
  questions so the exact answer is such a number (integers are best; e.g. 12, 0.75, 1024, 37.5).
- Real-exam style (A-Level 66–69): short Thai stems, statements labelled ก. ข. ค. with options like
  "ก. ถูกเท่านั้น / ก. และ ข. ถูก / ...", applied/modelling contexts, given table values (log, z-table),
  integration between chapters is common in sets 3–4.

## Difficulty
- Set 1 (พื้นฐาน): levels 1–2. Definitions, direct one-to-two-step computations.
- Set 2 (ปานกลาง): levels 2–3. Standard textbook / school-exam level, two-to-three steps.
- Set 3 (ระดับข้อสอบจริง): levels 3–4. As hard as real A-Level Math1 questions.
- Set 4 (ท้าทาย): levels 4–5. Harder than typical A-Level: multi-concept, tricky, like the hardest
  A-Level / PAT1 / วิชาสามัญ คณิต 1 questions. Still solvable by a strong ม.6 student without a calculator.
- Within a set, Q1–25 have non-decreasing `level`, and Q26–30 have non-decreasing `level` (the checker enforces).
- Cover all sub-topics of the chapter across each set (not 30 variations of one idea). No near-duplicates across sets.

## Research
Before writing a chapter, look up what that chapter's questions look like in past exams
(A-Level 61 คณิตศาสตร์ประยุกต์ 1 ปี 66–69, วิชาสามัญ คณิตศาสตร์ 1, PAT1, textbook สสวท. เพิ่มเติม)
using web search, to model question TYPES and sub-topic coverage. Do NOT copy past-exam or website
questions verbatim — write original questions (change the numbers, context and structure).

## Correctness (most important)
- Every answer must be verified. Use Python (sympy/numpy/scipy are installed; `python3`) in scratch
  scripts under /home/claude/scratch/<your-name>/ to compute/brute-force answers, and to make sure
  exactly ONE option is correct and the 4 distractors are wrong (distractors should be plausible
  common mistakes). Do not ship a question you have not checked.
- Avoid questions that need a picture/graph. If data is needed use an HTML table or describe in words.
- If the question needs table values (log, z-table, sin of odd angles), give them in the stem.
- MC answer key should be spread roughly evenly over 1–5 (about 5 each per set).

## Solutions (`sol`)
- Thai, detailed, step by step, explaining WHY (which theorem/formula), as a good tutor would; for MC with
  statements ก/ข/ค check each statement; where useful mention a shortcut or a common trap.
- MUST end with a final line exactly like `ตอบ ข้อ 3` (MC) or `ตอบ 12.5` (fill-in). The checker compares it
  to `answer`.

## File format
One file per set: `content/<chapter_id>/set<k>.py` (k = 1..4). See `content/_example.py`.
```python
# -*- coding: utf-8 -*-
SET = 1
QUESTIONS = [ dict(level=1, topic=r"...", q=r"""...""", choices=[r"...",...5], answer=2, sol=r"""..."""), ...  # 30 items
]
```
- Use raw strings (`r"..."`, `r"""..."""`) for every text so LaTeX backslashes survive.
- Keys allowed: level, topic, q, choices (Q1–25 only), answer (int 1–5 for MC; number for fill-in), sol.
- `topic` = short Thai sub-topic name (e.g. `r"ค่าสัมบูรณ์"`).

## Text & math markup
- Math: `$...$` inline, `$$...$$` display (KaTeX). Never use `$` for money — write "บาท".
- Inside math NEVER write `<` or `>`: use `\lt`, `\gt`, `\le`, `\ge`, `\ne`.
- Thai text inside math must be wrapped in `\text{...}`; better keep Thai outside math.
- Newline = line break, blank line = new paragraph. Allowed HTML outside math: <b> <i> <u> <br> <sup> <sub>
  <small> <table> <tr> <th> <td> <thead> <tbody> <div> <span>. Write a whole <table>...</table> on ONE line.
- Matrices: `\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}`; determinants `\begin{vmatrix}...\end{vmatrix}`;
  systems `\begin{cases} ... \end{cases}`; aligned steps `\begin{aligned} ... \end{aligned}` inside `$$`.
- Vectors `\vec{u}` or `\overrightarrow{AB}`, column vectors `\begin{bmatrix}1\\2\\3\end{bmatrix}`, or `\mathbf{i}`.
- Choices are math-or-text strings, without "1)" numbering (the site numbers them).

## Check every file
`cd /home/claude/alevel-math1 && python3 tools/check.py content/<chapter_id>/set<k>.py`
It validates structure, level ordering, answer/solution consistency, HTML, and renders all math with KaTeX.
Fix until it prints 0 error. After all 4 sets of a chapter: `python3 tools/check.py content/<chapter_id>`
(also checks duplicates across sets). Warnings about short solutions should be fixed too.
