# -*- coding: utf-8 -*-
SET = 1
QUESTIONS = [
    dict(
        level=1,
        topic=r"ระยะทางในสามมิติ",
        q=r"""ระยะทางระหว่างจุด $P(1, 2, 3)$ และ $Q(3, -1, 9)$ เท่ากับข้อใด""",
        choices=[r"$\sqrt{13}$", r"$5$", r"$49$", r"$7$", r"$3\sqrt5$"],
        answer=4,
        sol=r"""ระยะทางระหว่างจุดในสามมิติ $PQ = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2}$
$$PQ = \sqrt{(3 - 1)^2 + (-1 - 2)^2 + (9 - 3)^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7$$
<b>กับดัก:</b> ลืมถอดรากได้ 49 หรือลืมพิกัด $z$ ได้ $\sqrt{13}$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"เวกเตอร์ระหว่างสองจุด",
        q=r"""กำหนดจุด $A(1, 0, 2)$ และ $B(4, -2, 5)$ เวกเตอร์ $\overrightarrow{AB}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}3\\-2\\3\end{bmatrix}$", r"$\begin{bmatrix}-3\\2\\-3\end{bmatrix}$", r"$\begin{bmatrix}5\\-2\\7\end{bmatrix}$", r"$\begin{bmatrix}3\\2\\3\end{bmatrix}$", r"$\begin{bmatrix}4\\-2\\10\end{bmatrix}$"],
        answer=1,
        sol=r"""$\overrightarrow{AB}$ = พิกัดจุดปลาย ลบ พิกัดจุดเริ่มต้น
$$\overrightarrow{AB} = \begin{bmatrix}4 - 1\\-2 - 0\\5 - 2\end{bmatrix} = \begin{bmatrix}3\\-2\\3\end{bmatrix}$$
<b>กับดัก:</b> ลบกลับด้าน ($A - B$) จะได้ $\overrightarrow{BA}$ ซึ่งมีทิศตรงข้าม และ $\begin{bmatrix}5\\-2\\7\end{bmatrix}$ เกิดจากการบวก

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"ขนาดของเวกเตอร์",
        q=r"""ขนาดของเวกเตอร์ $\vec{u} = 2\mathbf{i} - \mathbf{j} + 2\mathbf{k}$ เท่ากับข้อใด""",
        choices=[r"$9$", r"$\sqrt5$", r"$3$", r"$5$", r"$1$"],
        answer=3,
        sol=r"""ขนาดของเวกเตอร์ $a\mathbf{i} + b\mathbf{j} + c\mathbf{k}$ คือ $\sqrt{a^2 + b^2 + c^2}$
$$|\vec{u}| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{4 + 1 + 4} = \sqrt9 = 3$$
<b>กับดัก:</b> บวกส่วนประกอบตรง ๆ $2 - 1 + 2 = 3$ ได้ค่าเท่ากันโดยบังเอิญ แต่เป็นวิธีที่ผิด (ใช้กับเวกเตอร์อื่นจะผิด)

ตอบ ข้อ 3""",
    ),
    dict(
        level=1,
        topic=r"เวกเตอร์หนึ่งหน่วย",
        q=r"""เวกเตอร์หนึ่งหน่วยที่มีทิศทางเดียวกับ $\vec{v} = \begin{bmatrix}3\\0\\-4\end{bmatrix}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}3\\0\\-4\end{bmatrix}$", r"$\begin{bmatrix}3/7\\0\\-4/7\end{bmatrix}$", r"$\begin{bmatrix}-3/5\\0\\4/5\end{bmatrix}$", r"$\begin{bmatrix}3/5\\0\\4/5\end{bmatrix}$", r"$\begin{bmatrix}3/5\\0\\-4/5\end{bmatrix}$"],
        answer=5,
        sol=r"""เวกเตอร์หนึ่งหน่วยในทิศของ $\vec v$ คือ $\dfrac{\vec v}{|\vec v|}$
$$|\vec v| = \sqrt{9 + 0 + 16} = 5$$
$$\dfrac{\vec v}{|\vec v|} = \dfrac15\begin{bmatrix}3\\0\\-4\end{bmatrix} = \begin{bmatrix}3/5\\0\\-4/5\end{bmatrix}$$
ตรวจ: ขนาด $= \sqrt{\tfrac{9}{25} + \tfrac{16}{25}} = 1$ ✓ (ตัวเลือก 3 มีขนาด 1 แต่ทิศตรงข้าม)

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"การบวกเวกเตอร์และการคูณด้วยสเกลาร์",
        q=r"""กำหนด $\vec u = \begin{bmatrix}1\\2\\-1\end{bmatrix}$ และ $\vec v = \begin{bmatrix}0\\-1\\3\end{bmatrix}$ เวกเตอร์ $\vec u + 2\vec v$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}1\\1\\2\end{bmatrix}$", r"$\begin{bmatrix}1\\0\\5\end{bmatrix}$", r"$\begin{bmatrix}2\\3\\1\end{bmatrix}$", r"$\begin{bmatrix}1\\-1\\5\end{bmatrix}$", r"$\begin{bmatrix}2\\2\\4\end{bmatrix}$"],
        answer=2,
        sol=r"""คูณสเกลาร์ทีละส่วนประกอบก่อน: $2\vec v = \begin{bmatrix}0\\-2\\6\end{bmatrix}$
แล้วบวกทีละส่วนประกอบ:
$$\vec u + 2\vec v = \begin{bmatrix}1 + 0\\2 + (-2)\\-1 + 6\end{bmatrix} = \begin{bmatrix}1\\0\\5\end{bmatrix}$$
(ตัวเลือก 1 คือ $\vec u + \vec v$ และตัวเลือก 3 คือ $2\vec u + \vec v$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"ผลคูณเชิงสเกลาร์",
        q=r"""ถ้า $\vec u = 2\mathbf{i} - \mathbf{j} + 3\mathbf{k}$ และ $\vec v = \mathbf{i} + 4\mathbf{j} + 2\mathbf{k}$ แล้ว $\vec u \cdot \vec v$ เท่ากับข้อใด""",
        choices=[r"$0$", r"$4$", r"$12$", r"$-4$", r"$8$"],
        answer=2,
        sol=r"""ผลคูณเชิงสเกลาร์ คือผลบวกของผลคูณส่วนประกอบที่ตรงกัน
$$\vec u \cdot \vec v = (2)(1) + (-1)(4) + (3)(2) = 2 - 4 + 6 = 4$$
ผลลัพธ์เป็น<b>จำนวนจริง</b> (สเกลาร์) ไม่ใช่เวกเตอร์

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"เวกเตอร์ตั้งฉาก",
        q=r"""ถ้าเวกเตอร์ $\begin{bmatrix}k\\2\\-1\end{bmatrix}$ ตั้งฉากกับเวกเตอร์ $\begin{bmatrix}3\\-1\\4\end{bmatrix}$ แล้ว $k$ เท่ากับข้อใด""",
        choices=[r"$-2$", r"$6$", r"$0$", r"$3$", r"$2$"],
        answer=5,
        sol=r"""เวกเตอร์ที่ไม่เป็นเวกเตอร์ศูนย์สองเวกเตอร์ตั้งฉากกันก็ต่อเมื่อผลคูณเชิงสเกลาร์เป็นศูนย์
$$3k + (2)(-1) + (-1)(4) = 0 \Rightarrow 3k - 6 = 0 \Rightarrow k = 2$$
ตรวจ: $\begin{bmatrix}2\\2\\-1\end{bmatrix} \cdot \begin{bmatrix}3\\-1\\4\end{bmatrix} = 6 - 2 - 4 = 0$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"ผลคูณเชิงเวกเตอร์",
        q=r"""ถ้า $\vec u = \begin{bmatrix}1\\2\\0\end{bmatrix}$ และ $\vec v = \begin{bmatrix}0\\1\\3\end{bmatrix}$ แล้ว $\vec u \times \vec v$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}6\\-3\\1\end{bmatrix}$", r"$\begin{bmatrix}6\\3\\1\end{bmatrix}$", r"$\begin{bmatrix}-6\\3\\-1\end{bmatrix}$", r"$\begin{bmatrix}0\\2\\0\end{bmatrix}$", r"$\begin{bmatrix}6\\-3\\-1\end{bmatrix}$"],
        answer=1,
        sol=r"""ใช้ดีเทอร์มิแนนต์
$$\vec u \times \vec v = \begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ 1 & 2 & 0 \\ 0 & 1 & 3\end{vmatrix} = \mathbf{i}(2 \cdot 3 - 0 \cdot 1) - \mathbf{j}(1 \cdot 3 - 0 \cdot 0) + \mathbf{k}(1 \cdot 1 - 2 \cdot 0)$$
$$= 6\mathbf{i} - 3\mathbf{j} + \mathbf{k}$$
ตรวจ: ผลลัพธ์ต้องตั้งฉากกับทั้งสองเวกเตอร์ $(6)(1) + (-3)(2) + 0 = 0$ ✓ และ $0 - 3 + 3 = 0$ ✓
(ตัวเลือก 3 คือ $\vec v \times \vec u$ ซึ่งมีทิศตรงข้าม)

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"จุดกึ่งกลางในสามมิติ",
        q=r"""จุดกึ่งกลางของส่วนของเส้นตรงที่เชื่อมจุด $(2, -4, 6)$ และ $(0, 2, -2)$ คือข้อใด""",
        choices=[r"$(2, -2, 4)$", r"$(-1, 3, -4)$", r"$(1, 1, 2)$", r"$(1, -1, 2)$", r"$(2, -1, 4)$"],
        answer=4,
        sol=r"""จุดกึ่งกลางคือค่าเฉลี่ยของพิกัดแต่ละแกน
$$\left(\dfrac{2 + 0}{2}, \dfrac{-4 + 2}{2}, \dfrac{6 + (-2)}{2}\right) = (1, -1, 2)$$
(ตัวเลือก $(2, -2, 4)$ คือผลบวกไม่ได้หาร 2 และ $(-1, 3, -4)$ คือครึ่งหนึ่งของผลต่าง)

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"เวกเตอร์ขนาน",
        q=r"""ถ้าเวกเตอร์ $\begin{bmatrix}2\\a\\6\end{bmatrix}$ ขนานกับเวกเตอร์ $\begin{bmatrix}1\\-3\\b\end{bmatrix}$ แล้ว $a + b$ เท่ากับข้อใด""",
        choices=[r"$3$", r"$9$", r"$-3$", r"$-9$", r"$0$"],
        answer=3,
        sol=r"""เวกเตอร์สองเวกเตอร์ (ไม่เป็นศูนย์) ขนานกันก็ต่อเมื่อเวกเตอร์หนึ่งเป็นสเกลาร์คูณอีกเวกเตอร์
$$\begin{bmatrix}2\\a\\6\end{bmatrix} = t\begin{bmatrix}1\\-3\\b\end{bmatrix}$$
จากส่วนประกอบแรก $t = 2$ จึงได้ $a = 2(-3) = -6$ และ $6 = 2b \Rightarrow b = 3$
$$a + b = -6 + 3 = -3$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=1,
        topic=r"โคไซน์แสดงทิศทาง",
        q=r"""โคไซน์ของมุมที่เวกเตอร์ $\begin{bmatrix}2\\-2\\1\end{bmatrix}$ ทำกับแกน $Z$ ทางบวก เท่ากับข้อใด""",
        choices=[r"$\dfrac{2}{3}$", r"$-\dfrac{2}{3}$", r"$\dfrac{1}{3}$", r"$1$", r"$\dfrac{1}{9}$"],
        answer=3,
        sol=r"""โคไซน์แสดงทิศทางของ $\begin{bmatrix}a\\b\\c\end{bmatrix}$ คือ $\left(\dfrac{a}{|\vec v|}, \dfrac{b}{|\vec v|}, \dfrac{c}{|\vec v|}\right)$
$|\vec v| = \sqrt{4 + 4 + 1} = 3$
มุมกับแกน $Z$ ใช้ส่วนประกอบที่สาม: $\cos\gamma = \dfrac{1}{3}$
(โคไซน์กับแกน $X$ และ $Y$ คือ $\dfrac23$ และ $-\dfrac23$ และกำลังสองรวมกันได้ $\tfrac49 + \tfrac49 + \tfrac19 = 1$ ✓)

ตอบ ข้อ 3""",
    ),
    dict(
        level=1,
        topic=r"ขนาดของผลต่างเวกเตอร์",
        q=r"""กำหนด $\vec u = \begin{bmatrix}1\\1\\1\end{bmatrix}$ และ $\vec v = \begin{bmatrix}4\\-3\\1\end{bmatrix}$ ค่าของ $|\vec u - \vec v|$ เท่ากับข้อใด""",
        choices=[r"$\sqrt5$", r"$25$", r"$7$", r"$5$", r"$\sqrt{11}$"],
        answer=4,
        sol=r"""หาเวกเตอร์ผลต่างก่อน:
$$\vec u - \vec v = \begin{bmatrix}1 - 4\\1 - (-3)\\1 - 1\end{bmatrix} = \begin{bmatrix}-3\\4\\0\end{bmatrix}$$
$$|\vec u - \vec v| = \sqrt{9 + 16 + 0} = 5$$
<b>กับดัก:</b> $|\vec u - \vec v| \ne |\vec u| - |\vec v|$ (ซึ่งคือ $\sqrt3 - \sqrt{26}$ ติดลบด้วยซ้ำ)

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"มุมระหว่างเวกเตอร์",
        q=r"""มุมระหว่างเวกเตอร์ $\vec a = \mathbf{i} + \mathbf{j}$ และ $\vec b = \mathbf{i} + \mathbf{k}$ มีขนาดเท่าใด""",
        choices=[r"$30^\circ$", r"$60^\circ$", r"$45^\circ$", r"$90^\circ$", r"$120^\circ$"],
        answer=2,
        sol=r"""ใช้ $\cos\theta = \dfrac{\vec a \cdot \vec b}{|\vec a||\vec b|}$
$\vec a = \begin{bmatrix}1\\1\\0\end{bmatrix}$, $\vec b = \begin{bmatrix}1\\0\\1\end{bmatrix}$ ได้ $\vec a \cdot \vec b = 1 + 0 + 0 = 1$ และ $|\vec a| = |\vec b| = \sqrt2$
$$\cos\theta = \dfrac{1}{\sqrt2 \cdot \sqrt2} = \dfrac12 \Rightarrow \theta = 60^\circ$$

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่สี่เหลี่ยมด้านขนาน",
        q=r"""พื้นที่ของรูปสี่เหลี่ยมด้านขนานที่มีเวกเตอร์ $\begin{bmatrix}1\\2\\2\end{bmatrix}$ และ $\begin{bmatrix}2\\0\\-1\end{bmatrix}$ เป็นด้านประชิด เท่ากับข้อใด""",
        choices=[r"$\dfrac{3\sqrt5}{2}$", r"$9$", r"$3$", r"$5\sqrt3$", r"$3\sqrt5$"],
        answer=5,
        sol=r"""พื้นที่สี่เหลี่ยมด้านขนาน $= |\vec u \times \vec v|$
$$\vec u \times \vec v = \begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ 1 & 2 & 2 \\ 2 & 0 & -1\end{vmatrix} = \mathbf{i}(-2 - 0) - \mathbf{j}(-1 - 4) + \mathbf{k}(0 - 4) = \begin{bmatrix}-2\\5\\-4\end{bmatrix}$$
$$|\vec u \times \vec v| = \sqrt{4 + 25 + 16} = \sqrt{45} = 3\sqrt5$$
(ตัวเลือก $\dfrac{3\sqrt5}{2}$ คือพื้นที่สามเหลี่ยม ซึ่งเป็นครึ่งหนึ่ง)

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่สามเหลี่ยมในสามมิติ",
        q=r"""พื้นที่ของสามเหลี่ยมที่มีจุดยอด $A(1, 0, 0)$, $B(0, 2, 0)$ และ $C(0, 0, 3)$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{7}{2}$", r"$7$", r"$\sqrt{14}$", r"$6$", r"$\dfrac{11}{2}$"],
        answer=1,
        sol=r"""ใช้ด้านประชิด $\overrightarrow{AB} = \begin{bmatrix}-1\\2\\0\end{bmatrix}$ และ $\overrightarrow{AC} = \begin{bmatrix}-1\\0\\3\end{bmatrix}$
$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ -1 & 2 & 0 \\ -1 & 0 & 3\end{vmatrix} = \begin{bmatrix}6\\3\\2\end{bmatrix}$$
ขนาด $= \sqrt{36 + 9 + 4} = 7$
พื้นที่สามเหลี่ยม $= \dfrac12 \times 7 = \dfrac72$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"ภาพฉายเชิงสเกลาร์",
        q=r"""ความยาวของภาพฉาย (ขนาดของเวกเตอร์ภาพฉาย) ของ $\vec u = \begin{bmatrix}2\\1\\3\end{bmatrix}$ บน $\vec v = \begin{bmatrix}1\\2\\2\end{bmatrix}$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{10}{9}$", r"$10$", r"$3$", r"$\dfrac{10}{\sqrt{14}}$", r"$\dfrac{10}{3}$"],
        answer=5,
        sol=r"""เวกเตอร์ภาพฉายของ $\vec u$ บน $\vec v$ คือ $\dfrac{\vec u \cdot \vec v}{|\vec v|^2}\vec v$ มีขนาด $\dfrac{|\vec u \cdot \vec v|}{|\vec v|}$
$$\vec u \cdot \vec v = 2 + 2 + 6 = 10, \qquad |\vec v| = \sqrt{1 + 4 + 4} = 3$$
ความยาวภาพฉาย $= \dfrac{10}{3}$
<b>กับดัก:</b> $\dfrac{10}{9}$ คือสัมประสิทธิ์หน้า $\vec v$ ในเวกเตอร์ภาพฉาย ไม่ใช่ความยาว และ $\dfrac{10}{\sqrt{14}}$ หารด้วย $|\vec u|$ ผิดตัว

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"ขนาดของผลบวกเวกเตอร์",
        q=r"""ถ้า $|\vec u| = 3$, $|\vec v| = 4$ และ $\vec u \cdot \vec v = 2$ แล้ว $|\vec u + \vec v|$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$\sqrt{29}$", r"$\sqrt{27}$", r"$7$", r"$\sqrt{23}$"],
        answer=2,
        sol=r"""ใช้ $|\vec w|^2 = \vec w \cdot \vec w$
$$|\vec u + \vec v|^2 = (\vec u + \vec v) \cdot (\vec u + \vec v) = |\vec u|^2 + 2\vec u \cdot \vec v + |\vec v|^2$$
$$= 9 + 2(2) + 16 = 29 \Rightarrow |\vec u + \vec v| = \sqrt{29}$$
<b>กับดัก:</b> ลืมคูณ 2 หน้า $\vec u \cdot \vec v$ ได้ $\sqrt{27}$ หรือคิดว่าตั้งฉากได้ 5

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์ที่มีขนาดกำหนด",
        q=r"""เวกเตอร์ที่มีขนาด 6 หน่วยและมีทิศทางเดียวกับ $\begin{bmatrix}1\\-2\\2\end{bmatrix}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}6\\-12\\12\end{bmatrix}$", r"$\begin{bmatrix}1\\-2\\2\end{bmatrix}$", r"$\begin{bmatrix}2\\-4\\4\end{bmatrix}$", r"$\begin{bmatrix}-2\\4\\-4\end{bmatrix}$", r"$\begin{bmatrix}2\\4\\4\end{bmatrix}$"],
        answer=3,
        sol=r"""หาเวกเตอร์หนึ่งหน่วยก่อน: ขนาดของ $\begin{bmatrix}1\\-2\\2\end{bmatrix}$ คือ $\sqrt{1 + 4 + 4} = 3$
เวกเตอร์หนึ่งหน่วย $= \dfrac13\begin{bmatrix}1\\-2\\2\end{bmatrix}$
คูณด้วย 6: $\dfrac{6}{3}\begin{bmatrix}1\\-2\\2\end{bmatrix} = \begin{bmatrix}2\\-4\\4\end{bmatrix}$
ตรวจ: ขนาด $\sqrt{4 + 16 + 16} = 6$ ✓ (ตัวเลือก 4 มีขนาด 6 แต่ทิศตรงข้าม)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ปริมาตรทรงสี่เหลี่ยมด้านขนาน",
        q=r"""ปริมาตรของทรงสี่เหลี่ยมด้านขนานที่มีเวกเตอร์ $\vec u = \begin{bmatrix}1\\0\\0\end{bmatrix}$, $\vec v = \begin{bmatrix}1\\2\\0\end{bmatrix}$ และ $\vec w = \begin{bmatrix}1\\1\\3\end{bmatrix}$ เป็นสันประชิด เท่ากับข้อใด""",
        choices=[r"$6$", r"$3$", r"$1$", r"$12$", r"$0$"],
        answer=1,
        sol=r"""ปริมาตร $= |\vec u \cdot (\vec v \times \vec w)|$ ซึ่งเท่ากับค่าสัมบูรณ์ของดีเทอร์มิแนนต์
$$\begin{vmatrix}1 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 3\end{vmatrix} = 1 \cdot (2 \cdot 3 - 0 \cdot 1) - 0 + 0 = 6$$
(เป็นเมทริกซ์สามเหลี่ยมล่าง ดีเทอร์มิแนนต์คือผลคูณแนวทแยง $1 \cdot 2 \cdot 3 = 6$)
ปริมาตร $= 6$ ลูกบาศก์หน่วย

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"สมบัติผลคูณเชิงสเกลาร์และเชิงเวกเตอร์",
        q=r"""ให้ $\vec u$ และ $\vec v$ เป็นเวกเตอร์ใด ๆ ในสามมิติ พิจารณาข้อความต่อไปนี้
ก. $\vec u \cdot \vec v = \vec v \cdot \vec u$
ข. $\vec u \times \vec v = \vec v \times \vec u$
ค. $\vec u \times \vec u = \vec 0$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=4,
        sol=r"""<b>ก.</b> ผลคูณเชิงสเกลาร์มีสมบัติการสลับที่ ($u_1v_1 + u_2v_2 + u_3v_3$ สลับลำดับได้) <b>ถูก</b>
<b>ข.</b> ผลคูณเชิงเวกเตอร์<b>ไม่</b>สลับที่ แต่ $\vec u \times \vec v = -(\vec v \times \vec u)$ เช่น $\mathbf{i} \times \mathbf{j} = \mathbf{k}$ แต่ $\mathbf{j} \times \mathbf{i} = -\mathbf{k}$ <b>ผิด</b> (ยกเว้นกรณีผลเป็น $\vec 0$)
<b>ค.</b> $\vec u$ ขนานกับตัวเอง มุมเป็น $0$ จึง $|\vec u \times \vec u| = |\vec u|^2\sin 0 = 0$ (หรือดีเทอร์มิแนนต์มีสองแถวเหมือนกัน) <b>ถูก</b>

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์ในรูปเรขาคณิต (สี่เหลี่ยมด้านขนาน)",
        q=r"""ถ้า $ABCD$ เป็นรูปสี่เหลี่ยมด้านขนาน (เรียงจุดยอดตามลำดับ) โดย $A(1, 2, 3)$, $B(4, 0, 1)$ และ $C(5, 3, 2)$ แล้วพิกัดของ $D$ คือข้อใด""",
        choices=[r"$(2, 5, 4)$", r"$(8, 1, 0)$", r"$(0, -1, 2)$", r"$(3, 2, 1)$", r"$(5, 5, 5)$"],
        answer=1,
        sol=r"""ในสี่เหลี่ยมด้านขนาน $ABCD$ มี $\overrightarrow{AD} = \overrightarrow{BC}$
$$\overrightarrow{BC} = \begin{bmatrix}5 - 4\\3 - 0\\2 - 1\end{bmatrix} = \begin{bmatrix}1\\3\\1\end{bmatrix}$$
$$D = A + \overrightarrow{BC} = (1 + 1, 2 + 3, 3 + 1) = (2, 5, 4)$$
(สูตรลัด: $D = A + C - B$ เพราะเส้นทแยงมุมแบ่งครึ่งซึ่งกันและกัน)
<b>กับดัก:</b> $(8, 1, 0) = B + C - A$ และ $(0, -1, 2) = A + B - C$ เป็นจุดยอดของสี่เหลี่ยมด้านขนานที่เรียงลำดับต่างออกไป

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์ที่ตั้งฉากกับสองเวกเตอร์",
        q=r"""เวกเตอร์ในข้อใดตั้งฉากกับทั้ง $\begin{bmatrix}1\\1\\0\end{bmatrix}$ และ $\begin{bmatrix}0\\1\\1\end{bmatrix}$""",
        choices=[r"$\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\begin{bmatrix}1\\-1\\-1\end{bmatrix}$", r"$\begin{bmatrix}2\\-2\\2\end{bmatrix}$", r"$\begin{bmatrix}-1\\-1\\1\end{bmatrix}$", r"$\begin{bmatrix}0\\1\\-1\end{bmatrix}$"],
        answer=3,
        sol=r"""เวกเตอร์ที่ตั้งฉากกับทั้งสองเวกเตอร์ขนานกับผลคูณเชิงเวกเตอร์
$$\begin{bmatrix}1\\1\\0\end{bmatrix} \times \begin{bmatrix}0\\1\\1\end{bmatrix} = \begin{bmatrix}1 \cdot 1 - 0 \cdot 1\\0 \cdot 0 - 1 \cdot 1\\1 \cdot 1 - 1 \cdot 0\end{bmatrix} = \begin{bmatrix}1\\-1\\1\end{bmatrix}$$
ตัวเลือก 3 คือ $2\begin{bmatrix}1\\-1\\1\end{bmatrix}$ ตรวจ: $2 - 2 + 0 = 0$ และ $0 - 2 + 2 = 0$ ✓
ตัวเลือกอื่นให้ผลคูณเชิงสเกลาร์ไม่เป็นศูนย์อย่างน้อยกับเวกเตอร์หนึ่ง เช่น ตัวเลือก 1 ได้ $1 + 1 + 0 = 2$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"จุดที่อยู่ห่างจากสองจุดเท่ากัน",
        q=r"""จุดบนแกน $Z$ ที่อยู่ห่างจากจุด $A(1, 2, 3)$ และ $B(-1, 0, 5)$ เป็นระยะเท่ากัน คือจุดใด""",
        choices=[r"$(0, 0, 1)$", r"$(0, 0, 5)$", r"$(0, 0, -3)$", r"$(0, 0, 3)$", r"$(0, 0, 4)$"],
        answer=4,
        sol=r"""จุดบนแกน $Z$ มีรูป $P(0, 0, z)$ ตั้ง $PA^2 = PB^2$
$$1 + 4 + (z - 3)^2 = 1 + 0 + (z - 5)^2$$
$$5 + z^2 - 6z + 9 = 1 + z^2 - 10z + 25 \Rightarrow 4z = 12 \Rightarrow z = 3$$
ตรวจ: $PA^2 = 1 + 4 + 0 = 5$ และ $PB^2 = 1 + 0 + 4 = 5$ ✓

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"มุมระหว่างเวกเตอร์จากขนาด",
        q=r"""ถ้า $|\vec u| = 2$, $|\vec v| = 3$ และ $|\vec u - \vec v| = \sqrt{19}$ มุมระหว่าง $\vec u$ และ $\vec v$ มีขนาดเท่าใด""",
        choices=[r"$60^\circ$", r"$120^\circ$", r"$150^\circ$", r"$30^\circ$", r"$90^\circ$"],
        answer=2,
        sol=r"""$$|\vec u - \vec v|^2 = |\vec u|^2 - 2\vec u \cdot \vec v + |\vec v|^2$$
$$19 = 4 - 2\vec u \cdot \vec v + 9 \Rightarrow \vec u \cdot \vec v = -3$$
$$\cos\theta = \dfrac{\vec u \cdot \vec v}{|\vec u||\vec v|} = \dfrac{-3}{6} = -\dfrac12 \Rightarrow \theta = 120^\circ$$
(ผลคูณเชิงสเกลาร์เป็นลบ แสดงว่ามุมเป็นมุมป้าน)

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"ขนาดของผลคูณเชิงเวกเตอร์",
        q=r"""ถ้า $|\vec u| = 3$, $|\vec v| = 4$ และ $\vec u \cdot \vec v = 6$ แล้ว $|\vec u \times \vec v|$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$12$", r"$3\sqrt3$", r"$2\sqrt{21}$", r"$6\sqrt3$"],
        answer=5,
        sol=r"""ใช้เอกลักษณ์ $|\vec u \times \vec v|^2 + (\vec u \cdot \vec v)^2 = |\vec u|^2|\vec v|^2$
(มาจาก $|\vec u||\vec v|\sin\theta$ และ $|\vec u||\vec v|\cos\theta$ กับ $\sin^2\theta + \cos^2\theta = 1$)
$$|\vec u \times \vec v|^2 = 9 \cdot 16 - 36 = 108 \Rightarrow |\vec u \times \vec v| = \sqrt{108} = 6\sqrt3$$
(มุมระหว่างเวกเตอร์คือ $60^\circ$ เพราะ $\cos\theta = \tfrac{6}{12}$)

ตอบ ข้อ 5""",
    ),
    # ---------- เติมคำตอบ ----------
    dict(
        level=1,
        topic=r"ขนาดของเวกเตอร์",
        q=r"""จงหาขนาดของเวกเตอร์ $4\mathbf{i} - 4\mathbf{j} + 7\mathbf{k}$""",
        answer=9,
        sol=r"""ขนาดของเวกเตอร์คือรากที่สองของผลบวกกำลังสองของส่วนประกอบ
$$\sqrt{4^2 + (-4)^2 + 7^2} = \sqrt{16 + 16 + 49} = \sqrt{81} = 9$$
<b>ข้อควรระวัง:</b> ส่วนประกอบที่ติดลบ เมื่อยกกำลังสองจะเป็นบวกเสมอ

ตอบ 9""",
    ),
    dict(
        level=1,
        topic=r"ผลคูณเชิงสเกลาร์",
        q=r"""กำหนด $\vec u = \begin{bmatrix}3\\1\\-2\end{bmatrix}$ และ $\vec v = \begin{bmatrix}2\\4\\1\end{bmatrix}$ จงหา $\vec u \cdot \vec v$""",
        answer=8,
        sol=r"""คูณส่วนประกอบที่ตรงกันแล้วบวก
$$\vec u \cdot \vec v = (3)(2) + (1)(4) + (-2)(1) = 6 + 4 - 2 = 8$$
เนื่องจากผลเป็นบวก มุมระหว่างเวกเตอร์ทั้งสองจึงเป็นมุมแหลม

ตอบ 8""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่สามเหลี่ยมในสามมิติ",
        q=r"""จงหาพื้นที่ของสามเหลี่ยมที่มีจุดยอด $O(0, 0, 0)$, $B(2, 0, 0)$ และ $C(0, 3, 4)$""",
        answer=5,
        sol=r"""ใช้ $\text{พื้นที่} = \dfrac12|\overrightarrow{OB} \times \overrightarrow{OC}|$
$$\begin{bmatrix}2\\0\\0\end{bmatrix} \times \begin{bmatrix}0\\3\\4\end{bmatrix} = \begin{bmatrix}0 \cdot 4 - 0 \cdot 3\\0 \cdot 0 - 2 \cdot 4\\2 \cdot 3 - 0 \cdot 0\end{bmatrix} = \begin{bmatrix}0\\-8\\6\end{bmatrix}$$
ขนาด $= \sqrt{64 + 36} = 10$ พื้นที่ $= \dfrac12(10) = 5$
(ตรวจแบบเรขาคณิต: $OB$ อยู่บนแกน $X$ ยาว 2 ส่วน $OC$ อยู่ในระนาบ $YZ$ ยาว 5 และตั้งฉากกับ $OB$ จึงได้พื้นที่ $\tfrac12 \cdot 2 \cdot 5 = 5$)

ตอบ 5""",
    ),
    dict(
        level=2,
        topic=r"ปริมาตรทรงสี่เหลี่ยมด้านขนาน",
        q=r"""จงหาปริมาตรของทรงสี่เหลี่ยมด้านขนานที่มีเวกเตอร์ $\begin{bmatrix}2\\1\\0\end{bmatrix}$, $\begin{bmatrix}0\\3\\1\end{bmatrix}$ และ $\begin{bmatrix}1\\0\\4\end{bmatrix}$ เป็นสันประชิด""",
        answer=25,
        sol=r"""ปริมาตร $= |\vec u \cdot (\vec v \times \vec w)|$ = ค่าสัมบูรณ์ของดีเทอร์มิแนนต์
$$\begin{vmatrix}2 & 1 & 0 \\ 0 & 3 & 1 \\ 1 & 0 & 4\end{vmatrix} = 2(3 \cdot 4 - 1 \cdot 0) - 1(0 \cdot 4 - 1 \cdot 1) + 0 = 24 + 1 = 25$$
ปริมาตร $= 25$ ลูกบาศก์หน่วย

ตอบ 25""",
    ),
    dict(
        level=2,
        topic=r"สมบัติผลคูณเชิงสเกลาร์",
        q=r"""ถ้า $|\vec u| = 5$ และ $|\vec v| = 3$ จงหาค่าของ $(\vec u + \vec v) \cdot (\vec u - \vec v)$""",
        answer=16,
        sol=r"""กระจายผลคูณเชิงสเกลาร์ (มีสมบัติการแจกแจงและการสลับที่)
$$(\vec u + \vec v) \cdot (\vec u - \vec v) = \vec u \cdot \vec u - \vec u \cdot \vec v + \vec v \cdot \vec u - \vec v \cdot \vec v = |\vec u|^2 - |\vec v|^2$$
เพราะ $\vec u \cdot \vec v = \vec v \cdot \vec u$ จึงหักล้างกัน
$$= 25 - 9 = 16$$
ไม่ต้องรู้มุมระหว่าง $\vec u$ และ $\vec v$ เลย

ตอบ 16""",
    ),
]
