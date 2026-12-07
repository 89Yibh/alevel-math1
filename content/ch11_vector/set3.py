# -*- coding: utf-8 -*-
SET = 3
QUESTIONS = [
    dict(
        level=3,
        topic=r"เวกเตอร์ขนานที่มีขนาดกำหนด",
        q=r"""ให้ $\vec a = \begin{bmatrix}2\\-1\\2\end{bmatrix}$ ถ้า $\vec b$ ขนานกับ $\vec a$ แต่มีทิศทางตรงข้ามกัน และ $|\vec b| = 6$ แล้ว $\vec b$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}4\\-2\\4\end{bmatrix}$", r"$\begin{bmatrix}-4\\2\\-4\end{bmatrix}$", r"$\begin{bmatrix}-12\\6\\-12\end{bmatrix}$", r"$\begin{bmatrix}-2\\1\\-2\end{bmatrix}$", r"$\begin{bmatrix}-4\\-2\\-4\end{bmatrix}$"],
        answer=2,
        sol=r"""เวกเตอร์ที่ขนานกับ $\vec a$ อยู่ในรูป $t\vec a$ และทิศตรงข้ามต้องมี $t \lt 0$
$|\vec a| = \sqrt{4 + 1 + 4} = 3$ จึง $|t\vec a| = 3|t| = 6 \Rightarrow |t| = 2 \Rightarrow t = -2$
$$\vec b = -2\begin{bmatrix}2\\-1\\2\end{bmatrix} = \begin{bmatrix}-4\\2\\-4\end{bmatrix}$$
(ตัวเลือก 1 มีขนาด 6 แต่ทิศเดียวกับ $\vec a$, ตัวเลือก 3 มีขนาด 18, ตัวเลือก 5 ไม่ขนานกับ $\vec a$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"มุมระหว่างเส้นทแยงมุมของลูกบาศก์",
        q=r"""ลูกบาศก์ที่มีจุดยอดหนึ่งที่จุดกำเนิดและขอบอยู่บนแกนบวกทั้งสาม (ยาวด้านละ 1 หน่วย) ถ้า $\theta$ เป็นมุมแหลมระหว่างเส้นทแยงมุมภายในสองเส้นจาก $(0, 0, 0)$ ไป $(1, 1, 1)$ และจาก $(0, 0, 1)$ ไป $(1, 1, 0)$ แล้ว $\cos\theta$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{1}{2}$", r"$\dfrac{\sqrt2}{3}$", r"$\dfrac{2}{3}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{\sqrt3}$"],
        answer=4,
        sol=r"""เวกเตอร์ทิศของเส้นทแยงมุมทั้งสอง:
$$\vec d_1 = \begin{bmatrix}1\\1\\1\end{bmatrix}, \qquad \vec d_2 = \begin{bmatrix}1 - 0\\1 - 0\\0 - 1\end{bmatrix} = \begin{bmatrix}1\\1\\-1\end{bmatrix}$$
$$\cos\theta = \dfrac{|\vec d_1 \cdot \vec d_2|}{|\vec d_1||\vec d_2|} = \dfrac{|1 + 1 - 1|}{\sqrt3 \cdot \sqrt3} = \dfrac13$$
(ใช้ค่าสัมบูรณ์เพราะต้องการมุมแหลม; $\dfrac{1}{\sqrt3}$ คือโคไซน์ของมุมระหว่างเส้นทแยงมุมภายในกับขอบ)

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"สมบัติผลคูณเชิงสเกลาร์",
        q=r"""ถ้า $|\vec a| = 1$, $|\vec b| = 2$ และ $\vec a \cdot \vec b = 1$ แล้ว $(\vec a + \vec b) \cdot (2\vec a - \vec b)$ เท่ากับข้อใด""",
        choices=[r"$-1$", r"$1$", r"$-3$", r"$3$", r"$-5$"],
        answer=1,
        sol=r"""กระจายด้วยสมบัติการแจกแจง:
$$(\vec a + \vec b) \cdot (2\vec a - \vec b) = 2\vec a \cdot \vec a - \vec a \cdot \vec b + 2\vec b \cdot \vec a - \vec b \cdot \vec b$$
$$= 2|\vec a|^2 + \vec a \cdot \vec b - |\vec b|^2 = 2(1) + 1 - 4 = -1$$
<b>กับดัก:</b> ลืมว่า $-\vec a \cdot \vec b + 2\vec a \cdot \vec b = +\vec a \cdot \vec b$ แล้วได้ $-3$

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"พื้นที่สี่เหลี่ยมด้านขนาน",
        q=r"""$ABCD$ เป็นรูปสี่เหลี่ยมด้านขนาน มี $A(1, 0, 1)$, $B(2, 2, 1)$ และ $D(1, 1, 3)$ พื้นที่ของ $ABCD$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{\sqrt{21}}{2}$", r"$21$", r"$\sqrt{17}$", r"$5$", r"$\sqrt{21}$"],
        answer=5,
        sol=r"""ด้านประชิดที่จุด $A$ คือ $\overrightarrow{AB} = \begin{bmatrix}1\\2\\0\end{bmatrix}$ และ $\overrightarrow{AD} = \begin{bmatrix}0\\1\\2\end{bmatrix}$
$$\overrightarrow{AB} \times \overrightarrow{AD} = \begin{bmatrix}2 \cdot 2 - 0 \cdot 1\\0 \cdot 0 - 1 \cdot 2\\1 \cdot 1 - 2 \cdot 0\end{bmatrix} = \begin{bmatrix}4\\-2\\1\end{bmatrix}$$
พื้นที่ $= \sqrt{16 + 4 + 1} = \sqrt{21}$
(ตัวเลือก 1 คือพื้นที่ของสามเหลี่ยม $ABD$ ซึ่งเป็นครึ่งหนึ่ง)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์แบ่งครึ่งมุม",
        q=r"""ให้ $\vec a = \begin{bmatrix}3\\0\\4\end{bmatrix}$ และ $\vec b = \begin{bmatrix}0\\0\\2\end{bmatrix}$ เวกเตอร์ในข้อใดมีทิศทางแบ่งครึ่งมุมระหว่าง $\vec a$ และ $\vec b$""",
        choices=[r"$\begin{bmatrix}1\\0\\2\end{bmatrix}$", r"$\begin{bmatrix}3\\0\\6\end{bmatrix}$", r"$\begin{bmatrix}1\\0\\3\end{bmatrix}$", r"$\begin{bmatrix}3\\0\\2\end{bmatrix}$", r"$\begin{bmatrix}1\\0\\1\end{bmatrix}$"],
        answer=3,
        sol=r"""ผลบวกของ<b>เวกเตอร์หนึ่งหน่วย</b>สองเวกเตอร์ อยู่ในแนวแบ่งครึ่งมุม (เป็นเส้นทแยงมุมของรูปสี่เหลี่ยมขนมเปียกปูน)
$$\dfrac{\vec a}{|\vec a|} + \dfrac{\vec b}{|\vec b|} = \begin{bmatrix}3/5\\0\\4/5\end{bmatrix} + \begin{bmatrix}0\\0\\1\end{bmatrix} = \begin{bmatrix}3/5\\0\\9/5\end{bmatrix} = \dfrac35\begin{bmatrix}1\\0\\3\end{bmatrix}$$
จึงขนานกับ $\begin{bmatrix}1\\0\\3\end{bmatrix}$
<b>กับดัก:</b> $\vec a + \vec b = \begin{bmatrix}3\\0\\6\end{bmatrix}$ ไม่แบ่งครึ่งมุม เพราะ $|\vec a| \ne |\vec b|$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ตั้งฉากที่มีขนาดกำหนด",
        q=r"""เวกเตอร์ในข้อใดมีขนาด 3 หน่วย และตั้งฉากกับทั้ง $\begin{bmatrix}1\\2\\2\end{bmatrix}$ และ $\begin{bmatrix}2\\1\\-2\end{bmatrix}$""",
        choices=[r"$\begin{bmatrix}-2\\2\\-1\end{bmatrix}$", r"$\begin{bmatrix}-6\\6\\-3\end{bmatrix}$", r"$\begin{bmatrix}2\\2\\-1\end{bmatrix}$", r"$\begin{bmatrix}1\\-2\\2\end{bmatrix}$", r"$\begin{bmatrix}-2\\-2\\1\end{bmatrix}$"],
        answer=1,
        sol=r"""$$\begin{bmatrix}1\\2\\2\end{bmatrix} \times \begin{bmatrix}2\\1\\-2\end{bmatrix} = \begin{bmatrix}2(-2) - 2(1)\\2(2) - 1(-2)\\1(1) - 2(2)\end{bmatrix} = \begin{bmatrix}-6\\6\\-3\end{bmatrix}$$
ขนาด $= \sqrt{36 + 36 + 9} = 9$ ต้องการขนาด 3 จึงหารด้วย 3 ได้ $\pm\begin{bmatrix}-2\\2\\-1\end{bmatrix}$
ตรวจ: $-2 + 4 - 2 = 0$ ✓ และ $-4 + 2 + 2 = 0$ ✓
(ตัวเลือก 2 ตั้งฉากแต่ขนาด 9; ตัวเลือกอื่นขนาด 3 แต่ไม่ตั้งฉาก เช่นตัวเลือก 3: $2 + 4 - 2 = 4 \ne 0$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"ปริมาตรทรงสี่หน้า",
        q=r"""ทรงสี่หน้าที่มีจุดยอด $O(0, 0, 0)$, $A(1, 0, 0)$, $B(0, 1, 0)$ และ $C(1, 1, k)$ เมื่อ $k \gt 0$ มีปริมาตร 2 ลูกบาศก์หน่วย ค่าของ $k$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$6$", r"$4$", r"$12$", r"$3$"],
        answer=4,
        sol=r"""ปริมาตรทรงสี่หน้า $= \dfrac16\left|\overrightarrow{OA} \cdot (\overrightarrow{OB} \times \overrightarrow{OC})\right|$
$$\begin{vmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & k\end{vmatrix} = 1(1 \cdot k - 0 \cdot 1) - 0 + 0 = k$$
$$\dfrac{|k|}{6} = 2 \Rightarrow k = 12 \quad (k \gt 0)$$
(ตรวจแบบเรขาคณิต: ฐาน $OAB$ มีพื้นที่ $\tfrac12$ ความสูง $k$ ปริมาตร $\tfrac13 \cdot \tfrac12 \cdot k = \tfrac{k}{6}$ ✓)

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"สมบัติของผลคูณเชิงเวกเตอร์",
        q=r"""ให้ $\vec u, \vec v, \vec w$ เป็นเวกเตอร์ใด ๆ ที่ไม่เป็นเวกเตอร์ศูนย์ พิจารณาข้อความต่อไปนี้
ก. $(\vec u \times \vec v) \cdot \vec u = 0$
ข. ถ้า $|\vec u \times \vec v| = |\vec u||\vec v|$ แล้ว $\vec u$ ตั้งฉากกับ $\vec v$
ค. $\vec u \times (\vec v \times \vec w) = (\vec u \times \vec v) \times \vec w$ เสมอ
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=2,
        sol=r"""<b>ก.</b> $\vec u \times \vec v$ ตั้งฉากกับ $\vec u$ เสมอ จึงดอตกันได้ 0 <b>ถูก</b>
<b>ข.</b> $|\vec u \times \vec v| = |\vec u||\vec v|\sin\theta$ เท่ากับ $|\vec u||\vec v|$ เมื่อ $\sin\theta = 1$ คือ $\theta = 90^\circ$ <b>ถูก</b>
<b>ค.</b> ผลคูณเชิงเวกเตอร์ไม่มีสมบัติการเปลี่ยนกลุ่ม ตัวอย่างค้าน: $\mathbf{i} \times (\mathbf{i} \times \mathbf{j}) = \mathbf{i} \times \mathbf{k} = -\mathbf{j}$ แต่ $(\mathbf{i} \times \mathbf{i}) \times \mathbf{j} = \vec 0 \times \mathbf{j} = \vec 0$ <b>ผิด</b>

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ความสัมพันธ์ของผลคูณสองแบบ",
        q=r"""ถ้า $|\vec u| = 4$, $|\vec v| = 5$, $|\vec u \times \vec v| = 12$ และมุมระหว่าง $\vec u$ กับ $\vec v$ เป็นมุมแหลม แล้ว $|\vec u + \vec v|$ เท่ากับข้อใด""",
        choices=[r"$9$", r"$\sqrt{41}$", r"$\sqrt{65}$", r"$3$", r"$\sqrt{73}$"],
        answer=5,
        sol=r"""จากเอกลักษณ์ $(\vec u \cdot \vec v)^2 + |\vec u \times \vec v|^2 = |\vec u|^2|\vec v|^2$
$$(\vec u \cdot \vec v)^2 = 400 - 144 = 256 \Rightarrow \vec u \cdot \vec v = 16 \quad (\text{มุมแหลม จึงเป็นบวก})$$
$$|\vec u + \vec v|^2 = 16 + 2(16) + 25 = 73 \Rightarrow |\vec u + \vec v| = \sqrt{73}$$
(ถ้ามุมป้านจะได้ $\vec u \cdot \vec v = -16$ และ $|\vec u + \vec v| = 3$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"โคไซน์แสดงทิศทาง",
        q=r"""เวกเตอร์ $\vec v$ มีขนาด 6 หน่วย และทำมุมแหลมขนาดเท่ากันกับแกน $X$, แกน $Y$ และแกน $Z$ ทางบวก $\vec v$ คือข้อใด""",
        choices=[r"$2\mathbf{i} + 2\mathbf{j} + 2\mathbf{k}$", r"$6\mathbf{i} + 6\mathbf{j} + 6\mathbf{k}$", r"$2\sqrt3\,\mathbf{i} + 2\sqrt3\,\mathbf{j} + 2\sqrt3\,\mathbf{k}$", r"$\sqrt6\,\mathbf{i} + \sqrt6\,\mathbf{j} + \sqrt6\,\mathbf{k}$", r"$3\mathbf{i} + 3\mathbf{j} + 3\mathbf{k}$"],
        answer=3,
        sol=r"""มุมเท่ากัน: $\cos\alpha = \cos\beta = \cos\gamma = c$ และ $3c^2 = 1 \Rightarrow c = \dfrac{1}{\sqrt3}$ (มุมแหลม จึงเป็นบวก)
เวกเตอร์ $= |\vec v|(\cos\alpha, \cos\beta, \cos\gamma) = 6 \cdot \dfrac{1}{\sqrt3}(1, 1, 1) = 2\sqrt3(1, 1, 1)$
ตรวจขนาด: $\sqrt{12 + 12 + 12} = 6$ ✓ (ตัวเลือก 1 มีขนาด $2\sqrt3$ ส่วนตัวเลือก 5 มีขนาด $3\sqrt3$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์กับเซนทรอยด์",
        q=r"""ในสามเหลี่ยม $ABC$ ให้ $G$ เป็นเซนทรอยด์ ถ้า $\overrightarrow{AG} = k\left(\overrightarrow{AB} + \overrightarrow{AC}\right)$ แล้ว $k$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{1}{2}$", r"$\dfrac{1}{3}$", r"$\dfrac{2}{3}$", r"$\dfrac{1}{6}$", r"$1$"],
        answer=2,
        sol=r"""ให้ $M$ เป็นจุดกึ่งกลางของ $BC$ จะได้ $\overrightarrow{AM} = \dfrac12\left(\overrightarrow{AB} + \overrightarrow{AC}\right)$
เซนทรอยด์แบ่งเส้นมัธยฐานในอัตราส่วน $AG : GM = 2 : 1$ จึง
$$\overrightarrow{AG} = \dfrac23\overrightarrow{AM} = \dfrac23 \cdot \dfrac12\left(\overrightarrow{AB} + \overrightarrow{AC}\right) = \dfrac13\left(\overrightarrow{AB} + \overrightarrow{AC}\right)$$
ดังนั้น $k = \dfrac13$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ค่าต่ำสุดของขนาดเวกเตอร์",
        q=r"""ค่าน้อยที่สุดของ $\left|x\mathbf{i} + (x + 1)\mathbf{j} + 2\mathbf{k}\right|$ เมื่อ $x$ เป็นจำนวนจริง เท่ากับข้อใด""",
        choices=[r"$2$", r"$\sqrt5$", r"$\dfrac92$", r"$\dfrac{3}{2}$", r"$\dfrac{3\sqrt2}{2}$"],
        answer=5,
        sol=r"""$$|\vec v|^2 = x^2 + (x + 1)^2 + 4 = 2x^2 + 2x + 5 = 2\left(x + \dfrac12\right)^2 + \dfrac92$$
ค่าน้อยที่สุดเมื่อ $x = -\dfrac12$ ได้ $|\vec v|^2 = \dfrac92$
$$|\vec v|_{\min} = \sqrt{\dfrac92} = \dfrac{3}{\sqrt2} = \dfrac{3\sqrt2}{2}$$
<b>กับดัก:</b> ตอบ $\dfrac92$ ซึ่งเป็นค่าของ $|\vec v|^2$ ไม่ใช่ $|\vec v|$

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"มุมระหว่างเวกเตอร์จากขนาด",
        q=r"""ให้ $\vec u$ และ $\vec v$ เป็นเวกเตอร์ที่ไม่เป็นเวกเตอร์ศูนย์ โดย $|\vec u| = |\vec v| = |\vec u + \vec v|$ มุมระหว่าง $\vec u$ และ $\vec v$ มีขนาดเท่าใด""",
        choices=[r"$60^\circ$", r"$90^\circ$", r"$150^\circ$", r"$120^\circ$", r"$30^\circ$"],
        answer=4,
        sol=r"""ให้ $|\vec u| = |\vec v| = |\vec u + \vec v| = r \gt 0$
$$|\vec u + \vec v|^2 = |\vec u|^2 + 2\vec u \cdot \vec v + |\vec v|^2 \Rightarrow r^2 = 2r^2 + 2\vec u \cdot \vec v \Rightarrow \vec u \cdot \vec v = -\dfrac{r^2}{2}$$
$$\cos\theta = \dfrac{-r^2/2}{r \cdot r} = -\dfrac12 \Rightarrow \theta = 120^\circ$$
(เชิงเรขาคณิต: $\vec u$, $\vec v$ และ $-(\vec u + \vec v)$ ประกอบเป็นสามเหลี่ยมด้านเท่า)
<b>กับดัก:</b> ตอบ $60^\circ$ ซึ่งเป็นกรณี $|\vec u - \vec v| = r$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ระยะจากจุดถึงเส้นตรงด้วยเวกเตอร์",
        q=r"""ระยะทางจากจุด $P(2, 3, 4)$ ไปยังเส้นตรงที่ผ่านจุด $A(1, 1, 1)$ และขนานกับเวกเตอร์ $\vec d = \begin{bmatrix}1\\2\\2\end{bmatrix}$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{\sqrt5}{3}$", r"$\dfrac{5}{3}$", r"$\dfrac{11}{3}$", r"$\sqrt{14}$", r"$\dfrac{\sqrt5}{9}$"],
        answer=1,
        sol=r"""$\overrightarrow{AP} = \begin{bmatrix}1\\2\\3\end{bmatrix}$ แยกเป็นส่วนที่ขนานกับ $\vec d$ และส่วนที่ตั้งฉาก
ความยาวภาพฉายบน $\vec d$: $\dfrac{\overrightarrow{AP} \cdot \vec d}{|\vec d|} = \dfrac{1 + 4 + 6}{3} = \dfrac{11}{3}$
ระยะทาง (ส่วนที่ตั้งฉาก) จากพีทาโกรัส:
$$h^2 = |\overrightarrow{AP}|^2 - \left(\dfrac{11}{3}\right)^2 = 14 - \dfrac{121}{9} = \dfrac{5}{9} \Rightarrow h = \dfrac{\sqrt5}{3}$$
ตรวจด้วย $h = \dfrac{|\overrightarrow{AP} \times \vec d|}{|\vec d|}$: $\overrightarrow{AP} \times \vec d = \begin{bmatrix}-2\\1\\0\end{bmatrix}$ ได้ $\dfrac{\sqrt5}{3}$ ✓

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"พื้นที่สามเหลี่ยมในสามมิติ",
        q=r"""พื้นที่ของสามเหลี่ยมที่มีจุดยอดเป็นจุดปลายของเวกเตอร์ $\mathbf{i}$, $\mathbf{j}$ และ $\mathbf{k}$ (เมื่อวางหางที่จุดกำเนิด) เท่ากับข้อใด""",
        choices=[r"$\dfrac12$", r"$\sqrt3$", r"$\dfrac{\sqrt3}{2}$", r"$\dfrac{\sqrt2}{2}$", r"$\dfrac{3}{2}$"],
        answer=3,
        sol=r"""จุดยอดคือ $A(1, 0, 0)$, $B(0, 1, 0)$, $C(0, 0, 1)$
$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{bmatrix}-1\\1\\0\end{bmatrix} \times \begin{bmatrix}-1\\0\\1\end{bmatrix} = \begin{bmatrix}1\\1\\1\end{bmatrix}$$
พื้นที่ $= \dfrac12\sqrt3 = \dfrac{\sqrt3}{2}$
ตรวจ: ทุกด้านยาว $\sqrt2$ เป็นสามเหลี่ยมด้านเท่า พื้นที่ $= \dfrac{\sqrt3}{4}(\sqrt2)^2 = \dfrac{\sqrt3}{2}$ ✓

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ความสูงของทรงสี่หน้า",
        q=r"""ทรงสี่หน้า $OABC$ มี $O(0, 0, 0)$, $A(1, 0, 0)$, $B(0, 2, 0)$ และ $C(0, 0, 3)$ ความสูงที่วัดจาก $O$ ตั้งฉากไปยังหน้า $ABC$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\dfrac{7}{6}$", r"$\dfrac{3}{7}$", r"$\dfrac{12}{7}$", r"$\dfrac{6}{7}$"],
        answer=5,
        sol=r"""<b>ปริมาตร:</b> $V = \dfrac16\left|\begin{vmatrix}1 & 0 & 0\\0 & 2 & 0\\0 & 0 & 3\end{vmatrix}\right| = \dfrac{6}{6} = 1$
<b>พื้นที่หน้า $ABC$:</b> $\overrightarrow{AB} \times \overrightarrow{AC} = \begin{bmatrix}-1\\2\\0\end{bmatrix} \times \begin{bmatrix}-1\\0\\3\end{bmatrix} = \begin{bmatrix}6\\3\\2\end{bmatrix}$ ขนาด 7 พื้นที่ $= \dfrac72$
ปริมาตรทรงสี่หน้า $= \dfrac13 \times \text{พื้นที่ฐาน} \times \text{สูง}$:
$$1 = \dfrac13 \cdot \dfrac72 \cdot h \Rightarrow h = \dfrac{6}{7}$$

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"ผลบวกเวกเตอร์เป็นศูนย์",
        q=r"""ให้ $\vec a, \vec b, \vec c$ เป็นเวกเตอร์หนึ่งหน่วย โดย $\vec a + \vec b + \vec c = \vec 0$ ค่าของ $\vec a \cdot \vec b + \vec b \cdot \vec c + \vec c \cdot \vec a$ เท่ากับข้อใด""",
        choices=[r"$0$", r"$-\dfrac{3}{2}$", r"$\dfrac{3}{2}$", r"$-3$", r"$-\dfrac{1}{2}$"],
        answer=2,
        sol=r"""ยกกำลังสองของขนาดของเวกเตอร์ศูนย์:
$$0 = |\vec a + \vec b + \vec c|^2 = |\vec a|^2 + |\vec b|^2 + |\vec c|^2 + 2(\vec a \cdot \vec b + \vec b \cdot \vec c + \vec c \cdot \vec a)$$
$$0 = 3 + 2S \Rightarrow S = -\dfrac32$$
(เชิงเรขาคณิต: เวกเตอร์ทั้งสามทำมุมกัน $120^\circ$ แต่ละคู่ จึงแต่ละผลคูณเป็น $-\dfrac12$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"มุมระหว่างเส้นทแยงมุม",
        q=r"""ถ้า $|\vec u| = 2$, $|\vec v| = 1$ และมุมระหว่าง $\vec u$ กับ $\vec v$ เท่ากับ $60^\circ$ ให้ $\theta$ เป็นมุมระหว่าง $\vec u + \vec v$ กับ $\vec u - \vec v$ แล้ว $\cos\theta$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{3}{7}$", r"$\dfrac{1}{2}$", r"$\dfrac{\sqrt{21}}{7}$", r"$\dfrac{\sqrt3}{3}$", r"$\dfrac{3}{\sqrt7}$"],
        answer=3,
        sol=r"""$\vec u \cdot \vec v = 2 \cdot 1 \cdot \cos 60^\circ = 1$
$$(\vec u + \vec v) \cdot (\vec u - \vec v) = |\vec u|^2 - |\vec v|^2 = 4 - 1 = 3$$
$$|\vec u + \vec v|^2 = 4 + 2 + 1 = 7, \qquad |\vec u - \vec v|^2 = 4 - 2 + 1 = 3$$
$$\cos\theta = \dfrac{3}{\sqrt7 \cdot \sqrt3} = \dfrac{3}{\sqrt{21}} = \dfrac{\sqrt{21}}{7}$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ปริมาตรทรงสี่หน้า",
        q=r"""ทรงสี่หน้าที่มีจุดยอด $A(1, 1, 1)$, $B(2, 1, 3)$, $C(3, 2, 1)$ และ $D(1, 3, 2)$ มีปริมาตรเท่าใด""",
        choices=[r"$9$", r"$3$", r"$\dfrac{9}{2}$", r"$\dfrac{3}{2}$", r"$\dfrac{1}{2}$"],
        answer=4,
        sol=r"""ใช้สันจากจุด $A$: $\overrightarrow{AB} = \begin{bmatrix}1\\0\\2\end{bmatrix}$, $\overrightarrow{AC} = \begin{bmatrix}2\\1\\0\end{bmatrix}$, $\overrightarrow{AD} = \begin{bmatrix}0\\2\\1\end{bmatrix}$
$$\begin{vmatrix}1 & 0 & 2 \\ 2 & 1 & 0 \\ 0 & 2 & 1\end{vmatrix} = 1(1 - 0) - 0 + 2(4 - 0) = 9$$
ปริมาตร $= \dfrac16 \times 9 = \dfrac32$
<b>กับดัก:</b> ใช้พิกัดจุดยอดโดยตรง (ไม่ลบ $A$) หรือลืมหาร 6 จะได้ 9

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"หาเวกเตอร์จากเงื่อนไขมุม",
        q=r"""เวกเตอร์ $\vec w$ ที่มีขนาด 2 หน่วย ตั้งฉากกับ $\mathbf{i} + \mathbf{j}$ และทำมุม $45^\circ$ กับแกน $Z$ ทางบวก มีทั้งหมดกี่เวกเตอร์""",
        choices=[r"$2$", r"$1$", r"$4$", r"$0$", r"มากมายนับไม่ถ้วน"],
        answer=1,
        sol=r"""ให้ $\vec w = \begin{bmatrix}a\\b\\c\end{bmatrix}$
ตั้งฉากกับ $\mathbf{i} + \mathbf{j}$: $a + b = 0 \Rightarrow b = -a$
ทำมุม $45^\circ$ กับแกน $Z$: $\cos 45^\circ = \dfrac{c}{|\vec w|} \Rightarrow c = 2 \cdot \dfrac{1}{\sqrt2} = \sqrt2$
ขนาด 2: $a^2 + a^2 + 2 = 4 \Rightarrow a^2 = 1 \Rightarrow a = \pm 1$
ได้ $\vec w = \mathbf{i} - \mathbf{j} + \sqrt2\mathbf{k}$ หรือ $-\mathbf{i} + \mathbf{j} + \sqrt2\mathbf{k}$ รวม 2 เวกเตอร์

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"สมบัติผลคูณเชิงเวกเตอร์ของเวกเตอร์หนึ่งหน่วย",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. $(\mathbf{i} \times \mathbf{j}) \times \mathbf{j} = -\mathbf{i}$
ข. $\mathbf{i} \times (\mathbf{j} \times \mathbf{j}) = \vec 0$
ค. $(\vec u + \vec v) \cdot (\vec u \times \vec v) = 0$ สำหรับเวกเตอร์ $\vec u, \vec v$ ใด ๆ
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=5,
        sol=r"""<b>ก.</b> $\mathbf{i} \times \mathbf{j} = \mathbf{k}$ และ $\mathbf{k} \times \mathbf{j} = -(\mathbf{j} \times \mathbf{k}) = -\mathbf{i}$ <b>ถูก</b>
<b>ข.</b> $\mathbf{j} \times \mathbf{j} = \vec 0$ และ $\mathbf{i} \times \vec 0 = \vec 0$ <b>ถูก</b>
<b>ค.</b> $\vec u \times \vec v$ ตั้งฉากกับทั้ง $\vec u$ และ $\vec v$ จึง $(\vec u + \vec v) \cdot (\vec u \times \vec v) = \vec u \cdot (\vec u \times \vec v) + \vec v \cdot (\vec u \times \vec v) = 0 + 0$ <b>ถูก</b>

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"พื้นที่สามเหลี่ยมในรูปเวกเตอร์",
        q=r"""ให้ $|\vec u \times \vec v| = 2$ สามเหลี่ยม $ABC$ มี $\overrightarrow{AB} = 2\vec u + \vec v$ และ $\overrightarrow{AC} = \vec u - 3\vec v$ พื้นที่ของสามเหลี่ยม $ABC$ เท่ากับข้อใด""",
        choices=[r"$5$", r"$7$", r"$14$", r"$10$", r"$6$"],
        answer=2,
        sol=r"""$$(2\vec u + \vec v) \times (\vec u - 3\vec v) = 2(\vec u \times \vec u) - 6(\vec u \times \vec v) + (\vec v \times \vec u) - 3(\vec v \times \vec v)$$
$$= \vec 0 - 6(\vec u \times \vec v) - (\vec u \times \vec v) - \vec 0 = -7(\vec u \times \vec v)$$
พื้นที่ $= \dfrac12 \cdot 7|\vec u \times \vec v| = \dfrac12 \cdot 7 \cdot 2 = 7$
<b>กับดัก:</b> ใช้ $\vec v \times \vec u = +\vec u \times \vec v$ จะได้ $-5$ แล้วตอบพื้นที่ 5 (ผลคูณดีเทอร์มิแนนต์ของสัมประสิทธิ์ $2(-3) - 1(1) = -7$ เป็นวิธีตรวจเร็ว)

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"หาเวกเตอร์จากผลคูณเชิงสเกลาร์",
        q=r"""เวกเตอร์ $\vec u$ สอดคล้องกับ $\vec u \cdot (\mathbf{i} + \mathbf{j}) = 3$, $\vec u \cdot (\mathbf{j} + \mathbf{k}) = 5$ และ $\vec u \cdot (\mathbf{i} + \mathbf{k}) = 4$ ขนาดของ $\vec u$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$\sqrt{50}$", r"$\sqrt{12}$", r"$\sqrt{14}$", r"$\sqrt{17}$"],
        answer=4,
        sol=r"""ให้ $\vec u = x\mathbf{i} + y\mathbf{j} + z\mathbf{k}$ ได้ระบบสมการ
$$x + y = 3, \quad y + z = 5, \quad x + z = 4$$
บวกทั้งสาม: $2(x + y + z) = 12 \Rightarrow x + y + z = 6$
จึงได้ $z = 3$, $x = 1$, $y = 2$
$$|\vec u| = \sqrt{1 + 4 + 9} = \sqrt{14}$$
<b>กับดัก:</b> ตอบ 6 ซึ่งคือ $x + y + z$ ไม่ใช่ขนาด

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ค่าสูงสุดของขนาดผลคูณเชิงเวกเตอร์",
        q=r"""ให้ $|\vec u| = 3$, $|\vec v| = 4$ และ $\vec u \cdot \vec v \ge 6$ ค่ามากที่สุดของ $|\vec u \times \vec v|$ เท่ากับข้อใด""",
        choices=[r"$12$", r"$6$", r"$6\sqrt3$", r"$\sqrt{108}/2$", r"$3\sqrt{15}$"],
        answer=3,
        sol=r"""จาก $|\vec u \times \vec v|^2 = |\vec u|^2|\vec v|^2 - (\vec u \cdot \vec v)^2 = 144 - (\vec u \cdot \vec v)^2$
เงื่อนไข $6 \le \vec u \cdot \vec v \le 12$ ทำให้ $(\vec u \cdot \vec v)^2 \ge 36$
$$|\vec u \times \vec v|^2 \le 144 - 36 = 108 \Rightarrow |\vec u \times \vec v| \le 6\sqrt3$$
ค่าสูงสุดเกิดเมื่อ $\vec u \cdot \vec v = 6$ (มุม $60^\circ$)
<b>กับดัก:</b> ตอบ 12 ซึ่งต้องการ $\vec u \perp \vec v$ (ขัดกับเงื่อนไข $\vec u \cdot \vec v \ge 6$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"เวกเตอร์ตั้งฉากกันสามเวกเตอร์",
        q=r"""ให้ $\vec u, \vec v, \vec w$ ตั้งฉากกันทุกคู่ โดย $|\vec u| = 2$, $|\vec v| = 3$ และ $|\vec w| = 6$ ถ้า $\theta$ เป็นมุมระหว่าง $\vec u + \vec v + \vec w$ กับ $\vec u$ แล้ว $\cos\theta$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{2}{7}$", r"$\dfrac{2}{11}$", r"$\dfrac{4}{7}$", r"$\dfrac{1}{3}$", r"$\dfrac{2}{\sqrt{11}}$"],
        answer=1,
        sol=r"""เพราะตั้งฉากกันทุกคู่ ผลคูณเชิงสเกลาร์ข้ามคู่เป็นศูนย์หมด
$$|\vec u + \vec v + \vec w|^2 = 4 + 9 + 36 = 49 \Rightarrow |\vec u + \vec v + \vec w| = 7$$
$$(\vec u + \vec v + \vec w) \cdot \vec u = |\vec u|^2 + 0 + 0 = 4$$
$$\cos\theta = \dfrac{4}{7 \cdot 2} = \dfrac27$$
(คล้ายโคไซน์แสดงทิศทางของเวกเตอร์ $(2, 3, 6)$ กับแกนแรก)

ตอบ ข้อ 1""",
    ),
    # ---------- เติมคำตอบ ----------
    dict(
        level=3,
        topic=r"พื้นที่สี่เหลี่ยมด้านขนาน",
        q=r"""$ABCD$ เป็นรูปสี่เหลี่ยมด้านขนาน (เรียงจุดยอดตามลำดับ) มี $A(1, 0, 2)$, $B(3, 1, 0)$ และ $C(4, 4, 1)$ ถ้า $S$ เป็นพื้นที่ของ $ABCD$ จงหาค่าของ $S^2$""",
        answer=90,
        sol=r"""ด้านประชิดที่ $A$: $\overrightarrow{AB} = \begin{bmatrix}2\\1\\-2\end{bmatrix}$ และ $\overrightarrow{AD} = \overrightarrow{BC} = \begin{bmatrix}1\\3\\1\end{bmatrix}$
$$\overrightarrow{AB} \times \overrightarrow{AD} = \begin{bmatrix}(1)(1) - (-2)(3)\\(-2)(1) - (2)(1)\\(2)(3) - (1)(1)\end{bmatrix} = \begin{bmatrix}7\\-4\\5\end{bmatrix}$$
$$S^2 = |\overrightarrow{AB} \times \overrightarrow{AD}|^2 = 49 + 16 + 25 = 90$$
<b>กับดัก:</b> ใช้ $\overrightarrow{AC}$ (เส้นทแยงมุม) เป็นด้านประชิด

ตอบ 90""",
    ),
    dict(
        level=3,
        topic=r"มุมระหว่างเวกเตอร์",
        q=r"""จงหาขนาดของมุม (หน่วยองศา) ระหว่างเวกเตอร์ $\mathbf{i} + \mathbf{k}$ และ $-\mathbf{i} + \mathbf{j}$""",
        answer=120,
        sol=r"""$\vec a = \begin{bmatrix}1\\0\\1\end{bmatrix}$, $\vec b = \begin{bmatrix}-1\\1\\0\end{bmatrix}$
$$\vec a \cdot \vec b = -1 + 0 + 0 = -1, \qquad |\vec a| = |\vec b| = \sqrt2$$
$$\cos\theta = \dfrac{-1}{2} \Rightarrow \theta = 120^\circ$$
(ผลคูณเชิงสเกลาร์ติดลบ มุมจึงเป็นมุมป้าน ไม่ใช่ $60^\circ$)

ตอบ 120""",
    ),
    dict(
        level=4,
        topic=r"ผลบวกเวกเตอร์เป็นศูนย์",
        q=r"""ให้ $\vec a + \vec b + \vec c = \vec 0$ โดย $|\vec a| = 3$, $|\vec b| = 4$ และ $|\vec c| = 5$ จงหาค่าของ $|\vec a \times \vec b|$""",
        answer=12,
        sol=r"""จาก $\vec c = -(\vec a + \vec b)$:
$$|\vec c|^2 = |\vec a|^2 + 2\vec a \cdot \vec b + |\vec b|^2 \Rightarrow 25 = 9 + 2\vec a \cdot \vec b + 16 \Rightarrow \vec a \cdot \vec b = 0$$
$\vec a$ ตั้งฉากกับ $\vec b$ จึง $|\vec a \times \vec b| = |\vec a||\vec b|\sin 90^\circ = 12$
(เชิงเรขาคณิต: เวกเตอร์ทั้งสามต่อกันเป็นสามเหลี่ยมมุมฉากด้าน 3, 4, 5 และ $|\vec a \times \vec b|$ คือสองเท่าของพื้นที่ $= 2 \times 6$)

ตอบ 12""",
    ),
    dict(
        level=4,
        topic=r"มุมระหว่างเวกเตอร์ที่มีพารามิเตอร์",
        q=r"""ให้ $\vec u = \begin{bmatrix}1\\2\\k\end{bmatrix}$ และ $\vec v = \begin{bmatrix}k\\1\\2\end{bmatrix}$ จงหาผลบวกของค่า $k$ ทั้งหมดที่ทำให้มุมระหว่าง $\vec u$ และ $\vec v$ เท่ากับ $60^\circ$""",
        answer=6,
        sol=r"""$\vec u \cdot \vec v = k + 2 + 2k = 3k + 2$ และ $|\vec u| = |\vec v| = \sqrt{5 + k^2}$
$$\cos 60^\circ = \dfrac{3k + 2}{5 + k^2} = \dfrac12 \Rightarrow 6k + 4 = 5 + k^2 \Rightarrow k^2 - 6k + 1 = 0$$
ได้ $k = 3 \pm 2\sqrt2$ ทั้งสองค่าเป็นบวก ทำให้ $3k + 2 \gt 0$ สอดคล้องกับ $\cos 60^\circ \gt 0$ จึงใช้ได้ทั้งคู่
ผลบวกของราก $= 6$

ตอบ 6""",
    ),
    dict(
        level=4,
        topic=r"ปริมาตรทรงสี่เหลี่ยมด้านขนาน (สมบัติ)",
        q=r"""ถ้า $\vec u \cdot (\vec v \times \vec w) = 4$ จงหาปริมาตรของทรงสี่เหลี่ยมด้านขนานที่มี $\vec u + \vec v$, $\vec v + \vec w$ และ $\vec w + \vec u$ เป็นสันประชิด""",
        answer=8,
        sol=r"""คิดในรูปดีเทอร์มิแนนต์ของสัมประสิทธิ์: เวกเตอร์ใหม่เขียนเป็นผลรวมเชิงเส้นของ $\vec u, \vec v, \vec w$ ด้วยเมทริกซ์สัมประสิทธิ์
$$\begin{vmatrix}1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1\end{vmatrix} = 1(1 - 0) - 1(0 - 1) + 0 = 2$$
ดังนั้น $(\vec u + \vec v) \cdot \left[(\vec v + \vec w) \times (\vec w + \vec u)\right] = 2 \cdot \vec u \cdot (\vec v \times \vec w) = 8$
(กระจายตรง ๆ ก็ได้: พจน์ที่มีเวกเตอร์ซ้ำเป็นศูนย์ เหลือ $\vec u \cdot (\vec v \times \vec w) + \vec v \cdot (\vec w \times \vec u) = 4 + 4$)
ปริมาตร $= 8$

ตอบ 8""",
    ),
]
