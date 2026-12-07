# -*- coding: utf-8 -*-
SET = 1
QUESTIONS = [
    dict(
        level=1,
        topic=r"การบวกและการคูณด้วยสเกลาร์",
        q=r"""กำหนดให้ $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ และ $B = \begin{bmatrix} 0 & -1 \\ 2 & 1 \end{bmatrix}$ เมทริกซ์ $A + 2B$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 1 & 1 \\ 5 & 5 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 0 \\ 7 & 6 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 2 \\ 10 & 10 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 4 \\ 7 & 6 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 3 \\ 8 & 9 \end{bmatrix}$"],
        answer=2,
        sol=r"""คูณสเกลาร์ทุกสมาชิก: $2B = \begin{bmatrix} 0 & -2 \\ 4 & 2 \end{bmatrix}$
บวกสมาชิกตำแหน่งเดียวกัน:
$$A + 2B = \begin{bmatrix} 1 + 0 & 2 - 2 \\ 3 + 4 & 4 + 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 7 & 6 \end{bmatrix}$$
<b>กับดัก:</b> ตัวเลือก 1 คือ $A + B$ (ลืมคูณ $2$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"ทรานสโพส",
        q=r"""ถ้า $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}$ แล้ว $A^{t}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 4 & 5 & 6 \\ 1 & 2 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 3 & 2 & 1 \\ 6 & 5 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}$", r"$\begin{bmatrix} 6 & 3 \\ 5 & 2 \\ 4 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$"],
        answer=5,
        sol=r"""ทรานสโพสคือการเปลี่ยนแถวเป็นหลัก: สมาชิกแถวที่ $i$ หลักที่ $j$ ของ $A$ ไปอยู่แถวที่ $j$ หลักที่ $i$ ของ $A^{t}$
$A$ มีขนาด $2\times 3$ จึงได้ $A^{t}$ ขนาด $3\times 2$
• แถวที่ 1 ของ $A$ คือ $(1, 2, 3)$ กลายเป็นหลักที่ 1
• แถวที่ 2 ของ $A$ คือ $(4, 5, 6)$ กลายเป็นหลักที่ 2
$$A^{t} = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$$
<b>กับดัก:</b> ตัวเลือก 3 แค่เรียงตัวเลขใหม่เป็น $3\times 2$ โดยไม่ได้สลับแถวกับหลัก

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"การคูณเมทริกซ์",
        q=r"""ถ้า $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ และ $B = \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}$ แล้ว $AB$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 3 & 6 \\ 1 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 5 & 4 \\ 1 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 5 & 2 \\ 1 & 4 \end{bmatrix}$"],
        answer=3,
        sol=r"""สมาชิกตำแหน่ง $(i, j)$ ของ $AB$ = แถวที่ $i$ ของ $A$ คูณ (ผลคูณเชิงสเกลาร์) หลักที่ $j$ ของ $B$
• $(1,1)$: $1(3) + 2(1) = 5$
• $(1,2)$: $1(0) + 2(2) = 4$
• $(2,1)$: $0(3) + 1(1) = 1$
• $(2,2)$: $0(0) + 1(2) = 2$
$$AB = \begin{bmatrix} 5 & 4 \\ 1 & 2 \end{bmatrix}$$
<b>กับดัก:</b> ตัวเลือก 1 คูณสมาชิกตำแหน่งเดียวกัน ซึ่งไม่ใช่การคูณเมทริกซ์; ตัวเลือก 2 คือ $BA$

ตอบ ข้อ 3""",
    ),
    dict(
        level=1,
        topic=r"มิติของผลคูณเมทริกซ์",
        q=r"""ถ้า $A$ เป็นเมทริกซ์ขนาด $2\times 3$ และ $B$ เป็นเมทริกซ์ขนาด $3\times 4$ แล้ว $AB$ เป็นเมทริกซ์ขนาดใด""",
        choices=[r"$2\times 4$", r"$3\times 3$", r"$4\times 2$", r"$2\times 3$", r"หาผลคูณไม่ได้"],
        answer=1,
        sol=r"""ผลคูณ $AB$ นิยามได้เมื่อจำนวนหลักของ $A$ เท่ากับจำนวนแถวของ $B$
$A$: $2\times\underline{3}$ และ $B$: $\underline{3}\times 4$ ตัวกลางตรงกัน ($3 = 3$) จึงคูณได้
ผลลัพธ์มีขนาด (แถวของ $A$) $\times$ (หลักของ $B$) $= 2\times 4$
(ส่วน $BA$ คูณไม่ได้ เพราะ $4 \ne 2$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"ดีเทอร์มิแนนต์ 2×2",
        q=r"""ค่าของ $\begin{vmatrix} 3 & 5 \\ 2 & 4 \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$22$", r"$-2$", r"$12$", r"$2$", r"$7$"],
        answer=4,
        sol=r"""ดีเทอร์มิแนนต์ของ $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ คือ $ad - bc$ (คูณทแยงลงลบทแยงขึ้น)
$$3(4) - 5(2) = 12 - 10 = 2$$
<b>กับดัก:</b> บวกแทนลบได้ $22$ หรือลบกลับด้านได้ $-2$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"ดีเทอร์มิแนนต์ 2×2 (สมการ)",
        q=r"""ผลคูณของค่า $x$ ทั้งหมดที่ทำให้ $\begin{vmatrix} x & 2 \\ 3 & x \end{vmatrix} = 10$ เท่ากับข้อใด""",
        choices=[r"$16$", r"$4$", r"$-4$", r"$-16$", r"$0$"],
        answer=4,
        sol=r"""กระจายดีเทอร์มิแนนต์: $x\cdot x - 2\cdot 3 = x^{2} - 6$
$$x^{2} - 6 = 10 \Rightarrow x^{2} = 16 \Rightarrow x = 4 \ \text{หรือ}\ x = -4$$
ผลคูณของค่า $x$ $= 4(-4) = -16$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"เมทริกซ์ผกผัน 2×2",
        q=r"""ตัวผกผันการคูณของ $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix}$", r"$\begin{bmatrix} -3 & 1 \\ 5 & -2 \end{bmatrix}$", r"$\begin{bmatrix} 2 & -5 \\ -1 & 3 \end{bmatrix}$", r"$\begin{bmatrix} \frac12 & 1 \\ \frac15 & \frac13 \end{bmatrix}$"],
        answer=1,
        sol=r"""สูตร $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$ (สลับทแยงหลัก เปลี่ยนเครื่องหมายทแยงรอง)
$\det = 2(3) - 1(5) = 1$
$$\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}^{-1} = \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$$
<b>ตรวจ:</b> $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}\begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ ✓
(ตัวเลือก 5 กลับเศษทีละตัว ซึ่งผิด)

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"ดีเทอร์มิแนนต์ 3×3",
        q=r"""ค่าของ $\begin{vmatrix} 1 & 2 & 0 \\ 0 & 3 & 1 \\ 2 & 0 & 1 \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$7$", r"$-1$", r"$1$", r"$11$"],
        answer=2,
        sol=r"""กระจายโคแฟกเตอร์ตามแถวที่ 1
$$1\begin{vmatrix} 3 & 1 \\ 0 & 1 \end{vmatrix} - 2\begin{vmatrix} 0 & 1 \\ 2 & 1 \end{vmatrix} + 0 = 1(3 - 0) - 2(0 - 2) = 3 + 4 = 7$$
<b>ตรวจด้วยวิธีคูณทแยง (ซาร์รัส):</b> ทแยงลง $1\cdot3\cdot1 + 2\cdot1\cdot2 + 0 = 3 + 4 = 7$ ทแยงขึ้น $0 + 0 + 0 = 0$ ได้ $7 - 0 = 7$ ✓
<b>กับดัก:</b> ลืมเครื่องหมายลบของโคแฟกเตอร์ตำแหน่ง $(1,2)$ จะได้ $-1$

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"การเท่ากันของเมทริกซ์",
        q=r"""ถ้า $\begin{bmatrix} x + y & 2 \\ 3 & x - y \end{bmatrix} = \begin{bmatrix} 5 & 2 \\ 3 & 1 \end{bmatrix}$ แล้ว $xy$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$4$", r"$3$", r"$1$", r"$6$"],
        answer=5,
        sol=r"""เมทริกซ์เท่ากันเมื่อสมาชิกทุกตำแหน่งเท่ากัน
$$x + y = 5,\qquad x - y = 1$$
บวกกัน: $2x = 6 \Rightarrow x = 3$ จึงได้ $y = 2$
$$xy = 3\cdot 2 = 6$$

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"สมบัติ det(kA)",
        q=r"""ถ้า $A$ เป็นเมทริกซ์ขนาด $2\times 2$ ที่ $\det A = 3$ แล้ว $\det(2A)$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$24$", r"$12$", r"$5$", r"$8$"],
        answer=3,
        sol=r"""สมบัติ: ถ้า $A$ มีขนาด $n\times n$ แล้ว $\det(kA) = k^{n}\det A$ (เพราะคูณ $k$ ทุกแถว ดึง $k$ ออกได้แถวละครั้ง)
ที่นี่ $n = 2$:
$$\det(2A) = 2^{2}\cdot 3 = 12$$
<b>กับดัก:</b> คิด $\det(2A) = 2\det A = 6$ ซึ่งผิด

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"สมบัติ det(A⁻¹)",
        q=r"""ถ้า $A$ เป็นเมทริกซ์ที่หาตัวผกผันได้ และ $\det A = 4$ แล้ว $\det\left(A^{-1}\right)$ เท่ากับข้อใด""",
        choices=[r"$4$", r"$-4$", r"$\frac14$", r"$-\frac14$", r"$16$"],
        answer=3,
        sol=r"""จาก $AA^{-1} = I$ ใส่ดีเทอร์มิแนนต์ทั้งสองข้าง และใช้ $\det(AB) = \det A\cdot\det B$
$$\det A\cdot\det(A^{-1}) = \det I = 1 \Rightarrow \det(A^{-1}) = \frac{1}{\det A} = \frac14$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"สมบัติดีเทอร์มิแนนต์ของผลคูณ",
        q=r"""ให้ $A, B$ เป็นเมทริกซ์ขนาด $2\times 2$ โดยที่ $\det A = 2$ และ $\det B = -3$ ค่าของ $\det(3AB)$ เท่ากับข้อใด""",
        choices=[r"$-18$", r"$54$", r"$-6$", r"$-54$", r"$18$"],
        answer=4,
        sol=r"""ใช้สองสมบัติ
• $\det(AB) = \det A\cdot\det B = 2(-3) = -6$
• $\det(kM) = k^{n}\det M$ เมื่อ $n = 2$
$$\det(3AB) = 3^{2}\cdot(-6) = -54$$
<b>กับดัก:</b> ใช้ $3\det(AB) = -18$ (ลืมยกกำลังตามขนาดเมทริกซ์)

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"ไมเนอร์และโคแฟกเตอร์",
        q=r"""กำหนดให้ $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$ โคแฟกเตอร์ของสมาชิกแถวที่ 1 หลักที่ 2 คือ $C_{12}(A)$ เท่ากับข้อใด""",
        choices=[r"$-2$", r"$3$", r"$-3$", r"$6$", r"$2$"],
        answer=5,
        sol=r"""<b>ไมเนอร์ $M_{12}$:</b> ตัดแถวที่ 1 และหลักที่ 2 ออก เหลือ $\begin{vmatrix} 4 & 6 \\ 7 & 10 \end{vmatrix} = 40 - 42 = -2$
<b>โคแฟกเตอร์:</b> $C_{ij} = (-1)^{i+j}M_{ij}$ ที่นี่ $i + j = 3$ เป็นคี่
$$C_{12} = (-1)^{3}(-2) = 2$$
<b>กับดัก:</b> ตอบ $-2$ ซึ่งเป็นไมเนอร์ ไม่ใช่โคแฟกเตอร์

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"กฎของคราเมอร์",
        q=r"""ใช้กฎของคราเมอร์แก้ระบบสมการ $\begin{cases} 2x + 3y = 7 \\ x - y = 1 \end{cases}$ ค่าของ $x$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$2$", r"$3$", r"$-1$", r"$\frac75$"],
        answer=2,
        sol=r"""ดีเทอร์มิแนนต์สัมประสิทธิ์: $D = \begin{vmatrix} 2 & 3 \\ 1 & -1 \end{vmatrix} = -2 - 3 = -5$
แทนหลักของ $x$ ด้วยค่าคงตัว: $D_x = \begin{vmatrix} 7 & 3 \\ 1 & -1 \end{vmatrix} = -7 - 3 = -10$
$$x = \frac{D_x}{D} = \frac{-10}{-5} = 2$$
(และ $y = 1$) ตรวจ: $2(2) + 3(1) = 7$ ✓, $2 - 1 = 1$ ✓

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์เอกฐาน",
        q=r"""เมทริกซ์ในข้อใด<b>หาตัวผกผันการคูณไม่ได้</b>""",
        choices=[r"$\begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 4 \\ 2 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$", r"$\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$"],
        answer=1,
        sol=r"""เมทริกซ์จัตุรัสหาตัวผกผันได้ก็ต่อเมื่อดีเทอร์มิแนนต์ไม่เป็นศูนย์
• ตัวเลือก 1: $2(2) - 4(1) = 0$ → หาตัวผกผันไม่ได้ (แถวที่ 1 เป็น $2$ เท่าของแถวที่ 2)
• ตัวเลือก 2: $2 - 8 = -6$
• ตัวเลือก 3: $-1$
• ตัวเลือก 4: $9 - 1 = 8$
• ตัวเลือก 5: $0 - 1 = -1$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"กำลังของเมทริกซ์",
        q=r"""ถ้า $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ แล้ว $A^{5}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 1 & 5 \\ 0 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 5 & 5 \\ 0 & 5 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 25 \\ 0 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 4 \\ 0 & 1 \end{bmatrix}$"],
        answer=1,
        sol=r"""คำนวณทีละขั้นหาแบบรูป
$$A^{2} = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix},\quad A^{3} = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$$
แต่ละครั้งที่คูณ $A$ สมาชิกมุมขวาบนเพิ่มขึ้น $1$ จึงได้ $A^{n} = \begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}$
$$A^{5} = \begin{bmatrix} 1 & 5 \\ 0 & 1 \end{bmatrix}$$
<b>กับดัก:</b> ยกกำลังสมาชิกทีละตัวจะได้ $A$ เดิม (ตัวเลือก 2)

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"สมการเมทริกซ์",
        q=r"""ถ้า $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}X = \begin{bmatrix} 3 \\ 2 \end{bmatrix}$ แล้ว $X$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 2 \\ -1 \end{bmatrix}$", r"$\begin{bmatrix} 1 \\ 2 \end{bmatrix}$", r"$\begin{bmatrix} 1 \\ 1 \end{bmatrix}$", r"$\begin{bmatrix} 3 \\ 2 \end{bmatrix}$", r"$\begin{bmatrix} 0 \\ 3 \end{bmatrix}$"],
        answer=3,
        sol=r"""ให้ $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ มี $\det A = 2 - 1 = 1$ และ $A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$
คูณ $A^{-1}$ ทางซ้ายทั้งสองข้าง: $X = A^{-1}\begin{bmatrix} 3 \\ 2 \end{bmatrix}$
$$X = \begin{bmatrix} 1(3) - 1(2) \\ -1(3) + 2(2) \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$
ตรวจ: $2(1) + 1(1) = 3$ ✓, $1 + 1 = 2$ ✓

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์หลังการดำเนินการตามแถว",
        q=r"""ให้ $A$ เป็นเมทริกซ์ขนาด $3\times 3$ ที่ $\det A = 5$ ถ้า $B$ ได้จาก $A$ โดยสลับแถวที่ 1 กับแถวที่ 2 แล้วคูณแถวที่ 3 ด้วย $3$ แล้ว $\det B$ เท่ากับข้อใด""",
        choices=[r"$15$", r"$5$", r"$-5$", r"$-15$", r"$45$"],
        answer=4,
        sol=r"""ผลของการดำเนินการตามแถวต่อดีเทอร์มิแนนต์
• สลับสองแถว → เครื่องหมายเปลี่ยน: $5 \to -5$
• คูณแถวหนึ่งด้วย $3$ → ดีเทอร์มิแนนต์คูณ $3$: $-5 \to -15$
(ส่วนการบวกพหุคูณของแถวหนึ่งเข้ากับอีกแถว ไม่เปลี่ยนค่า)
$$\det B = -15$$
<b>กับดัก:</b> คูณ $3^{3} = 27$ ทั้งที่คูณแค่แถวเดียว

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์แต่งเติม",
        q=r"""ระบบสมการเชิงเส้นมีเมทริกซ์แต่งเติมเป็น $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & 1 & 5 \\ 0 & 0 & 1 & 3 \end{array}\right]$ ถ้า $(x, y, z)$ เป็นคำตอบ แล้ว $xyz$ เท่ากับข้อใด""",
        choices=[r"$3$", r"$14$", r"$5$", r"$1$", r"$6$"],
        answer=5,
        sol=r"""เมทริกซ์อยู่ในรูปขั้นบันได แปลงกลับเป็นสมการแล้วแทนค่าย้อนกลับ (back substitution)
$$\begin{cases} x + y + z = 6 \\ y + z = 5 \\ z = 3 \end{cases}$$
• $z = 3$
• $y = 5 - 3 = 2$
• $x = 6 - 2 - 3 = 1$
$$xyz = 1\cdot 2\cdot 3 = 6$$

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"สมบัติการดำเนินการเมทริกซ์ (ข้อความ)",
        q=r"""ให้ $A, B$ เป็นเมทริกซ์จัตุรัสขนาดเดียวกัน พิจารณาข้อความต่อไปนี้
ก. $AB = BA$ เสมอ
ข. $(AB)^{t} = B^{t}A^{t}$
ค. $\det(A + B) = \det A + \det B$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ไม่มีข้อใดถูก"],
        answer=2,
        sol=r"""<b>ข้อ ก.</b> การคูณเมทริกซ์ไม่มีสมบัติการสลับที่ เช่น ข้อ 3 ของชุดนี้ $AB \ne BA$ → ผิด
<b>ข้อ ข.</b> เป็นสมบัติของทรานสโพส (กลับลำดับ) → ถูก
<b>ข้อ ค.</b> ตัวอย่างค้าน $A = B = I_2$: $\det(2I) = 4$ แต่ $\det I + \det I = 2$ → ผิด
(ดีเทอร์มิแนนต์แยกได้กับการคูณ $\det(AB) = \det A\det B$ แต่ไม่แยกกับการบวก)
ถูกเฉพาะ ข.

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์ผกผัน 3×3 (adj)",
        q=r"""กำหนดให้ $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 0 \\ 1 & 0 & 3 \end{bmatrix}$ สมาชิกแถวที่ 1 หลักที่ 3 ของ $A^{-1}$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$1$", r"$0$", r"$3$", r"$-2$"],
        answer=5,
        sol=r"""<b>หา $\det A$:</b> กระจายตามหลักที่ 2 (มีศูนย์มาก): $\det A = 1\cdot\begin{vmatrix} 1 & 2 \\ 1 & 3 \end{vmatrix} = 3 - 2 = 1$
<b>สูตร:</b> $A^{-1} = \dfrac{1}{\det A}\,\text{adj}\,A$ และ $\text{adj}\,A = [C_{ij}]^{t}$ จึงได้สมาชิก $(1,3)$ ของ $A^{-1}$ คือ $\dfrac{C_{31}}{\det A}$ (สลับดัชนี!)
$$C_{31} = (-1)^{3+1}\begin{vmatrix} 0 & 2 \\ 1 & 0 \end{vmatrix} = 0 - 2 = -2$$
ดังนั้นสมาชิกที่ต้องการ $= \dfrac{-2}{1} = -2$
<b>กับดัก:</b> ใช้ $C_{13} = \begin{vmatrix} 0 & 1 \\ 1 & 0 \end{vmatrix} = -1$ (ลืมทรานสโพส) หรือตอบ $2$ เพราะลืมเครื่องหมาย

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"จำนวนคำตอบของระบบสมการ",
        q=r"""ระบบสมการ $\begin{cases} x + 2y = 3 \\ 2x + 4y = 6 \end{cases}$ มีคำตอบตามข้อใด""",
        choices=[r"ไม่มีคำตอบ", r"มีคำตอบมากมายไม่จำกัด", r"มีคำตอบเดียวคือ $(1, 1)$", r"มีคำตอบเดียวคือ $(3, 0)$", r"มีคำตอบสองคำตอบ"],
        answer=2,
        sol=r"""ดีเทอร์มิแนนต์สัมประสิทธิ์ $\begin{vmatrix} 1 & 2 \\ 2 & 4 \end{vmatrix} = 4 - 4 = 0$ จึงไม่มีคำตอบเดียว
สังเกตว่าสมการที่สองคือ $2$ เท่าของสมการแรกทั้งข้างซ้ายและขวา จึงเป็นเส้นตรงเดียวกัน
ทุกจุดบนเส้น $x + 2y = 3$ เป็นคำตอบ เช่น $(1,1), (3,0), (-1, 2), \ldots$ → มีคำตอบมากมายไม่จำกัด
<b>กับดัก:</b> $(1,1)$ และ $(3,0)$ เป็นคำตอบจริง แต่ไม่ใช่คำตอบเดียว

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"ระบบสมการที่ไม่มีคำตอบ",
        q=r"""ค่า $k$ ที่ทำให้ระบบสมการ $\begin{cases} x + ky = 1 \\ 2x + 6y = 5 \end{cases}$ ไม่มีคำตอบคือข้อใด""",
        choices=[r"$3$", r"$-3$", r"$6$", r"$\frac13$", r"$2$"],
        answer=1,
        sol=r"""ระบบ $2\times 2$ จะไม่มีคำตอบได้ ต้องมี $D = 0$ ก่อน
$$D = \begin{vmatrix} 1 & k \\ 2 & 6 \end{vmatrix} = 6 - 2k = 0 \Rightarrow k = 3$$
ตรวจ: $k = 3$ ได้ $x + 3y = 1$ และ $2x + 6y = 5$ คือ $x + 3y = 2.5$ เส้นขนานไม่ทับกัน ($1 \ne 2.5$) → ไม่มีคำตอบ ✓
(ถ้า $k \ne 3$ จะมีคำตอบเดียว)

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์ของเมทริกซ์สามเหลี่ยม",
        q=r"""ค่าของ $\begin{vmatrix} 2 & 5 & 7 \\ 0 & -1 & 4 \\ 0 & 0 & 3 \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$4$", r"$-6$", r"$12$", r"$-12$"],
        answer=3,
        sol=r"""เมทริกซ์สามเหลี่ยมบน (สมาชิกใต้เส้นทแยงหลักเป็นศูนย์ทั้งหมด) มีดีเทอร์มิแนนต์เท่ากับผลคูณสมาชิกบนเส้นทแยงหลัก
$$2\cdot(-1)\cdot 3 = -6$$
(ตรวจโดยกระจายหลักที่ 1: $2\begin{vmatrix} -1 & 4 \\ 0 & 3 \end{vmatrix} = 2(-3) = -6$ ✓ สมาชิก $5, 7$ ไม่มีผล)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"พหุนามของเมทริกซ์",
        q=r"""ถ้า $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ แล้ว $A^{2} - 4A$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$", r"$\begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 4 \\ 4 & 1 \end{bmatrix}$", r"$\begin{bmatrix} -3 & 0 \\ 0 & -3 \end{bmatrix}$", r"$\begin{bmatrix} -3 & -4 \\ -4 & -3 \end{bmatrix}$"],
        answer=4,
        sol=r"""$$A^{2} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix},\qquad 4A = \begin{bmatrix} 8 & 4 \\ 4 & 8 \end{bmatrix}$$
$$A^{2} - 4A = \begin{bmatrix} -3 & 0 \\ 0 & -3 \end{bmatrix} = -3I$$
<b>นำไปใช้:</b> จาก $A^{2} - 4A + 3I = 0$ ได้ $A(4I - A) = 3I$ จึง $A^{-1} = \frac13(4I - A)$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"ดีเทอร์มิแนนต์ 2×2",
        q=r"""จงหาค่าของ $\begin{vmatrix} 4 & -2 \\ 3 & 5 \end{vmatrix}$""",
        answer=26,
        sol=r"""ใช้สูตร $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$
$$4(5) - (-2)(3) = 20 - (-6) = 20 + 6 = 26$$
<b>กับดัก:</b> ระวังเครื่องหมายลบซ้อน $-(-6) = +6$ ถ้าพลาดจะได้ $14$

ตอบ 26""",
    ),
    dict(
        level=1,
        topic=r"การคูณเมทริกซ์",
        q=r"""กำหนดให้ $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ และ $B = \begin{bmatrix} 2 & 0 \\ 1 & 1 \end{bmatrix}$ จงหาผลบวกของสมาชิกทุกตัวของ $AB$""",
        answer=20,
        sol=r"""คูณแถวของ $A$ กับหลักของ $B$
• $(1,1)$: $1(2) + 2(1) = 4$, $(1,2)$: $1(0) + 2(1) = 2$
• $(2,1)$: $3(2) + 4(1) = 10$, $(2,2)$: $3(0) + 4(1) = 4$
$$AB = \begin{bmatrix} 4 & 2 \\ 10 & 4 \end{bmatrix}$$
ผลบวกสมาชิก $= 4 + 2 + 10 + 4 = 20$

ตอบ 20""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์ 3×3",
        q=r"""จงหาค่าของ $\begin{vmatrix} 2 & 1 & 3 \\ 1 & 0 & 2 \\ 4 & 1 & -5 \end{vmatrix}$""",
        answer=12,
        sol=r"""กระจายโคแฟกเตอร์ตามแถวที่ 2 (มีศูนย์หนึ่งตัว) หรือแถวที่ 1 ก็ได้ ใช้แถวที่ 1:
$$2\begin{vmatrix} 0 & 2 \\ 1 & -5 \end{vmatrix} - 1\begin{vmatrix} 1 & 2 \\ 4 & -5 \end{vmatrix} + 3\begin{vmatrix} 1 & 0 \\ 4 & 1 \end{vmatrix}$$
$$= 2(0 - 2) - 1(-5 - 8) + 3(1 - 0) = -4 + 13 + 3 = 12$$

ตอบ 12""",
    ),
    dict(
        level=2,
        topic=r"กฎของคราเมอร์ (3 ตัวแปร)",
        q=r"""จงหาค่า $z$ ที่สอดคล้องกับระบบสมการ $\begin{cases} x + y + z = 6 \\ x - y + z = 2 \\ 2x + y - z = 1 \end{cases}$""",
        answer=3,
        sol=r"""<b>วิธีกำจัดตัวแปร:</b> สมการ (1) ลบ (2): $2y = 4 \Rightarrow y = 2$
แทนใน (1): $x + z = 4$ และใน (3): $2x - z = 1 - 2 = -1$
บวกกัน: $3x = 3 \Rightarrow x = 1$ จึงได้ $z = 3$
<b>ตรวจด้วยคราเมอร์:</b> $D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & -1 & 1 \\ 2 & 1 & -1 \end{vmatrix} = 6$ และ $D_z = \begin{vmatrix} 1 & 1 & 6 \\ 1 & -1 & 2 \\ 2 & 1 & 1 \end{vmatrix} = 18$ จึงได้ $z = \frac{18}{6} = 3$ ✓

ตอบ 3""",
    ),
    dict(
        level=2,
        topic=r"สมบัติดีเทอร์มิแนนต์",
        q=r"""ให้ $A$ เป็นเมทริกซ์ขนาด $3\times 3$ ที่ $\det A = 3$ จงหาค่าของ $\det\left(2AA^{t}\right)$""",
        answer=72,
        sol=r"""ใช้สมบัติ
• $\det(A^{t}) = \det A = 3$
• $\det(AA^{t}) = \det A\cdot\det A^{t} = 9$
• $\det(kM) = k^{3}\det M$ สำหรับเมทริกซ์ $3\times 3$
$$\det(2AA^{t}) = 2^{3}\cdot 9 = 72$$

ตอบ 72""",
    ),
]
