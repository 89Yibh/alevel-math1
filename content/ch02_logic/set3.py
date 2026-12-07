# -*- coding: utf-8 -*-
SET = 3
QUESTIONS = [
    dict(
        level=3,
        topic=r"การหาค่าความจริงย้อนกลับ",
        q=r"""ถ้า $(p \to q) \vee (r \leftrightarrow s)$ มีค่าความจริงเป็นเท็จ ข้อใดมีค่าความจริงเป็น<b>จริงแน่นอน</b>""",
        choices=[r"$r \vee s$", r"$r \wedge s$", r"$(p \wedge r) \to s$", r"$q \vee (r \leftrightarrow s)$", r"$\sim(r \vee s)$"],
        answer=1,
        sol=r""""หรือ" เป็นเท็จเมื่อทั้งสองส่วนเท็จ
- $p \to q \equiv F$ ได้ $p \equiv T$, $q \equiv F$
- $r \leftrightarrow s \equiv F$ ได้ $r$ กับ $s$ มีค่าความจริง<b>ต่างกัน</b> (เป็นได้ 2 กรณี: $r \equiv T, s \equiv F$ หรือ $r \equiv F, s \equiv T$)
<b>ตัวเลือก 1:</b> มีตัวหนึ่งจริงเสมอ จึง $r \vee s \equiv T$ ทั้งสองกรณี → <b>จริงแน่นอน</b>
<b>ตัวเลือก 2:</b> มีตัวหนึ่งเท็จเสมอ $\equiv F$
<b>ตัวเลือก 3:</b> $(T \wedge r) \to s \equiv r \to s$ ซึ่งเป็นเท็จในกรณี $r \equiv T, s \equiv F$ จึงไม่แน่นอน
<b>ตัวเลือก 4:</b> $F \vee F \equiv F$
<b>ตัวเลือก 5:</b> $\sim T \equiv F$

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"การจัดรูปประพจน์",
        q=r"""รูปแบบ $\big(p \to (q \vee r)\big) \wedge \sim q$ สมมูลกับข้อใด""",
        choices=[r"$p \to r$", r"$\big(p \to (q \wedge r)\big) \wedge \sim q$", r"$p \to (r \wedge \sim q)$", r"$(p \to r) \wedge \sim q$", r"$\sim p \wedge \sim q$"],
        answer=4,
        sol=r"""<b>ขั้นที่ 1</b> เปลี่ยน $\to$ เป็น "หรือ": $p \to (q \vee r) \equiv \sim p \vee q \vee r$
<b>ขั้นที่ 2</b> แจกแจง $\sim q$ เข้าไป:
$$(\sim p \vee q \vee r) \wedge \sim q \equiv \big((\sim p \vee r) \wedge \sim q\big) \vee (q \wedge \sim q) \equiv (\sim p \vee r) \wedge \sim q$$
<b>ขั้นที่ 3</b> $\sim p \vee r \equiv p \to r$ จึงได้ $(p \to r) \wedge \sim q$
<b>ตรวจตัวเลือก 3:</b> ที่ $p \equiv F, q \equiv T$ ตัวเลือก 3 ได้ $F \to \dots \equiv T$ แต่โจทย์มี $\wedge \sim q \equiv F$ จึงไม่สมมูล
<b>ตัวเลือก 1</b> ขาดเงื่อนไข $\sim q$ ไม่สมมูล

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"ค่าความจริงของประโยคที่มีตัวบ่งปริมาณ",
        q=r"""กำหนดเอกภพสัมพัทธ์เป็นเซตของจำนวนจริง พิจารณาข้อความต่อไปนี้
ก. $\forall x\,[x^2 - 2x + 2 \gt 0]$
ข. $\exists x\,[x^2 \lt x \lt \sqrt{x}]$
ค. $\forall x\,\left[x \ne 0 \to x + \dfrac{1}{x} \ge 2\right]$
ข้อใดถูกต้อง""",
        choices=[r"ก. จริงเพียงข้อเดียว", r"ก. และ ข. จริง แต่ ค. เท็จ", r"ก. และ ค. จริง แต่ ข. เท็จ", r"ข. และ ค. จริง แต่ ก. เท็จ", r"จริงทั้ง ก. ข. และ ค."],
        answer=2,
        sol=r"""<b>ก.</b> $x^2 - 2x + 2 = (x - 1)^2 + 1 \ge 1 \gt 0$ ทุก $x$ → <b>จริง</b>
<b>ข.</b> ลอง $x = \tfrac14$: $x^2 = \tfrac{1}{16}$, $\sqrt{x} = \tfrac12$ ได้ $\tfrac{1}{16} \lt \tfrac14 \lt \tfrac12$ → <b>จริง</b> (ทุก $x \in (0, 1)$ ใช้ได้)
<b>ค.</b> เมื่อ $x \lt 0$ เช่น $x = -1$ ได้ $-1 + (-1) = -2 \lt 2$ ทำให้เหตุจริงแต่ผลเท็จ → <b>เท็จ</b>
(อสมการ $x + \tfrac1x \ge 2$ จริงเฉพาะ $x \gt 0$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"นิเสธของประโยคที่มีตัวบ่งปริมาณ",
        q=r"""นิเสธของข้อความ $\forall x\,[P(x)] \to \exists x\,[Q(x)]$ คือข้อใด""",
        choices=[
            r"$\exists x\,[\sim P(x)] \to \forall x\,[\sim Q(x)]$",
            r"$\forall x\,[P(x)] \wedge \exists x\,[\sim Q(x)]$",
            r"$\exists x\,[\sim P(x)] \vee \exists x\,[Q(x)]$",
            r"$\forall x\,[P(x)] \wedge \forall x\,[\sim Q(x)]$",
            r"$\exists x\,[P(x) \wedge \sim Q(x)]$",
        ],
        answer=4,
        sol=r"""มองเป็นรูปแบบ $A \to B$ เมื่อ $A$: $\forall x\,[P(x)]$ และ $B$: $\exists x\,[Q(x)]$
นิเสธ $\sim(A \to B) \equiv A \wedge \sim B$
- $A$ คงเดิม: $\forall x\,[P(x)]$
- $\sim B \equiv \sim \exists x\,[Q(x)] \equiv \forall x\,[\sim Q(x)]$
ได้ $\forall x\,[P(x)] \wedge \forall x\,[\sim Q(x)]$
<b>กับดัก:</b> ตัวเลือก 2 นิเสธ $\exists$ ผิด (ต้องเปลี่ยนเป็น $\forall$) และตัวเลือก 5 เป็นนิเสธของ $\forall x\,[P(x) \to Q(x)]$ ซึ่งเป็นคนละประโยค

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"การอ้างเหตุผลที่มีตัวบ่งปริมาณ",
        q=r"""การอ้างเหตุผลเกี่ยวกับแพทย์และผู้จบปริญญาในข้อใด<b>สมเหตุสมผล</b>""",
        choices=[
            r"เหตุ: แพทย์ทุกคนจบปริญญา / สมชายจบปริญญา ผล: สมชายเป็นแพทย์",
            r"เหตุ: แพทย์ทุกคนจบปริญญา / สมชายไม่ได้เป็นแพทย์ ผล: สมชายไม่ได้จบปริญญา",
            r"เหตุ: แพทย์บางคนเป็นนักวิ่ง / นักวิ่งบางคนเป็นนักร้อง ผล: แพทย์บางคนเป็นนักร้อง",
            r"เหตุ: แพทย์ทุกคนจบปริญญา / คนที่จบปริญญาบางคนว่างงาน ผล: แพทย์บางคนว่างงาน",
            r"เหตุ: แพทย์ทุกคนจบปริญญา / สมชายไม่ได้จบปริญญา ผล: สมชายไม่ได้เป็นแพทย์",
        ],
        answer=5,
        sol=r"""ให้ $D(x)$: $x$ เป็นแพทย์, $G(x)$: $x$ จบปริญญา เหตุหลักคือ $\forall x\,[D(x) \to G(x)]$ (เซตแพทย์อยู่ภายในเซตคนจบปริญญา)
<b>ตัวเลือก 5:</b> สมชายไม่อยู่ในเซตคนจบปริญญา จึงไม่อยู่ในเซตแพทย์ซึ่งเป็นสับเซต (Modus Tollens) → <b>สมเหตุสมผล</b>
<b>ตัวเลือก 1:</b> สมชายอาจจบปริญญาแต่เป็นอาชีพอื่น (ยืนยันผล) → ไม่สมเหตุสมผล
<b>ตัวเลือก 2:</b> คนที่ไม่ใช่แพทย์อาจจบปริญญาได้ (ปฏิเสธเหตุ) → ไม่สมเหตุสมผล
<b>ตัวเลือก 3:</b> นักวิ่งที่เป็นแพทย์กับนักวิ่งที่เป็นนักร้องอาจเป็นคนละกลุ่มกัน → ไม่สมเหตุสมผล
<b>ตัวเลือก 4:</b> คนจบปริญญาที่ว่างงานอาจไม่ใช่แพทย์เลย → ไม่สมเหตุสมผล
(ตรวจด้วยแผนภาพเวนน์: หาภาพที่เหตุจริงแต่ผลเท็จได้ในตัวเลือก 1–4)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"รูปแบบที่สมมูลกัน",
        q=r"""ในรูปแบบประพจน์ต่อไปนี้ มีกี่รูปแบบที่สมมูลกับ $p \to q$
$\sim p \vee q$, $\quad q \to p$, $\quad \sim(p \wedge \sim q)$, $\quad (p \vee q) \leftrightarrow q$, $\quad (p \wedge q) \leftrightarrow p$, $\quad \sim p \to \sim q$""",
        choices=[r"$2$", r"$3$", r"$4$", r"$5$", r"$6$"],
        answer=3,
        sol=r"""ตรวจทีละรูปแบบ (เทียบกับ $p \to q$ ซึ่งเท็จเฉพาะ $p \equiv T, q \equiv F$)
1. $\sim p \vee q$ — สมมูลตามนิยาม ✓
2. $q \to p$ — เท็จที่ $p \equiv F, q \equiv T$ ซึ่ง $p \to q$ จริง ✗
3. $\sim(p \wedge \sim q) \equiv \sim p \vee q$ ✓
4. $(p \vee q) \leftrightarrow q$: ถ้า $q \equiv T$ ได้ $T \leftrightarrow T \equiv T$; ถ้า $q \equiv F$ ได้ $p \leftrightarrow F \equiv \sim p$ ซึ่งตรงกับ $p \to F \equiv \sim p$ ✓
5. $(p \wedge q) \leftrightarrow p$: ถ้า $p \equiv F$ ได้ $F \leftrightarrow F \equiv T$; ถ้า $p \equiv T$ ได้ $q \leftrightarrow T \equiv q$ ซึ่งตรงกับ $T \to q \equiv q$ ✓
6. $\sim p \to \sim q \equiv q \to p$ ✗
รวม 4 รูปแบบ
(ข้อ 4 และ 5 ตรงกับข้อเท็จจริงทางเซต: $A \subset B \iff A \cup B = B \iff A \cap B = A$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"การหาค่าความจริงย้อนกลับ",
        q=r"""ถ้า $\sim p \to (q \wedge r)$ มีค่าความจริงเป็นเท็จ และ $q \to r$ มีค่าความจริงเป็นจริง ข้อใดมีค่าความจริงเป็น<b>จริงแน่นอน</b>""",
        choices=[r"$r \to q$", r"$\sim p \wedge \sim q$", r"$p \vee r$", r"$q \leftrightarrow r$", r"$(p \vee r) \wedge \sim q$"],
        answer=2,
        sol=r"""$\sim p \to (q \wedge r) \equiv F$ ต้องมี $\sim p \equiv T$ (คือ $p \equiv F$) และ $q \wedge r \equiv F$
จาก $q \to r \equiv T$: ถ้า $q \equiv T$ จะต้อง $r \equiv T$ ทำให้ $q \wedge r \equiv T$ ขัดแย้ง ดังนั้น $q \equiv F$
ส่วน $r$ เป็นได้ทั้ง $T$ และ $F$ (ทั้งสองกรณีสอดคล้องเงื่อนไข)
<b>ตัวเลือก 1:</b> $r \to F \equiv \sim r$ ขึ้นกับ $r$
<b>ตัวเลือก 2:</b> $T \wedge T \equiv T$ → <b>จริงแน่นอน</b>
<b>ตัวเลือก 3:</b> $F \vee r \equiv r$ ขึ้นกับ $r$
<b>ตัวเลือก 4:</b> $F \leftrightarrow r \equiv \sim r$ ขึ้นกับ $r$
<b>ตัวเลือก 5:</b> $(F \vee r) \wedge T \equiv r$ ขึ้นกับ $r$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"สัจนิรันดร์",
        q=r"""รูปแบบประพจน์ในข้อใด<b>ไม่เป็น</b>สัจนิรันดร์ (เมื่อ $p, q, r$ เป็นประพจน์ใด ๆ)""",
        choices=[
            r"$\big((p \vee q) \to r\big) \to (p \to r)$",
            r"$\big(p \to (q \wedge r)\big) \to (p \to q)$",
            r"$\big((p \to q) \to r\big) \to \big(p \to (q \to r)\big)$",
            r"$\big((p \wedge q) \to r\big) \to \big((p \to r) \vee (q \to r)\big)$",
            r"$\big((p \to r) \vee (q \to r)\big) \to \big((p \vee q) \to r\big)$",
        ],
        answer=5,
        sol=r"""<b>ตัวเลือก 5:</b> ลอง $p \equiv T, q \equiv F, r \equiv F$
เหตุ: $p \to r \equiv F$ แต่ $q \to r \equiv F \to F \equiv T$ จึง "หรือ" $\equiv T$
ผล: $(T \vee F) \to F \equiv F$ ได้ $T \to F \equiv F$ → <b>ไม่เป็นสัจนิรันดร์</b>
<b>ตัวเลือกอื่นเป็นสัจนิรันดร์:</b>
1: ถ้า $p \vee q \to r$ จริงและ $p$ จริง แล้ว $p \vee q$ จริง จึง $r$ จริง
2: ถ้า $p$ ให้ $q \wedge r$ ก็ต้องให้ $q$
3: ถ้าผลเป็นเท็จต้องมี $p \equiv T, q \equiv T, r \equiv F$ ซึ่งทำให้เหตุ $(T \to T) \to F \equiv F$ ไม่ขัดแย้งไม่ได้ จึงเป็นเท็จไม่ได้
4: ด้านขวา $\equiv \sim p \vee \sim q \vee r \equiv (p \wedge q) \to r$ สองข้างสมมูลกัน

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"ตัวบ่งปริมาณสองตัวบนเอกภพจำกัด",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{1, 2, 3, 4\}$ พิจารณาข้อความต่อไปนี้
ก. $\forall x\,\exists y\,[x + y \text{ เป็นจำนวนเฉพาะ}]$
ข. $\exists y\,\forall x\,[x + y \text{ เป็นจำนวนเฉพาะ}]$
ค. $\exists x\,\forall y\,[xy \text{ เป็นจำนวนคู่}]$
ข้อใดถูกต้อง""",
        choices=[r"ก. จริงเพียงข้อเดียว", r"ก. และ ข. จริง แต่ ค. เท็จ", r"ก. และ ค. จริง แต่ ข. เท็จ", r"ข. และ ค. จริง แต่ ก. เท็จ", r"จริงทั้ง ก. ข. และ ค."],
        answer=3,
        sol=r"""<b>ก.</b> หา $y$ ให้แต่ละ $x$: $x = 1 \to y = 1$ ($2$), $x = 2 \to y = 1$ ($3$), $x = 3 \to y = 2$ ($5$), $x = 4 \to y = 1$ ($5$) → <b>จริง</b>
<b>ข.</b> ต้องมี $y$ ตัวเดียวที่ใช้ได้กับทุก $x$
$y = 1$: $x + 1 = 2, 3, 4, 5$ แต่ $4$ ไม่เป็นจำนวนเฉพาะ
$y = 2$: ได้ $3, 4, \dots$ มี $4$; $y = 3$: ได้ $4, \dots$; $y = 4$: ได้ $5, 6, \dots$ มี $6$
ไม่มี $y$ ใดใช้ได้ → <b>เท็จ</b>
<b>ค.</b> เลือก $x = 2$ (หรือ 4) ได้ $2y$ เป็นจำนวนคู่ทุก $y$ → <b>จริง</b>

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"เซตคำตอบของประโยคเปิด",
        q=r"""กำหนดเอกภพสัมพัทธ์เป็นเซตของจำนวนจริง ให้ $P(x)$: $x^2 - x - 6 \le 0$ และ $Q(x)$: $|x| \gt 1$ เซตคำตอบของ $\sim\big(P(x) \to Q(x)\big)$ คือข้อใด""",
        choices=[r"$[-1, 1]$", r"$[-2, 3]$", r"$(-1, 1)$", r"$[-2, -1) \cup (1, 3]$", r"$(-\infty, -1) \cup (1, \infty)$"],
        answer=1,
        sol=r"""$\sim(P \to Q) \equiv P \wedge \sim Q$ จึงหาอินเตอร์เซกชันของเซตคำตอบ
<b>$P(x)$:</b> $(x - 3)(x + 2) \le 0 \iff -2 \le x \le 3$
<b>$\sim Q(x)$:</b> $|x| \le 1 \iff -1 \le x \le 1$
$$[-2, 3] \cap [-1, 1] = [-1, 1]$$
<b>กับดัก:</b> ตัวเลือก 5 คือเซตคำตอบของ $P(x) \to Q(x)$ เอง (ไม่ใช่นิเสธ)

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"ตัวบ่งปริมาณสองตัวบนจำนวนจริง",
        q=r"""กำหนดเอกภพสัมพัทธ์เป็นเซตของจำนวนจริง ข้อความต่อไปนี้มีค่าความจริงเป็นจริงกี่ข้อ
(1) $\forall x\,\exists y\,[x^2 \lt y \lt x^2 + 1]$
(2) $\exists y\,\forall x\,[y \le x^2]$
(3) $\forall y\,\exists x\,[x^2 - 2x = y]$
(4) $\exists x\,\forall y\,[xy = y]$
(5) $\forall x\,\exists y\,[xy = 1]$""",
        choices=[r"$1$", r"$2$", r"$3$", r"$4$", r"$5$"],
        answer=3,
        sol=r"""<b>(1)</b> ทุก $x$ เลือก $y = x^2 + \tfrac12$ ได้ → จริง
<b>(2)</b> เลือก $y = 0$ (หรือค่าลบ) ได้ $0 \le x^2$ ทุก $x$ → จริง
<b>(3)</b> $x^2 - 2x = (x - 1)^2 - 1 \ge -1$ จึงเมื่อ $y = -2$ ไม่มี $x$ ที่ใช้ได้ → เท็จ
<b>(4)</b> เลือก $x = 1$ ได้ $1 \cdot y = y$ ทุก $y$ → จริง
<b>(5)</b> เมื่อ $x = 0$ ได้ $0 \cdot y = 0 \ne 1$ ทุก $y$ → เท็จ
จริง 3 ข้อ

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"การอ้างเหตุผล",
        q=r"""พิจารณาการอ้างเหตุผลต่อไปนี้
ก. เหตุ: $p \to q$, $\sim r \to \sim q$, $\sim r$ ผล: $\sim p$
ข. เหตุ: $p \vee q$, $q \to r$, $\sim r$ ผล: $p$
ค. เหตุ: $p \to (q \wedge r)$, $\sim q$ ผล: $\sim p \wedge r$
ข้อใดถูกต้อง""",
        choices=[r"ก. สมเหตุสมผลเพียงข้อเดียว", r"ก. และ ข. สมเหตุสมผล แต่ ค. ไม่สมเหตุสมผล", r"ก. และ ค. สมเหตุสมผล แต่ ข. ไม่สมเหตุสมผล", r"ข. และ ค. สมเหตุสมผล แต่ ก. ไม่สมเหตุสมผล", r"สมเหตุสมผลทั้ง ก. ข. และ ค."],
        answer=2,
        sol=r"""<b>ก.</b> จาก $\sim r$ และ $\sim r \to \sim q$ ได้ $\sim q$ จากนั้น $p \to q$ กับ $\sim q$ ได้ $\sim p$ → <b>สมเหตุสมผล</b>
<b>ข.</b> จาก $\sim r$ และ $q \to r$ ได้ $\sim q$ (Modus Tollens) แล้ว $p \vee q$ กับ $\sim q$ ได้ $p$ → <b>สมเหตุสมผล</b>
<b>ค.</b> จาก $\sim q$ ได้ $q \wedge r \equiv F$ จึง $p \equiv F$ ($\sim p$ ถูก) แต่ $r$ ไม่ถูกบังคับค่า
ตัวอย่างค้าน: $p \equiv F, q \equiv F, r \equiv F$ เหตุจริงทั้งหมด แต่ผล $\sim p \wedge r \equiv F$ → <b>ไม่สมเหตุสมผล</b>

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"นิเสธของตัวบ่งปริมาณซ้อน",
        q=r"""นิเสธของ $\exists x\,\forall y\,[P(x, y)] \wedge \forall x\,[Q(x)]$ คือข้อใด""",
        choices=[
            r"$\forall x\,\exists y\,[\sim P(x, y)] \wedge \exists x\,[\sim Q(x)]$",
            r"$\exists x\,\forall y\,[\sim P(x, y)] \vee \exists x\,[\sim Q(x)]$",
            r"$\forall x\,\forall y\,[\sim P(x, y)] \vee \forall x\,[\sim Q(x)]$",
            r"$\forall y\,\exists x\,[\sim P(x, y)] \vee \exists x\,[\sim Q(x)]$",
            r"$\forall x\,\exists y\,[\sim P(x, y)] \vee \exists x\,[\sim Q(x)]$",
        ],
        answer=5,
        sol=r"""<b>ขั้นที่ 1</b> นิเสธของ "และ" คือ "หรือ" ของนิเสธ (เดอมอร์แกน)
$$\sim \exists x\,\forall y\,[P(x,y)] \;\vee\; \sim \forall x\,[Q(x)]$$
<b>ขั้นที่ 2</b> นิเสธตัวบ่งปริมาณทีละตัวโดย<b>คงลำดับตัวแปร</b>
- $\sim \exists x\,\forall y\,[P] \equiv \forall x\,\sim\forall y\,[P] \equiv \forall x\,\exists y\,[\sim P(x, y)]$
- $\sim \forall x\,[Q(x)] \equiv \exists x\,[\sim Q(x)]$
ได้ $\forall x\,\exists y\,[\sim P(x, y)] \vee \exists x\,[\sim Q(x)]$
<b>กับดัก:</b> ตัวเลือก 1 ลืมเปลี่ยน $\wedge$ เป็น $\vee$; ตัวเลือก 4 สลับลำดับ $x, y$ ซึ่งเปลี่ยนความหมาย

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"การหาค่าความจริงย้อนกลับ",
        q=r"""ถ้า $p \to q$ มีค่าความจริงเป็นจริง และ $q \to r$ มีค่าความจริงเป็นเท็จ โดยไม่ทราบค่าความจริงของ $s$ ข้อใด<b>ไม่สามารถ</b>บอกค่าความจริงได้แน่นอน""",
        choices=[
            r"$\big((p \vee s) \wedge \sim r\big) \to q$",
            r"$p \vee q$",
            r"$r \to (p \wedge s)$",
            r"$(p \wedge \sim r) \leftrightarrow s$",
            r"$q \wedge \sim r$",
        ],
        answer=4,
        sol=r"""$q \to r \equiv F$ ได้ $q \equiv T$, $r \equiv F$ และ $p \to q \equiv p \to T \equiv T$ เสมอ จึง<b>ไม่ทราบค่า $p$</b> (และไม่ทราบ $s$)
<b>ตัวเลือก 1:</b> ผลคือ $q \equiv T$ จึงทั้งประโยค $\equiv T$ แน่นอน
<b>ตัวเลือก 2:</b> $p \vee T \equiv T$ แน่นอน
<b>ตัวเลือก 3:</b> เหตุ $r \equiv F$ จึง $\equiv T$ แน่นอน
<b>ตัวเลือก 4:</b> $p \wedge \sim r \equiv p \wedge T \equiv p$ จึงได้ $p \leftrightarrow s$ ซึ่งขึ้นกับทั้ง $p$ และ $s$ → <b>บอกไม่ได้</b>
<b>ตัวเลือก 5:</b> $T \wedge T \equiv T$ แน่นอน

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ตัวเชื่อมที่นิยามใหม่",
        q=r"""นิยามตัวเชื่อม $p \downarrow q \equiv \sim p \wedge \sim q$ ข้อใดสมมูลกับ $p \to q$""",
        choices=[
            r"$\big((p \downarrow p) \downarrow q\big) \downarrow \big((p \downarrow p) \downarrow q\big)$",
            r"$(p \downarrow p) \downarrow q$",
            r"$(p \downarrow q) \downarrow (p \downarrow q)$",
            r"$\big(p \downarrow (q \downarrow q)\big) \downarrow \big(p \downarrow (q \downarrow q)\big)$",
            r"$p \downarrow (q \downarrow q)$",
        ],
        answer=1,
        sol=r"""สมบัติพื้นฐานของ $\downarrow$ (NOR):
- $A \downarrow A \equiv \sim A \wedge \sim A \equiv \sim A$
- $A \downarrow B \equiv \sim(A \vee B)$ จึง $(A \downarrow B) \downarrow (A \downarrow B) \equiv \sim\sim(A \vee B) \equiv A \vee B$
<b>สร้าง $p \to q \equiv \sim p \vee q$:</b> ให้ $A = p \downarrow p \equiv \sim p$ และ $B = q$
$$A \vee B \equiv (A \downarrow B) \downarrow (A \downarrow B) = \big((p \downarrow p) \downarrow q\big) \downarrow \big((p \downarrow p) \downarrow q\big)$$
<b>ตัวเลือกอื่น:</b> 2 $\equiv \sim(\sim p \vee q) \equiv p \wedge \sim q$; 3 $\equiv p \vee q$; 4 $\equiv p \vee \sim q \equiv q \to p$; 5 $\equiv \sim(p \vee \sim q) \equiv \sim p \wedge q$

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"ตัวบ่งปริมาณซ้อนบนเอกภพจำกัด",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{-2, -1, 0, 1, 2, 3\}$ จำนวนสมาชิก $x$ ใน $U$ ที่ทำให้ $\forall y\,[x \le y \to x^2 \le y^2]$ เป็นจริง (เมื่อ $y \in U$) มีกี่ตัว""",
        choices=[r"$1$", r"$2$", r"$3$", r"$4$", r"$6$"],
        answer=4,
        sol=r"""<b>กรณี $x \ge 0$:</b> ทุก $y \ge x \ge 0$ ทำให้ $y^2 \ge x^2$ (ฟังก์ชันกำลังสองเพิ่มบน $[0, \infty)$) และ $y \lt x$ ทำให้เหตุเท็จ ประโยคจริง → ใช้ได้: $x = 0, 1, 2, 3$
<b>กรณี $x \lt 0$:</b> เลือก $y = 0 \ge x$ ได้ $x^2 \le 0$ เป็นเท็จ (เพราะ $x^2 \gt 0$) → ใช้ไม่ได้: $x = -2, -1$
จำนวนที่ใช้ได้ $= 4$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ค่าความจริงขึ้นกับเอกภพสัมพัทธ์",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. เมื่อเอกภพสัมพัทธ์เป็นเซตของจำนวนนับ $\forall x\,[x^2 \gt 1 \to x \gt 1]$ เป็นจริง
ข. เมื่อเอกภพสัมพัทธ์เป็นเซตของจำนวนเต็ม $\forall x\,[x^2 \gt 1 \to x \gt 1]$ เป็นจริง
ค. เมื่อเอกภพสัมพัทธ์เป็นเซตของจำนวนเต็ม $\exists x\,[x^2 \lt 2x]$ เป็นจริง
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเพียงข้อเดียว", r"ก. และ ข. ถูก แต่ ค. ผิด", r"ก. และ ค. ถูก แต่ ข. ผิด", r"ข. และ ค. ถูก แต่ ก. ผิด", r"ถูกทั้ง ก. ข. และ ค."],
        answer=3,
        sol=r"""<b>ก.</b> บนจำนวนนับ $x^2 \gt 1$ เมื่อ $x \ge 2$ ซึ่งทำให้ $x \gt 1$ จริง ส่วน $x = 1$ ทำให้เหตุเท็จ → ประโยคจริง → ข้อความ ก. <b>ถูก</b>
<b>ข.</b> บนจำนวนเต็ม $x = -2$: $4 \gt 1$ จริง แต่ $-2 \gt 1$ เท็จ → ประโยคเป็นเท็จ → ข้อความ ข. <b>ผิด</b>
<b>ค.</b> $x^2 \lt 2x \iff x(x - 2) \lt 0 \iff 0 \lt x \lt 2$ มีจำนวนเต็ม $x = 1$ ($1 \lt 2$) → ประโยคจริง → ข้อความ ค. <b>ถูก</b>

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"การอ้างเหตุผลแบบไดเลมมา",
        q=r"""กำหนดเหตุ: (1) $p \to q$ (2) $r \to s$ (3) $p \vee r$
ผลในข้อใดทำให้การอ้างเหตุผลนี้<b>สมเหตุสมผล</b>""",
        choices=[r"$q \wedge s$", r"$q$", r"$p \wedge r$", r"$q \to s$", r"$q \vee s$"],
        answer=5,
        sol=r"""นี่คือรูปแบบ constructive dilemma: จาก (3) มี $p$ หรือ $r$ จริงอย่างน้อยหนึ่งตัว
- ถ้า $p$ จริง จาก (1) ได้ $q$
- ถ้า $r$ จริง จาก (2) ได้ $s$
จึงสรุปได้ว่า $q \vee s$ จริงเสมอ
<b>ตัวอย่างค้านของตัวเลือกอื่น:</b> $p \equiv T, q \equiv T, r \equiv F, s \equiv F$ ทำให้เหตุจริงทั้งหมด แต่ $q \wedge s$, $p \wedge r$, $q \to s$ เป็นเท็จ; $p \equiv F, q \equiv F, r \equiv T, s \equiv T$ ทำให้ผล $q$ เป็นเท็จ

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"สัจนิรันดร์ของ ก็ต่อเมื่อ",
        q=r"""ในรูปแบบประพจน์ต่อไปนี้ มีกี่รูปแบบที่เป็นสัจนิรันดร์
(1) $(p \leftrightarrow q) \to (p \to q)$
(2) $(p \to q) \to (p \leftrightarrow q)$
(3) $(p \leftrightarrow q) \vee (p \leftrightarrow \sim q)$
(4) $\big((p \leftrightarrow q) \wedge (q \leftrightarrow r)\big) \to (p \leftrightarrow r)$
(5) $(p \leftrightarrow q) \to (p \vee q)$""",
        choices=[r"$1$", r"$2$", r"$3$", r"$4$", r"$5$"],
        answer=3,
        sol=r"""<b>(1)</b> $p \leftrightarrow q \equiv (p \to q) \wedge (q \to p)$ ซึ่งให้ $p \to q$ เสมอ → สัจนิรันดร์
<b>(2)</b> ที่ $p \equiv F, q \equiv T$: $T \to F \equiv F$ → ไม่เป็น
<b>(3)</b> $q$ กับ $\sim q$ ตัวหนึ่งต้องมีค่าเท่ากับ $p$ เสมอ จึงวงเล็บหนึ่งจริงเสมอ → สัจนิรันดร์
<b>(4)</b> ถ้า $p, q$ ค่าเหมือนกัน และ $q, r$ ค่าเหมือนกัน แล้ว $p, r$ ค่าเหมือนกัน (สมบัติถ่ายทอด) → สัจนิรันดร์
<b>(5)</b> ที่ $p \equiv F, q \equiv F$: $T \to F \equiv F$ → ไม่เป็น
รวม 3 รูปแบบ

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ตารางค่าความจริง",
        q=r"""จำนวนกรณีของค่าความจริง $(p, q, r)$ ที่ทำให้ $(p \to q) \wedge (q \to r) \wedge (r \to p)$ เป็นจริง มีกี่กรณี""",
        choices=[r"$1$", r"$2$", r"$3$", r"$4$", r"$8$"],
        answer=2,
        sol=r"""ถ้ามีตัวใดตัวหนึ่งจริง ลูกโซ่ $p \to q \to r \to p$ จะบังคับให้ตัวถัดไปจริงต่อกันไปจนครบวง
เช่น $p \equiv T$ ทำให้ $q \equiv T$ (จาก $p \to q$) แล้ว $r \equiv T$ (จาก $q \to r$)
ถ้ามีตัวใดเท็จ ย้อนลูกโซ่: $q \equiv F$ บังคับ $p \equiv F$ (จาก $p \to q$) และ $r \equiv F$ บังคับ $q \equiv F$ เป็นต้น จึงต้องเท็จหมด
ดังนั้นเป็นจริงเฉพาะกรณี $(T, T, T)$ และ $(F, F, F)$ รวม 2 กรณี
(รูปแบบนี้สมมูลกับ "$p, q, r$ มีค่าความจริงเหมือนกันทั้งหมด")

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"นิเสธของข้อความทางคณิตศาสตร์",
        q=r"""นิเสธของข้อความ "สำหรับจำนวนจริง $x$ ทุกตัว ถ้า $x^2 = 4$ แล้ว $x = 2$ หรือ $x = -2$" คือข้อใด""",
        choices=[
            r"มีจำนวนจริง $x$ ที่ $x^2 = 4$ และ $x \ne 2$ และ $x \ne -2$",
            r"มีจำนวนจริง $x$ ที่ $x^2 = 4$ และ ($x \ne 2$ หรือ $x \ne -2$)",
            r"สำหรับจำนวนจริง $x$ ทุกตัว ถ้า $x^2 \ne 4$ แล้ว $x \ne 2$ และ $x \ne -2$",
            r"มีจำนวนจริง $x$ ที่ $x^2 \ne 4$ และ ($x = 2$ หรือ $x = -2$)",
            r"สำหรับจำนวนจริง $x$ ทุกตัว $x^2 = 4$ และ $x \ne 2$ และ $x \ne -2$",
        ],
        answer=1,
        sol=r"""รูปแบบ: $\forall x\,[A(x) \to (B(x) \vee C(x))]$ เมื่อ $A$: $x^2 = 4$, $B$: $x = 2$, $C$: $x = -2$
นิเสธ:
$$\exists x\,[\sim(A \to (B \vee C))] \equiv \exists x\,[A \wedge \sim(B \vee C)] \equiv \exists x\,[A \wedge \sim B \wedge \sim C]$$
แปลเป็นภาษา: "มีจำนวนจริง $x$ ที่ $x^2 = 4$ และ $x \ne 2$ และ $x \ne -2$"
<b>กับดัก:</b> ตัวเลือก 2 ใช้ "หรือ" ซึ่งผิดกฎเดอมอร์แกน (และจะทำให้นิเสธเป็นจริง เพราะ $x = 2$ ก็ทำให้ $x \ne -2$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"สมบัติของตัวเชื่อม",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. $(p \leftrightarrow q) \leftrightarrow r \equiv p \leftrightarrow (q \leftrightarrow r)$
ข. $(p \to q) \to r \equiv p \to (q \to r)$
ค. $(p \vee q) \to r \equiv (p \to r) \wedge (q \to r)$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเพียงข้อเดียว", r"ก. และ ค. ถูก แต่ ข. ผิด", r"ก. และ ข. ถูก แต่ ค. ผิด", r"ข. และ ค. ถูก แต่ ก. ผิด", r"ถูกทั้ง ก. ข. และ ค."],
        answer=2,
        sol=r"""<b>ก.</b> ตัวเชื่อม $\leftrightarrow$ มีสมบัติการเปลี่ยนกลุ่ม: ทั้งสองข้างเป็นจริงเมื่อจำนวนตัวที่เป็นเท็จใน $p, q, r$ เป็นจำนวนคู่ (ตรวจได้ทั้ง 8 กรณี) → <b>ถูก</b>
<b>ข.</b> ที่ $p \equiv F, q \equiv F, r \equiv F$: ด้านซ้าย $(F \to F) \to F \equiv T \to F \equiv F$ ด้านขวา $F \to (\dots) \equiv T$ → <b>ผิด</b> ($\to$ ไม่มีสมบัติการเปลี่ยนกลุ่ม)
<b>ค.</b> $(p \vee q) \to r \equiv \sim(p \vee q) \vee r \equiv (\sim p \wedge \sim q) \vee r \equiv (\sim p \vee r) \wedge (\sim q \vee r) \equiv (p \to r) \wedge (q \to r)$ → <b>ถูก</b>

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"เซตคำตอบของประโยคเปิดที่มีตัวบ่งปริมาณ",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{1, 2, 3, \dots, 10\}$ ให้ $A$ เป็นเซตคำตอบของ $\exists y\,[x = 2y]$ และ $B$ เป็นเซตคำตอบของ $\forall y\,[y \text{ หาร } x \text{ ลงตัว} \to y \le 5]$ (เมื่อ $y \in U$) แล้ว $n(A \cup B)$ เท่ากับเท่าใด""",
        choices=[r"$6$", r"$7$", r"$10$", r"$8$", r"$5$"],
        answer=4,
        sol=r"""<b>หา $A$:</b> $x = 2y$ โดย $y \in U$ คือ $x$ เป็นจำนวนคู่ ($y = 1, \dots, 5$ ให้ $x = 2, 4, \dots, 10$) ได้ $A = \{2, 4, 6, 8, 10\}$
<b>หา $B$:</b> ทุกตัวหารของ $x$ (ใน $U$) ต้องไม่เกิน 5 แต่ $x$ หารตัวเองลงตัวเสมอ จึงต้องมี $x \le 5$
และถ้า $x \le 5$ ตัวหารทุกตัวของ $x$ ก็ไม่เกิน $x \le 5$ จริง ได้ $B = \{1, 2, 3, 4, 5\}$
<b>$A \cup B$</b> $= \{1, 2, 3, 4, 5, 6, 8, 10\}$ มี 8 สมาชิก

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"การหาค่าความจริงย้อนกลับ",
        q=r"""ถ้า $\big((p \wedge q) \to r\big) \wedge (r \to \sim p)$ มีค่าความจริงเป็นจริง และ $p$ มีค่าความจริงเป็นจริง ข้อใดมีค่าความจริงเป็น<b>จริง</b>""",
        choices=[r"$\sim q \wedge \sim r$", r"$q \vee r$", r"$p \to q$", r"$p \leftrightarrow r$", r"$r \vee (p \wedge q)$"],
        answer=1,
        sol=r"""ทั้งสองวงเล็บต้องเป็นจริง
<b>จาก $r \to \sim p \equiv T$:</b> $\sim p \equiv F$ จึงต้องมี $r \equiv F$
<b>จาก $(p \wedge q) \to r \equiv T$:</b> ผล $r \equiv F$ จึงต้องมี $p \wedge q \equiv F$ และเพราะ $p \equiv T$ ได้ $q \equiv F$
สรุป $p \equiv T$, $q \equiv F$, $r \equiv F$
<b>ตัวเลือก 1:</b> $T \wedge T \equiv T$ → จริง
<b>ตัวเลือก 2:</b> $F \vee F \equiv F$
<b>ตัวเลือก 3:</b> $T \to F \equiv F$
<b>ตัวเลือก 4:</b> $T \leftrightarrow F \equiv F$
<b>ตัวเลือก 5:</b> $F \vee F \equiv F$

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"การอ้างเหตุผลด้วยแผนภาพ",
        q=r"""พิจารณาการอ้างเหตุผลต่อไปนี้
ก. เหตุ: จำนวนเฉพาะทุกตัวที่มากกว่า 2 เป็นจำนวนคี่ / 91 เป็นจำนวนคี่ที่มากกว่า 2 ผล: 91 เป็นจำนวนเฉพาะ
ข. เหตุ: นักกีฬาทุกคนแข็งแรง / มีนักเรียนบางคนเป็นนักกีฬา ผล: มีนักเรียนบางคนแข็งแรง
ค. เหตุ: ไม่มีแมวตัวใดบินได้ / สิ่งที่บินได้บางสิ่งเป็นนก ผล: นกบางตัวไม่ใช่แมว
การอ้างเหตุผลข้อใดสมเหตุสมผล""",
        choices=[r"ก. เท่านั้น", r"ข. เท่านั้น", r"ก. และ ข. เท่านั้น", r"ก. ข. และ ค.", r"ข. และ ค. เท่านั้น"],
        answer=5,
        sol=r"""ใช้แผนภาพเวนน์–ออยเลอร์ตรวจ
<b>ก.</b> เซตจำนวนเฉพาะ ($\gt 2$) อยู่ภายในเซตจำนวนคี่ การรู้ว่า 91 อยู่ในเซตจำนวนคี่ไม่ได้บอกว่าอยู่ในเซตย่อย (จริง ๆ $91 = 7 \times 13$ ไม่เป็นจำนวนเฉพาะ) → <b>ไม่สมเหตุสมผล</b> (แม้ผลจะเป็นเท็จหรือจริง ก็ตัดสินจากรูปแบบ)
<b>ข.</b> นักกีฬาอยู่ในเซตคนแข็งแรง และมีนักเรียนอย่างน้อยหนึ่งคนในเซตนักกีฬา คนนั้นจึงแข็งแรงด้วย → <b>สมเหตุสมผล</b>
<b>ค.</b> เซตแมวกับเซตสิ่งที่บินได้ไม่มีส่วนร่วมกัน มีนกอย่างน้อยหนึ่งตัวที่บินได้ นกตัวนั้นจึงไม่ใช่แมว → <b>สมเหตุสมผล</b>

ตอบ ข้อ 5""",
    ),
    # ---------------- เติมคำตอบ ----------------
    dict(
        level=3,
        topic=r"ตารางค่าความจริง",
        q=r"""จงหาจำนวนกรณีของค่าความจริง $(p, q, r, s)$ ที่ทำให้ $(p \to q) \wedge (q \to r) \wedge (r \to s)$ เป็นจริง""",
        answer=5,
        sol=r"""เรียงตัวแปรตามลำดับ $p, q, r, s$ เงื่อนไขบอกว่า "ถ้าตัวหนึ่งจริง ตัวถัดไปต้องจริง"
ดังนั้นเมื่อพบตัวที่จริงครั้งแรก ตัวหลังจากนั้นต้องจริงทั้งหมด ลำดับค่าความจริงจึงต้องเป็นรูป $F \dots F\, T \dots T$
กรณีที่เป็นไปได้ (นับจำนวนตัวที่จริงจากท้าย 0 ถึง 4 ตัว):
$FFFF$, $FFFT$, $FFTT$, $FTTT$, $TTTT$
รวม 5 กรณี

ตอบ 5""",
    ),
    dict(
        level=3,
        topic=r"ประโยคเปิดแบบก็ต่อเมื่อ",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{1, 2, 3, \dots, 30\}$ จงหาจำนวนสมาชิกของ $U$ ที่ทำให้ประโยคเปิด "$x$ หารด้วย 2 ลงตัว ก็ต่อเมื่อ $x$ หารด้วย 3 ลงตัว" เป็นจริง""",
        answer=15,
        sol=r"""ประโยค "ก็ต่อเมื่อ" เป็นจริงเมื่อทั้งสองส่วนมีค่าความจริงเหมือนกัน
<b>จริงทั้งคู่:</b> หารด้วย 2 และ 3 ลงตัว = หารด้วย 6 ลงตัว: $\lfloor 30/6 \rfloor = 5$ ตัว
<b>เท็จทั้งคู่:</b> ไม่หารด้วย 2 และไม่หารด้วย 3
จำนวนที่หารด้วย 2 หรือ 3 ลงตัว $= 15 + 10 - 5 = 20$ ตัว จึงเหลือ $30 - 20 = 10$ ตัว
รวม $5 + 10 = 15$ ตัว

ตอบ 15""",
    ),
    dict(
        level=4,
        topic=r"ตารางค่าความจริง",
        q=r"""จงหาจำนวนกรณีของค่าความจริง $(p, q, r)$ ที่ทำให้ $\big(p \vee (q \wedge r)\big) \leftrightarrow (p \to r)$ เป็นจริง""",
        answer=3,
        sol=r"""แยกกรณีตาม $p$
<b>กรณี $p \equiv T$:</b> ด้านซ้าย $\equiv T$, ด้านขวา $\equiv T \to r \equiv r$ จึงต้องการ $r \equiv T$; $q$ อะไรก็ได้ → 2 กรณี
<b>กรณี $p \equiv F$:</b> ด้านซ้าย $\equiv q \wedge r$, ด้านขวา $\equiv F \to r \equiv T$ จึงต้องการ $q \wedge r \equiv T$ คือ $q \equiv T, r \equiv T$ → 1 กรณี
รวม $2 + 1 = 3$ กรณี
(ได้แก่ $(T,T,T)$, $(T,F,T)$, $(F,T,T)$)

ตอบ 3""",
    ),
    dict(
        level=4,
        topic=r"ประโยคเปิดสองตัวแปร",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{-3, -2, -1, 0, 1, 2, 3\}$ จงหาจำนวนคู่อันดับ $(x, y)$ เมื่อ $x, y \in U$ ที่ทำให้ประโยคเปิด "ถ้า $x \gt y$ แล้ว $x^2 \gt y^2$" เป็นจริง""",
        answer=37,
        sol=r"""ทั้งหมดมี $7 \times 7 = 49$ คู่ นับกรณีที่ประโยคเป็น<b>เท็จ</b>: $x \gt y$ แต่ $x^2 \le y^2$ คือ $x \gt y$ และ $|x| \le |y|$
แยกตาม $x$:
- $x = 3$: ต้องมี $|y| \ge 3$ และ $y \lt 3$ → $y = -3$ (1 คู่)
- $x = 2$: $|y| \ge 2$, $y \lt 2$ → $y = -2, -3$ (2 คู่)
- $x = 1$: $|y| \ge 1$, $y \lt 1$ → $y = -1, -2, -3$ (3 คู่)
- $x = 0$: $|y| \ge 0$, $y \lt 0$ → $y = -1, -2, -3$ (3 คู่)
- $x = -1$: $|y| \ge 1$, $y \lt -1$ → $y = -2, -3$ (2 คู่)
- $x = -2$: $|y| \ge 2$, $y \lt -2$ → $y = -3$ (1 คู่)
- $x = -3$: ไม่มี $y \lt -3$ (0 คู่)
รวมกรณีเท็จ $= 1 + 2 + 3 + 3 + 2 + 1 = 12$
กรณีจริง $= 49 - 12 = 37$

ตอบ 37""",
    ),
    dict(
        level=4,
        topic=r"ตัวบ่งปริมาณกับการหารลงตัว",
        q=r"""กำหนดเอกภพสัมพัทธ์ $U = \{1, 2, 3, \dots, 20\}$ จงหาจำนวนสมาชิก $x$ ใน $U$ ที่ทำให้ $\forall y\,[y \text{ หาร } x \text{ ลงตัว} \to y \text{ หาร } 24 \text{ ลงตัว}]$ เป็นจริง (เมื่อ $y \in U$)""",
        answer=7,
        sol=r"""<b>ข้อสังเกตสำคัญ:</b> $x$ หาร $x$ ลงตัวเสมอ และ $x \in U$ จึงเลือก $y = x$ ได้ ทำให้ต้องมี $x$ หาร 24 ลงตัว
<b>กลับกัน:</b> ถ้า $x$ หาร 24 ลงตัว แล้วทุกตัวหาร $y$ ของ $x$ ก็หาร 24 ลงตัว (สมบัติถ่ายทอดของการหาร) ประโยคจึงจริง
ดังนั้นคำตอบคือตัวหารของ 24 ที่อยู่ใน $U$: $1, 2, 3, 4, 6, 8, 12$ (24 เกิน 20)
จำนวน $= 7$

ตอบ 7""",
    ),
]
