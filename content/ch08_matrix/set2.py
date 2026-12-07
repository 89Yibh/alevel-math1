# -*- coding: utf-8 -*-
SET = 2
QUESTIONS = [
    dict(
        level=2,
        topic=r"สมการเมทริกซ์ (การเท่ากัน)",
        q=r"""ถ้า $2\begin{bmatrix} x & 1 \\ 0 & y \end{bmatrix} + \begin{bmatrix} 1 & y \\ 3 & 2 \end{bmatrix} = \begin{bmatrix} 7 & 5 \\ 3 & 8 \end{bmatrix}$ แล้ว $x + y$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$4$", r"$7$", r"$6$", r"$9$"],
        answer=4,
        sol=r"""คำนวณข้างซ้าย: $\begin{bmatrix} 2x + 1 & 2 + y \\ 3 & 2y + 2 \end{bmatrix}$ แล้วเทียบสมาชิกทีละตำแหน่ง
• $(1,1)$: $2x + 1 = 7 \Rightarrow x = 3$
• $(1,2)$: $2 + y = 5 \Rightarrow y = 3$
• $(2,2)$: $2y + 2 = 8 \Rightarrow y = 3$ (สอดคล้อง)
$$x + y = 6$$

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"การคูณเมทริกซ์ไม่สลับที่",
        q=r"""ถ้า $A = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ และ $B = \begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix}$ แล้ว $AB - BA$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$", r"$\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$", r"$\begin{bmatrix} -1 & -1 \\ 1 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$"],
        answer=1,
        sol=r"""$$AB = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$$
$$BA = \begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix}$$
$$AB - BA = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$$
แสดงว่าโดยทั่วไป $AB \ne BA$
<b>กับดัก:</b> คิดว่า $AB = BA$ แล้วตอบเมทริกซ์ศูนย์

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์หลังการดำเนินการตามแถว",
        q=r"""ถ้า $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = 5$ แล้ว $\begin{vmatrix} 3a & 3b \\ c - 2a & d - 2b \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$45$", r"$-15$", r"$30$", r"$15$"],
        answer=5,
        sol=r"""มองเป็นการดำเนินการตามแถว
• แถวที่ 1 คูณ $3$ → ดีเทอร์มิแนนต์คูณ $3$
• แถวที่ 2 คือ แถวที่ 2 เดิม ลบ $2$ เท่าของแถวที่ 1 เดิม → ไม่เปลี่ยนค่า
$$3\cdot 5 = 15$$
<b>ตรวจโดยกระจาย:</b> $3a(d - 2b) - 3b(c - 2a) = 3ad - 6ab - 3bc + 6ab = 3(ad - bc) = 15$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์ผกผัน 2×2",
        q=r"""ถ้า $A = \begin{bmatrix} 4 & 3 \\ 2 & 2 \end{bmatrix}$ แล้ว $A^{-1}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 2 & -3 \\ -2 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 1 & -\frac32 \\ -1 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 1 & \frac32 \\ 1 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 2 & -1 \\ -\frac32 & 1 \end{bmatrix}$", r"$\begin{bmatrix} -1 & \frac32 \\ 1 & -2 \end{bmatrix}$"],
        answer=2,
        sol=r"""$\det A = 4(2) - 3(2) = 2$
$$A^{-1} = \frac12\begin{bmatrix} 2 & -3 \\ -2 & 4 \end{bmatrix} = \begin{bmatrix} 1 & -\frac32 \\ -1 & 2 \end{bmatrix}$$
<b>ตรวจ:</b> $\begin{bmatrix} 4 & 3 \\ 2 & 2 \end{bmatrix}\begin{bmatrix} 1 & -\frac32 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 4 - 3 & -6 + 6 \\ 2 - 2 & -3 + 4 \end{bmatrix} = I$ ✓
<b>กับดัก:</b> ตัวเลือก 1 ลืมหารด้วย $\det A$ (นั่นคือ $\text{adj}\,A$); ตัวเลือก 4 คือทรานสโพสของคำตอบ

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"ตัวผกผันของผลคูณ",
        q=r"""ถ้า $A^{-1} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ และ $B^{-1} = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$ แล้ว $(AB)^{-1}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 7 & 2 \\ 3 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 2 \\ 3 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 2 \\ 3 & 7 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & -2 \\ -3 & 7 \end{bmatrix}$"],
        answer=3,
        sol=r"""สมบัติ: $(AB)^{-1} = B^{-1}A^{-1}$ (กลับลำดับ เหมือนถอดถุงเท้าก่อนรองเท้าไม่ได้)
$$B^{-1}A^{-1} = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 3 & 7 \end{bmatrix}$$
<b>กับดัก:</b> คูณ $A^{-1}B^{-1}$ ได้ $\begin{bmatrix} 7 & 2 \\ 3 & 1 \end{bmatrix}$ ซึ่งผิดลำดับ

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์ (แถวเป็นสัดส่วนกัน)",
        q=r"""ค่าของ $\begin{vmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 5 \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$0$", r"$10$", r"$-10$", r"$20$", r"$5$"],
        answer=1,
        sol=r"""สังเกตว่าแถวที่ 2 เท่ากับ $2$ เท่าของแถวที่ 1
นำ $-2\times$ แถวที่ 1 บวกเข้าแถวที่ 2 (ค่าดีเทอร์มิแนนต์ไม่เปลี่ยน) ได้แถวที่ 2 เป็นศูนย์ทั้งแถว
เมทริกซ์ที่มีแถวศูนย์มีดีเทอร์มิแนนต์เป็น $0$
<b>สมบัติจำ:</b> ถ้ามีสองแถว (หรือสองหลัก) เป็นสัดส่วนกัน ดีเทอร์มิแนนต์เป็น $0$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์เอกฐาน",
        q=r"""เซตของจำนวนจริง $k$ ทั้งหมดที่ทำให้ $\begin{bmatrix} k & 2 \\ 8 & k \end{bmatrix}$ ไม่มีตัวผกผันการคูณคือข้อใด""",
        choices=[r"$\{4\}$", r"$\{-4\}$", r"$\{-4, 4\}$", r"$\{16\}$", r"$\{-2, 2\}$"],
        answer=3,
        sol=r"""ไม่มีตัวผกผันเมื่อดีเทอร์มิแนนต์เป็นศูนย์
$$k\cdot k - 2\cdot 8 = 0 \Rightarrow k^{2} = 16 \Rightarrow k = \pm 4$$
เซตคือ $\{-4, 4\}$
<b>กับดัก:</b> ลืมรากลบ หรือตอบ $\{16\}$ ซึ่งเป็นค่า $k^{2}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์ที่มีตัวแปร",
        q=r"""จำนวนจริง $x$ ที่ทำให้ $\begin{vmatrix} x & 1 & 0 \\ 1 & x & 1 \\ 0 & 1 & x \end{vmatrix} = 0$ มีทั้งหมดกี่จำนวน""",
        choices=[r"$1$", r"$2$", r"$0$", r"$3$", r"$4$"],
        answer=4,
        sol=r"""กระจายตามแถวที่ 1
$$x\begin{vmatrix} x & 1 \\ 1 & x \end{vmatrix} - 1\begin{vmatrix} 1 & 1 \\ 0 & x \end{vmatrix} + 0 = x(x^{2} - 1) - x = x^{3} - 2x$$
$$x(x^{2} - 2) = 0 \Rightarrow x = 0,\ \sqrt2,\ -\sqrt2$$
มีทั้งหมด $3$ จำนวน
<b>กับดัก:</b> หารด้วย $x$ ทำให้ $x = 0$ หาย

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"กฎของคราเมอร์",
        q=r"""ใช้กฎของคราเมอร์แก้ระบบสมการ $\begin{cases} 3x - 2y = 4 \\ 5x + y = 11 \end{cases}$ ค่าของ $y$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$-1$", r"$13$", r"$3$", r"$1$"],
        answer=5,
        sol=r"""$$D = \begin{vmatrix} 3 & -2 \\ 5 & 1 \end{vmatrix} = 3 + 10 = 13$$
แทนหลักของ $y$ ด้วยค่าคงตัว:
$$D_y = \begin{vmatrix} 3 & 4 \\ 5 & 11 \end{vmatrix} = 33 - 20 = 13$$
$$y = \frac{D_y}{D} = \frac{13}{13} = 1$$
(และ $x = \frac{D_x}{D} = \frac{4 + 22}{13} = 2$) ตรวจ: $6 - 2 = 4$ ✓, $10 + 1 = 11$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"ทรานสโพสและการคูณ",
        q=r"""ถ้า $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ แล้ว $A^{t}A$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$", r"$\begin{bmatrix} 5 & 2 \\ 2 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 4 \\ 0 & 1 \end{bmatrix}$"],
        answer=2,
        sol=r"""$A^{t} = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$
$$A^{t}A = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 2 & 4 + 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$$
<b>กับดัก:</b> ตัวเลือก 3 คือ $AA^{t}$ (ลำดับต่างกัน ผลต่างกัน) ส่วนตัวเลือก 5 คือ $A^{2}$
(สังเกต: $A^{t}A$ เป็นเมทริกซ์สมมาตรเสมอ)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ดีเทอร์มิแนนต์ของ adj A",
        q=r"""ถ้า $A$ เป็นเมทริกซ์ขนาด $3\times 3$ ที่ $\det A = 4$ แล้ว $\det(\text{adj}\,A)$ เท่ากับข้อใด""",
        choices=[r"$4$", r"$64$", r"$12$", r"$8$", r"$16$"],
        answer=5,
        sol=r"""จาก $A\,(\text{adj}\,A) = (\det A)\,I_3$ ใส่ดีเทอร์มิแนนต์ทั้งสองข้าง
$$\det A\cdot\det(\text{adj}\,A) = (\det A)^{3}\det I_3 \Rightarrow \det(\text{adj}\,A) = (\det A)^{2}$$
(ทั่วไป $\det(\text{adj}\,A) = (\det A)^{n-1}$ สำหรับ $n\times n$)
$$\det(\text{adj}\,A) = 4^{2} = 16$$
<b>กับดัก:</b> ตอบ $4^{3} = 64$ ซึ่งคือ $\det(\det A\cdot I)$

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"สมบัติดีเทอร์มิแนนต์รวม",
        q=r"""ถ้า $A$ เป็นเมทริกซ์ขนาด $3\times 3$ ที่ $\det A = -2$ แล้ว $\det\left(-2A^{-1}A^{t}\right)$ เท่ากับข้อใด""",
        choices=[r"$8$", r"$-8$", r"$2$", r"$-2$", r"$16$"],
        answer=2,
        sol=r"""แยกทีละส่วน
• $\det(A^{-1}) = \dfrac{1}{-2}$
• $\det(A^{t}) = -2$
• $\det(A^{-1}A^{t}) = \dfrac{1}{-2}\cdot(-2) = 1$
• ตัวคูณสเกลาร์ $-2$ กับเมทริกซ์ $3\times 3$ ให้ตัวคูณ $(-2)^{3} = -8$
$$\det\left(-2A^{-1}A^{t}\right) = -8\cdot 1 = -8$$
<b>กับดัก:</b> ใช้ $(-2)^{2}$ หรือ $-2$ แทน $(-2)^{3}$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ดีเทอร์มิแนนต์หลังการดำเนินการตามแถว",
        q=r"""ถ้า $\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = 3$ แล้ว $\begin{vmatrix} a + 2g & b + 2h & c + 2i \\ d & e & f \\ 2g & 2h & 2i \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$3$", r"$12$", r"$-6$", r"$18$"],
        answer=1,
        sol=r"""ทำการดำเนินการตามแถวที่ไม่เปลี่ยนค่า: แถวที่ 1 ลบด้วยแถวที่ 3
$$R_1 - R_3 = (a + 2g - 2g,\ b + 2h - 2h,\ c + 2i - 2i) = (a, b, c)$$
ได้ $\begin{vmatrix} a & b & c \\ d & e & f \\ 2g & 2h & 2i \end{vmatrix}$ ดึงตัวประกอบ $2$ ออกจากแถวที่ 3:
$$2\cdot 3 = 6$$
<b>กับดัก:</b> คิดว่าแถวที่ 1 คูณ $2$ ด้วย จะได้ $12$

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"เมทริกซ์ผกผัน 3×3",
        q=r"""กำหนดให้ $A = \begin{bmatrix} 2 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$ สมาชิกแถวที่ 2 หลักที่ 1 ของ $A^{-1}$ เท่ากับข้อใด""",
        choices=[r"$\frac13$", r"$-1$", r"$-\frac13$", r"$1$", r"$\frac23$"],
        answer=3,
        sol=r"""<b>หา $\det A$</b> (กระจายแถวที่ 1): $2(1 - 0) - 0 + 1(1 - 0) = 3$
สมาชิก $(2,1)$ ของ $A^{-1} = \dfrac{1}{\det A}(\text{adj}\,A)_{21} = \dfrac{C_{12}}{\det A}$ (adj คือทรานสโพสของเมทริกซ์โคแฟกเตอร์)
$$C_{12} = (-1)^{1+2}\begin{vmatrix} 1 & 0 \\ 0 & 1 \end{vmatrix} = -1$$
ดังนั้นสมาชิกที่ต้องการ $= -\dfrac13$
<b>กับดัก:</b> ใช้ $C_{21} = -\begin{vmatrix} 0 & 1 \\ 1 & 1 \end{vmatrix} = 1$ จะได้ $\frac13$ (ลืมทรานสโพส)

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"การดำเนินการตามแถวแก้ระบบสมการ",
        q=r"""ระบบสมการที่มีเมทริกซ์แต่งเติม $\left[\begin{array}{ccc|c} 1 & 2 & 1 & 3 \\ 2 & 5 & 3 & 7 \\ 1 & 3 & 3 & 5 \end{array}\right]$ มีคำตอบ $(x, y, z)$ ค่าของ $x + y + z$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$4$", r"$1$", r"$3$", r"$5$"],
        answer=4,
        sol=r"""ดำเนินการตามแถวให้เป็นขั้นบันได
$R_2 - 2R_1$ และ $R_3 - R_1$:
$$\left[\begin{array}{ccc|c} 1 & 2 & 1 & 3 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & 2 & 2 \end{array}\right]$$
$R_3 - R_2$: $\left[\begin{array}{ccc|c} 1 & 2 & 1 & 3 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 \end{array}\right]$
แทนย้อนกลับ: $z = 1$, $y = 1 - 1 = 0$, $x = 3 - 0 - 1 = 2$
$$x + y + z = 2 + 0 + 1 = 3$$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"ระบบสมการที่มีคำตอบมากมาย",
        q=r"""ระบบสมการ $\begin{cases} x + y + z = 1 \\ x + 2y + 3z = 2 \\ x + 3y + az = b \end{cases}$ มีคำตอบมากมายไม่จำกัด ค่าของ $a + b$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$8$", r"$7$", r"$3$", r"$2$"],
        answer=2,
        sol=r"""ดำเนินการตามแถว: $R_2 - R_1$ และ $R_3 - R_1$
$$\begin{cases} x + y + z = 1 \\ y + 2z = 1 \\ 2y + (a - 1)z = b - 1 \end{cases}$$
$R_3 - 2R_2$: $(a - 5)z = b - 3$
• ถ้า $a \ne 5$ ได้คำตอบเดียว
• ถ้า $a = 5$ และ $b \ne 3$ ได้ $0 = b - 3 \ne 0$ ไม่มีคำตอบ
• ถ้า $a = 5$ และ $b = 3$ ได้ $0 = 0$ เหลือ $2$ สมการ $3$ ตัวแปร → มากมายไม่จำกัด
ดังนั้น $a + b = 8$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"สมการเมทริกซ์และดีเทอร์มิแนนต์",
        q=r"""ให้ $A$ เป็นเมทริกซ์ขนาด $2\times 2$ ที่หาตัวผกผันได้ และ $A^{2} = 2A$ ค่าของ $\det A$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$0$", r"$1$", r"$4$", r"$8$"],
        answer=4,
        sol=r"""คูณ $A^{-1}$ ทางซ้ายทั้งสองข้างของ $A^{2} = 2A$:
$$A^{-1}A^{2} = 2A^{-1}A \Rightarrow A = 2I$$
$$\det A = \det(2I_2) = 2^{2} = 4$$
<b>อีกวิธี:</b> ใส่ $\det$: $(\det A)^{2} = 2^{2}\det A$ และ $\det A \ne 0$ จึงได้ $\det A = 4$
<b>กับดัก:</b> ตอบ $2$ เพราะลืมว่า $\det(2A) = 4\det A$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"สมการเมทริกซ์ XA = B",
        q=r"""ถ้า $X\begin{bmatrix} 1 & 2 \\ 1 & 3 \end{bmatrix} = \begin{bmatrix} 3 & 8 \end{bmatrix}$ แล้ว $X$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 2 & 1 \end{bmatrix}$", r"$\begin{bmatrix} -1 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 2 \end{bmatrix}$", r"$\begin{bmatrix} 3 & -2 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 1 \end{bmatrix}$"],
        answer=3,
        sol=r"""ให้ $A = \begin{bmatrix} 1 & 2 \\ 1 & 3 \end{bmatrix}$ มี $\det A = 1$ และ $A^{-1} = \begin{bmatrix} 3 & -2 \\ -1 & 1 \end{bmatrix}$
$X$ อยู่ทางซ้ายของ $A$ จึงต้องคูณ $A^{-1}$ <b>ทางขวา</b>: $X = BA^{-1}$
$$X = \begin{bmatrix} 3 & 8 \end{bmatrix}\begin{bmatrix} 3 & -2 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 9 - 8 & -6 + 8 \end{bmatrix} = \begin{bmatrix} 1 & 2 \end{bmatrix}$$
ตรวจ: $\begin{bmatrix} 1 & 2 \end{bmatrix}A = \begin{bmatrix} 1 + 2 & 2 + 6 \end{bmatrix} = \begin{bmatrix} 3 & 8 \end{bmatrix}$ ✓

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"ดีเทอร์มิแนนต์แวนเดอร์มอนด์",
        q=r"""ค่าของ $\begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 4 & 16 \end{vmatrix}$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$-6$", r"$12$", r"$8$", r"$2$"],
        answer=1,
        sol=r"""ลดรูปด้วยการดำเนินการตามแถว (ไม่เปลี่ยนค่า): $R_2 - R_1$ และ $R_3 - R_1$
$$\begin{vmatrix} 1 & 1 & 1 \\ 0 & 1 & 3 \\ 0 & 3 & 15 \end{vmatrix} = 1\cdot\begin{vmatrix} 1 & 3 \\ 3 & 15 \end{vmatrix} = 15 - 9 = 6$$
<b>สูตรแวนเดอร์มอนด์:</b> $\begin{vmatrix} 1 & 1 & 1 \\ a & b & c \\ a^{2} & b^{2} & c^{2} \end{vmatrix} = (b - a)(c - a)(c - b)$ ข้อนี้คือทรานสโพสกับ $a, b, c = 1, 2, 4$ ได้ $(1)(3)(2) = 6$ ✓

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"โจทย์ประยุกต์ระบบสมการ",
        q=r"""โรงภาพยนตร์ขายบัตรผู้ใหญ่ $2$ ใบกับบัตรเด็ก $3$ ใบ ได้เงิน $340$ บาท และขายบัตรผู้ใหญ่ $3$ ใบกับบัตรเด็ก $2$ ใบ ได้เงิน $360$ บาท บัตรผู้ใหญ่ราคาใบละกี่บาท""",
        choices=[r"$60$", r"$70$", r"$90$", r"$100$", r"$80$"],
        answer=5,
        sol=r"""ให้บัตรผู้ใหญ่ราคา $x$ บาท บัตรเด็ก $y$ บาท
$$\begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 340 \\ 360 \end{bmatrix}$$
คราเมอร์: $D = 4 - 9 = -5$, $D_x = 340(2) - 3(360) = 680 - 1080 = -400$
$$x = \frac{-400}{-5} = 80 \text{ บาท}$$
(และ $y = 60$) ตรวจ: $160 + 180 = 340$ ✓, $240 + 120 = 360$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"สมบัติเมทริกซ์ (ข้อความ)",
        q=r"""ให้ $A, B, C$ เป็นเมทริกซ์จัตุรัสขนาดเดียวกันที่มีสมาชิกเป็นจำนวนจริง พิจารณาข้อความต่อไปนี้
ก. ถ้า $A^{2} = 0$ แล้ว $A = 0$
ข. ถ้า $\det A \ne 0$ และ $AB = AC$ แล้ว $B = C$
ค. $\det(A^{t}A) \ge 0$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=3,
        sol=r"""<b>ข้อ ก.</b> ตัวอย่างค้าน $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: $A^{2} = 0$ แต่ $A \ne 0$ → ผิด
<b>ข้อ ข.</b> $A$ หาตัวผกผันได้ คูณ $A^{-1}$ ทางซ้าย: $B = C$ → ถูก
<b>ข้อ ค.</b> $\det(A^{t}A) = \det A^{t}\cdot\det A = (\det A)^{2} \ge 0$ → ถูก
ถูกเฉพาะ ข. และ ค.

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"กำลังของเมทริกซ์การหมุน",
        q=r"""ถ้า $A = \begin{bmatrix} \cos\frac{\pi}{6} & -\sin\frac{\pi}{6} \\ \sin\frac{\pi}{6} & \cos\frac{\pi}{6} \end{bmatrix}$ แล้ว $A^{6}$ คือข้อใด""",
        choices=[r"$I$", r"$A$", r"$\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$", r"$\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$", r"$-I$"],
        answer=5,
        sol=r"""ให้ $R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ คูณกันแล้วใช้สูตรผลบวกมุม
$$R(\alpha)R(\beta) = \begin{bmatrix} \cos\alpha\cos\beta - \sin\alpha\sin\beta & \cdots \\ \cdots & \cdots \end{bmatrix} = R(\alpha + \beta)$$
จึงได้ $A^{n} = R\left(\frac{n\pi}{6}\right)$ และ
$$A^{6} = R(\pi) = \begin{bmatrix} \cos\pi & -\sin\pi \\ \sin\pi & \cos\pi \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I$$
(ตัวเลือก 3 คือ $A^{3} = R\left(\frac{\pi}{2}\right)$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"สมการดีเทอร์มิแนนต์ det(A − xI) = 0",
        q=r"""ให้ $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ ผลบวกของจำนวนจริง $x$ ทั้งหมดที่ทำให้ $\det(A - xI) = 0$ เท่ากับข้อใด""",
        choices=[r"$10$", r"$7$", r"$5$", r"$2$", r"$12$"],
        answer=2,
        sol=r"""$$A - xI = \begin{bmatrix} 4 - x & 1 \\ 2 & 3 - x \end{bmatrix}$$
$$\det(A - xI) = (4 - x)(3 - x) - 2 = x^{2} - 7x + 10 = (x - 2)(x - 5)$$
ได้ $x = 2$ หรือ $5$ ผลบวก $= 7$
(สังเกตว่าเท่ากับผลบวกสมาชิกในแนวทแยงหลัก $4 + 3$ และผลคูณ $10 = \det A$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ตัวผกผันของ kA",
        q=r"""ถ้า $A^{-1} = \begin{bmatrix} 2 & -1 \\ -3 & 2 \end{bmatrix}$ แล้ว $(2A)^{-1}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix} 4 & -2 \\ -6 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 4 & 2 \\ 6 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 1 & \frac12 \\ \frac32 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 1 & -\frac12 \\ -\frac32 & 1 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 1 \\ 3 & 2 \end{bmatrix}$"],
        answer=4,
        sol=r"""สมบัติ $(kA)^{-1} = \dfrac1k A^{-1}$ เพราะ $(kA)\left(\dfrac1k A^{-1}\right) = AA^{-1} = I$
$$(2A)^{-1} = \frac12\begin{bmatrix} 2 & -1 \\ -3 & 2 \end{bmatrix} = \begin{bmatrix} 1 & -\frac12 \\ -\frac32 & 1 \end{bmatrix}$$
<b>กับดัก:</b> คูณ $2$ แทนหาร (ตัวเลือก 1) หรือตอบ $A$ เอง (ตัวเลือก 5)

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"ระบบสมการเกินกำหนด",
        q=r"""ระบบสมการ $\begin{cases} x + y = 2 \\ x - y = 0 \\ 2x + 3y = 5 \end{cases}$ มีคำตอบตามข้อใด""",
        choices=[r"มีคำตอบเดียว", r"ไม่มีคำตอบ", r"มีคำตอบมากมายไม่จำกัด", r"มีสองคำตอบ", r"มีสามคำตอบ"],
        answer=1,
        sol=r"""ระบบมี $3$ สมการ $2$ ตัวแปร แก้สองสมการแรกก่อน
$x + y = 2$ และ $x - y = 0$ ได้ $x = 1,\ y = 1$ (คำตอบเดียว)
ตรวจกับสมการที่สาม: $2(1) + 3(1) = 5$ ✓
ทั้งสามเส้นตรงผ่านจุด $(1, 1)$ ร่วมกัน ระบบจึงมีคำตอบเดียว
<b>กับดัก:</b> คิดว่าสมการมากกว่าตัวแปรต้องไม่มีคำตอบเสมอ (จริงเฉพาะเมื่อเส้นไม่ผ่านจุดร่วม)

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"ดีเทอร์มิแนนต์ 3×3",
        q=r"""จงหาค่าของ $\begin{vmatrix} 3 & 1 & 2 \\ 0 & 2 & 1 \\ 1 & 0 & 4 \end{vmatrix}$""",
        answer=21,
        sol=r"""กระจายโคแฟกเตอร์ตามหลักที่ 1 (มีศูนย์หนึ่งตัว)
$$3\begin{vmatrix} 2 & 1 \\ 0 & 4 \end{vmatrix} - 0 + 1\begin{vmatrix} 1 & 2 \\ 2 & 1 \end{vmatrix} = 3(8) + 1(1 - 4) = 24 - 3 = 21$$
<b>ตรวจด้วยซาร์รัส:</b> ทแยงลง $3\cdot2\cdot4 + 1\cdot1\cdot1 + 2\cdot0\cdot0 = 25$ ทแยงขึ้น $2\cdot2\cdot1 + 3\cdot1\cdot0 + 1\cdot0\cdot4 = 4$ ได้ $25 - 4 = 21$ ✓

ตอบ 21""",
    ),
    dict(
        level=2,
        topic=r"เมทริกซ์ผกผัน 2×2",
        q=r"""ให้ $A = \begin{bmatrix} 5 & 3 \\ 3 & 2 \end{bmatrix}$ จงหาผลบวกของสมาชิกในแนวทแยงหลักของ $A^{-1}$""",
        answer=7,
        sol=r"""$\det A = 5(2) - 3(3) = 1$
$$A^{-1} = \frac11\begin{bmatrix} 2 & -3 \\ -3 & 5 \end{bmatrix}$$
สมาชิกในแนวทแยงหลักคือ $2$ และ $5$ ผลบวก $= 7$
(ตรวจ: $AA^{-1} = \begin{bmatrix} 10 - 9 & -15 + 15 \\ 6 - 6 & -9 + 10 \end{bmatrix} = I$ ✓)

ตอบ 7""",
    ),
    dict(
        level=3,
        topic=r"ดีเทอร์มิแนนต์ของ adj",
        q=r"""ให้ $A$ เป็นเมทริกซ์ขนาด $3\times 3$ ที่ $\det A = 1$ จงหาค่าของ $\det\left(\text{adj}(2A)\right)$""",
        answer=64,
        sol=r"""ขั้นแรก $\det(2A) = 2^{3}\det A = 8$
ใช้สูตร $\det(\text{adj}\,M) = (\det M)^{n-1}$ เมื่อ $M$ มีขนาด $n\times n$ ($n = 3$)
$$\det\left(\text{adj}(2A)\right) = 8^{2} = 64$$
(สูตรมาจาก $M\,\text{adj}\,M = (\det M)I$ ใส่ดีเทอร์มิแนนต์ได้ $\det M\cdot\det(\text{adj}\,M) = (\det M)^{3}$)

ตอบ 64""",
    ),
    dict(
        level=3,
        topic=r"โจทย์ประยุกต์ระบบสมการสามตัวแปร",
        q=r"""ร้านค้าขายสินค้า A, B, C ลูกค้าคนแรกซื้อ A $2$ ชิ้น B $1$ ชิ้น C $1$ ชิ้น จ่าย $70$ บาท คนที่สองซื้อ A $1$ ชิ้น B $2$ ชิ้น C $1$ ชิ้น จ่าย $80$ บาท และคนที่สามซื้อ A $1$ ชิ้น B $1$ ชิ้น C $2$ ชิ้น จ่าย $90$ บาท สินค้า C ราคาชิ้นละกี่บาท""",
        answer=30,
        sol=r"""ให้ราคา A, B, C เป็น $a, b, c$
$$\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}\begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 70 \\ 80 \\ 90 \end{bmatrix}$$
<b>เคล็ดลับ:</b> บวกทั้งสามสมการ: $4(a + b + c) = 240 \Rightarrow a + b + c = 60$
สมการที่สามคือ $(a + b + c) + c = 90 \Rightarrow c = 30$
(ทำนองเดียวกัน $a = 10$, $b = 20$) ตรวจ: $20 + 20 + 30 = 70$ ✓

ตอบ 30""",
    ),
    dict(
        level=3,
        topic=r"พหุนามของเมทริกซ์",
        q=r"""ให้ $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ ถ้า $A^{2} = pA + qI$ เมื่อ $p, q$ เป็นจำนวนจริง จงหาค่าของ $pq$""",
        answer=10,
        sol=r"""คำนวณ $A^{2} = \begin{bmatrix} 1 + 6 & 2 + 8 \\ 3 + 12 & 6 + 16 \end{bmatrix} = \begin{bmatrix} 7 & 10 \\ 15 & 22 \end{bmatrix}$
เทียบกับ $pA + qI = \begin{bmatrix} p + q & 2p \\ 3p & 4p + q \end{bmatrix}$
• ตำแหน่ง $(1,2)$: $2p = 10 \Rightarrow p = 5$
• ตำแหน่ง $(1,1)$: $5 + q = 7 \Rightarrow q = 2$
• ตรวจ $(2,2)$: $20 + 2 = 22$ ✓
$$pq = 10$$
(ตรงกับ $p = $ ผลบวกแนวทแยง $= 5$ และ $q = -\det A = 2$)

ตอบ 10""",
    ),
]
