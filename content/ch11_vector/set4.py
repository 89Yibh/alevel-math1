# -*- coding: utf-8 -*-
SET = 4
QUESTIONS = [
    dict(
        level=4,
        topic=r"เวกเตอร์ในรูปเรขาคณิต (จุดตัด)",
        q=r"""$OABC$ เป็นรูปสี่เหลี่ยมด้านขนาน (เรียงจุดยอดตามลำดับ) ให้ $M$ เป็นจุดกึ่งกลางของด้าน $AB$ และ $OM$ ตัดเส้นทแยงมุม $AC$ ที่จุด $P$ อัตราส่วน $AP : PC$ เท่ากับข้อใด""",
        choices=[r"$1 : 1$", r"$1 : 3$", r"$1 : 2$", r"$2 : 3$", r"$2 : 1$"],
        answer=3,
        sol=r"""ให้ $\overrightarrow{OA} = \vec a$, $\overrightarrow{OC} = \vec c$ จะได้ $\overrightarrow{OB} = \vec a + \vec c$ และ $\overrightarrow{OM} = \vec a + \dfrac12\vec c$
$P$ อยู่บน $OM$: $\overrightarrow{OP} = s\left(\vec a + \dfrac12\vec c\right)$
$P$ อยู่บน $AC$: $\overrightarrow{OP} = \vec a + r(\vec c - \vec a) = (1 - r)\vec a + r\vec c$
$\vec a, \vec c$ ไม่ขนานกัน เทียบสัมประสิทธิ์: $s = 1 - r$ และ $\dfrac{s}{2} = r$ ได้ $r = \dfrac13$
ดังนั้น $\overrightarrow{AP} = \dfrac13\overrightarrow{AC}$ คือ $AP : PC = 1 : 2$

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ขนาดของเวกเตอร์จากผลคูณเชิงสเกลาร์",
        q=r"""ให้ $\vec a$, $\vec b$ เป็นเวกเตอร์หนึ่งหน่วย และ $|\vec a - \vec b| = \sqrt3$ ค่าของ $|\vec a + 2\vec b|$ เท่ากับข้อใด""",
        choices=[r"$\sqrt3$", r"$\sqrt7$", r"$1$", r"$3$", r"$\sqrt5$"],
        answer=1,
        sol=r"""$$|\vec a - \vec b|^2 = 1 - 2\vec a \cdot \vec b + 1 = 3 \Rightarrow \vec a \cdot \vec b = -\dfrac12$$
$$|\vec a + 2\vec b|^2 = |\vec a|^2 + 4\vec a \cdot \vec b + 4|\vec b|^2 = 1 - 2 + 4 = 3$$
$$|\vec a + 2\vec b| = \sqrt3$$
(มุมระหว่าง $\vec a$ กับ $\vec b$ คือ $120^\circ$; ตัวเลือก $\sqrt7$ ได้จากการใช้ $\vec a \cdot \vec b = +\tfrac12$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"มุมฉากในสามมิติ",
        q=r"""ให้ $A(2, 1, 3)$ และ $B(-1, 2, 1)$ จุด $C$ บนแกน $Z$ ที่ทำให้ $\angle ACB = 90^\circ$ มีได้หลายจุด ผลบวกของพิกัด $z$ ของจุด $C$ ทั้งหมดเท่ากับข้อใด""",
        choices=[r"$3$", r"$1$", r"$2$", r"$4$", r"$6$"],
        answer=4,
        sol=r"""ให้ $C(0, 0, z)$ มุมที่ $C$ เป็นมุมฉากเมื่อ $\overrightarrow{CA} \cdot \overrightarrow{CB} = 0$
$$\overrightarrow{CA} = \begin{bmatrix}2\\1\\3 - z\end{bmatrix}, \quad \overrightarrow{CB} = \begin{bmatrix}-1\\2\\1 - z\end{bmatrix}$$
$$-2 + 2 + (3 - z)(1 - z) = 0 \Rightarrow z^2 - 4z + 3 = 0 \Rightarrow z = 1 \text{ หรือ } 3$$
ผลบวก $= 4$
(ทั้งสองจุดใช้ได้จริง เพราะ $\overrightarrow{CA}, \overrightarrow{CB}$ ไม่เป็นเวกเตอร์ศูนย์)

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"วงกลมล้อมรอบสามเหลี่ยมมุมฉาก",
        q=r"""สามเหลี่ยมที่มีจุดยอด $O(0, 0, 0)$, $B(2, 2, 1)$ และ $C(1, -2, 2)$ มีรัศมีของวงกลมล้อมรอบเท่ากับข้อใด""",
        choices=[r"$3$", r"$\dfrac{3\sqrt2}{2}$", r"$3\sqrt2$", r"$\dfrac{3}{2}$", r"$\sqrt6$"],
        answer=2,
        sol=r"""$\overrightarrow{OB} \cdot \overrightarrow{OC} = 2 - 4 + 2 = 0$ สามเหลี่ยมจึงมีมุมฉากที่ $O$
สำหรับสามเหลี่ยมมุมฉาก ด้านตรงข้ามมุมฉากเป็นเส้นผ่านศูนย์กลางของวงกลมล้อมรอบ
$$BC = \sqrt{(1 - 2)^2 + (-2 - 2)^2 + (2 - 1)^2} = \sqrt{18} = 3\sqrt2$$
รัศมี $= \dfrac{3\sqrt2}{2}$
(ตรวจ: $|OB| = |OC| = 3$ และ $3^2 + 3^2 = 18$ ✓)

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"เวกเตอร์บนระนาบเดียวกัน",
        q=r"""ค่าจริง $t$ ที่ทำให้เวกเตอร์ $\begin{bmatrix}1\\t\\0\end{bmatrix}$, $\begin{bmatrix}0\\1\\t\end{bmatrix}$ และ $\begin{bmatrix}t\\0\\1\end{bmatrix}$ อยู่บนระนาบเดียวกันคือข้อใด""",
        choices=[r"$1$", r"$0$", r"$2$", r"$-2$", r"$-1$"],
        answer=5,
        sol=r"""อยู่บนระนาบเดียวกันก็ต่อเมื่อผลคูณเชิงสเกลาร์สามชั้น (ดีเทอร์มิแนนต์) เป็นศูนย์
$$\begin{vmatrix}1 & t & 0 \\ 0 & 1 & t \\ t & 0 & 1\end{vmatrix} = 1(1 - 0) - t(0 - t^2) + 0 = 1 + t^3 = 0$$
$t^3 = -1$ มีคำตอบจริงเพียงค่าเดียว $t = -1$
ตรวจ: $\begin{bmatrix}1\\-1\\0\end{bmatrix} + \begin{bmatrix}0\\1\\-1\end{bmatrix} = \begin{bmatrix}1\\0\\-1\end{bmatrix} = -\begin{bmatrix}-1\\0\\1\end{bmatrix}$ ✓ (เป็นผลรวมเชิงเส้นกัน)

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"เท้าของเส้นตั้งฉาก",
        q=r"""ให้ $\overrightarrow{OA} = \vec a$, $\overrightarrow{OB} = \vec b$ โดย $|\vec a| = 2$, $|\vec b| = 4$ และ $\vec a \cdot \vec b = 2$ ถ้า $P$ เป็นจุดบน $AB$ ที่ $OP$ ตั้งฉากกับ $AB$ แล้ว $AP : PB$ เท่ากับข้อใด""",
        choices=[r"$1 : 7$", r"$1 : 3$", r"$1 : 1$", r"$1 : 8$", r"$7 : 1$"],
        answer=1,
        sol=r"""ให้ $\overrightarrow{OP} = \vec a + t(\vec b - \vec a)$ เงื่อนไข $\overrightarrow{OP} \cdot (\vec b - \vec a) = 0$
$$\vec a \cdot (\vec b - \vec a) + t|\vec b - \vec a|^2 = 0$$
$\vec a \cdot \vec b - |\vec a|^2 = 2 - 4 = -2$ และ $|\vec b - \vec a|^2 = 16 - 4 + 4 = 16$
$$-2 + 16t = 0 \Rightarrow t = \dfrac18$$
ดังนั้น $AP = \dfrac18 AB$ และ $PB = \dfrac78 AB$ ได้ $AP : PB = 1 : 7$
<b>กับดัก:</b> ตอบ $1 : 8$ คือสับสนระหว่าง $t$ กับอัตราส่วน

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"หาเวกเตอร์หนึ่งหน่วยจากเงื่อนไข",
        q=r"""เวกเตอร์หนึ่งหน่วย $\vec u$ ที่ทำให้ $\vec u \cdot (\mathbf{i} + \mathbf{j}) = 1$ และ $\vec u \cdot (\mathbf{j} + \mathbf{k}) = 1$ และ $\vec u$ ไม่ขนานกับแกนใดเลย คือข้อใด""",
        choices=[r"$\mathbf{j}$", r"$\dfrac{1}{\sqrt3}(\mathbf{i} + \mathbf{j} + \mathbf{k})$", r"$\dfrac23\mathbf{i} + \dfrac13\mathbf{j} + \dfrac23\mathbf{k}$", r"$\dfrac13\mathbf{i} + \dfrac23\mathbf{j} + \dfrac13\mathbf{k}$", r"$\dfrac12\mathbf{i} + \dfrac12\mathbf{j} + \dfrac12\mathbf{k}$"],
        answer=3,
        sol=r"""ให้ $\vec u = x\mathbf{i} + y\mathbf{j} + z\mathbf{k}$
$$x + y = 1, \quad y + z = 1 \Rightarrow x = z = 1 - y$$
หนึ่งหน่วย: $2(1 - y)^2 + y^2 = 1 \Rightarrow 3y^2 - 4y + 1 = 0 \Rightarrow (3y - 1)(y - 1) = 0$
$y = 1$ ได้ $\vec u = \mathbf{j}$ (ขนานกับแกน $Y$ ตัดทิ้ง)
$y = \dfrac13$ ได้ $\vec u = \dfrac23\mathbf{i} + \dfrac13\mathbf{j} + \dfrac23\mathbf{k}$ ตรวจขนาด $\sqrt{\tfrac49 + \tfrac19 + \tfrac49} = 1$ ✓
(ตัวเลือก 4 สอดคล้องผลคูณเชิงสเกลาร์แต่ขนาดไม่เป็น 1)

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"เอกลักษณ์ของเวกเตอร์",
        q=r"""ให้ $\vec u, \vec v, \vec w$ เป็นเวกเตอร์ในสามมิติ พิจารณาข้อความต่อไปนี้
ก. $|\vec u + \vec v|^2 + |\vec u - \vec v|^2 = 2|\vec u|^2 + 2|\vec v|^2$
ข. $|\vec u \times \vec v|^2 = |\vec u|^2|\vec v|^2 - (\vec u \cdot \vec v)^2$
ค. ถ้า $\vec u \ne \vec 0$ และ $\vec u \cdot \vec v = \vec u \cdot \vec w$ แล้ว $\vec v = \vec w$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=4,
        sol=r"""<b>ก.</b> กระจาย: $(|\vec u|^2 + 2\vec u \cdot \vec v + |\vec v|^2) + (|\vec u|^2 - 2\vec u \cdot \vec v + |\vec v|^2) = 2|\vec u|^2 + 2|\vec v|^2$ (กฎสี่เหลี่ยมด้านขนาน) <b>ถูก</b>
<b>ข.</b> $|\vec u|^2|\vec v|^2\sin^2\theta = |\vec u|^2|\vec v|^2(1 - \cos^2\theta)$ <b>ถูก</b>
<b>ค.</b> เงื่อนไขหมายถึง $\vec u \cdot (\vec v - \vec w) = 0$ เพียงบอกว่า $\vec v - \vec w$ ตั้งฉากกับ $\vec u$ เช่น $\vec u = \mathbf{i}$, $\vec v = \mathbf{j}$, $\vec w = \mathbf{k}$ ได้ $0 = 0$ แต่ $\vec v \ne \vec w$ <b>ผิด</b> (ตัด $\vec u$ ทิ้งแบบหารจำนวนไม่ได้)

ตอบ ข้อ 4""",
    ),
    dict(
        level=5,
        topic=r"มุมระหว่างเวกเตอร์จากเงื่อนไขตั้งฉาก",
        q=r"""ให้ $\vec a, \vec b$ เป็นเวกเตอร์ที่ไม่เป็นเวกเตอร์ศูนย์ โดย $\vec a + \vec b$ ตั้งฉากกับ $\vec a$ และ $|\vec b| = \sqrt2|\vec a|$ มุมระหว่าง $\vec a$ กับ $\vec b$ มีขนาดเท่าใด""",
        choices=[r"$45^\circ$", r"$135^\circ$", r"$120^\circ$", r"$150^\circ$", r"$90^\circ$"],
        answer=2,
        sol=r"""$(\vec a + \vec b) \cdot \vec a = 0 \Rightarrow |\vec a|^2 + \vec a \cdot \vec b = 0 \Rightarrow \vec a \cdot \vec b = -|\vec a|^2$
$$\cos\theta = \dfrac{\vec a \cdot \vec b}{|\vec a||\vec b|} = \dfrac{-|\vec a|^2}{|\vec a| \cdot \sqrt2|\vec a|} = -\dfrac{1}{\sqrt2} \Rightarrow \theta = 135^\circ$$
(เชิงเรขาคณิต: สามเหลี่ยมที่มีด้าน $\vec a$, $\vec a + \vec b$ ตั้งฉากกันและด้านตรงข้ามมุมฉาก $|\vec b| = \sqrt2|\vec a|$ เป็นสามเหลี่ยมมุมฉากหน้าจั่ว มุมระหว่าง $\vec a$ กับ $\vec b$ จึงเป็น $180^\circ - 45^\circ$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"พื้นที่สามเหลี่ยมที่มีพารามิเตอร์",
        q=r"""ให้ $A(1, 0, 0)$, $B(0, 1, 0)$ และ $C(0, 0, t)$ เมื่อ $t \gt 0$ ถ้าพื้นที่ของสามเหลี่ยม $ABC$ เท่ากับ $\dfrac32$ ตารางหน่วย แล้ว $t$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\sqrt2$", r"$\sqrt5$", r"$4$", r"$2$"],
        answer=5,
        sol=r"""$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{bmatrix}-1\\1\\0\end{bmatrix} \times \begin{bmatrix}-1\\0\\t\end{bmatrix} = \begin{bmatrix}t\\t\\1\end{bmatrix}$$
พื้นที่ $= \dfrac12\sqrt{2t^2 + 1} = \dfrac32 \Rightarrow 2t^2 + 1 = 9 \Rightarrow t^2 = 4 \Rightarrow t = 2$
ตรวจ: $\overrightarrow{AB} \times \overrightarrow{AC} = (2, 2, 1)$ ขนาด 3 พื้นที่ $\dfrac32$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"ปริมาตรสูงสุดของทรงสี่เหลี่ยมด้านขนาน",
        q=r"""ให้ $|\vec u| = 1$, $|\vec v| = 2$, $|\vec w| = 3$ และ $\vec u \cdot \vec v = 1$ ค่ามากที่สุดของ $|\vec u \cdot (\vec v \times \vec w)|$ เท่ากับข้อใด""",
        choices=[r"$6$", r"$3$", r"$2\sqrt3$", r"$3\sqrt3$", r"$\sqrt3$"],
        answer=4,
        sol=r"""$|\vec u \cdot (\vec v \times \vec w)| = |\vec w \cdot (\vec u \times \vec v)| \le |\vec w||\vec u \times \vec v|$ (เท่ากันเมื่อ $\vec w$ ตั้งฉากกับทั้ง $\vec u$ และ $\vec v$)
$$|\vec u \times \vec v|^2 = |\vec u|^2|\vec v|^2 - (\vec u \cdot \vec v)^2 = 4 - 1 = 3 \Rightarrow |\vec u \times \vec v| = \sqrt3$$
ค่ามากที่สุด $= 3\sqrt3$
<b>กับดัก:</b> ตอบ $6 = 1 \cdot 2 \cdot 3$ ซึ่งต้องการให้ทั้งสามตั้งฉากกัน แต่ $\vec u \cdot \vec v = 1 \ne 0$

ตอบ ข้อ 4""",
    ),
    dict(
        level=5,
        topic=r"สมการเวกเตอร์ (ผลคูณเชิงเวกเตอร์)",
        q=r"""เวกเตอร์ $\vec x$ ที่สอดคล้องกับ $\vec x \times \begin{bmatrix}1\\1\\1\end{bmatrix} = \begin{bmatrix}1\\-1\\0\end{bmatrix}$ และ $\vec x \cdot \begin{bmatrix}1\\1\\1\end{bmatrix} = 3$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}4/3\\4/3\\1/3\end{bmatrix}$", r"$\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\begin{bmatrix}1/3\\4/3\\4/3\end{bmatrix}$", r"$\begin{bmatrix}2/3\\2/3\\5/3\end{bmatrix}$", r"$\begin{bmatrix}1\\2\\0\end{bmatrix}$"],
        answer=1,
        sol=r"""ให้ $\vec x = \begin{bmatrix}x\\y\\z\end{bmatrix}$
$$\vec x \times \begin{bmatrix}1\\1\\1\end{bmatrix} = \begin{bmatrix}y - z\\z - x\\x - y\end{bmatrix} = \begin{bmatrix}1\\-1\\0\end{bmatrix}$$
ได้ $y - z = 1$, $z - x = -1$, $x = y$ และจากเงื่อนไขที่สอง $x + y + z = 3$
แทน $y = x$, $z = x - 1$: $3x - 1 = 3 \Rightarrow x = \dfrac43$ จึง $\vec x = \begin{bmatrix}4/3\\4/3\\1/3\end{bmatrix}$
ตรวจตัวลวง: ตัวเลือก 4 ผลบวก 3 แต่ $x - y = 0$, $y - z = -1 \ne 1$ ✗; ตัวเลือก 5 ผลบวก 3 แต่ $x - y = -1 \ne 0$ ✗

ตอบ ข้อ 1""",
    ),
    dict(
        level=5,
        topic=r"ส่วนประกอบที่ตั้งฉาก",
        q=r"""เวกเตอร์ $\vec u$ มีขนาด 7 หน่วย และเวกเตอร์ภาพฉายของ $\vec u$ บน $\vec v = \begin{bmatrix}1\\2\\2\end{bmatrix}$ คือ $\begin{bmatrix}2\\4\\4\end{bmatrix}$ ขนาดของ $\vec u - \begin{bmatrix}2\\4\\4\end{bmatrix}$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\sqrt{43}$", r"$\sqrt{13}$", r"$13$", r"$\sqrt{85}$"],
        answer=3,
        sol=r"""$\vec u$ แยกเป็นภาพฉาย $\vec p = \begin{bmatrix}2\\4\\4\end{bmatrix}$ (ขนาด 6) บวกส่วนที่ตั้งฉาก $\vec q = \vec u - \vec p$ ซึ่ง $\vec q \perp \vec p$
จากพีทาโกรัส: $|\vec u|^2 = |\vec p|^2 + |\vec q|^2$
$$49 = 36 + |\vec q|^2 \Rightarrow |\vec q| = \sqrt{13}$$
<b>กับดัก:</b> ลบขนาดตรง ๆ $7 - 6 = 1$ ไม่ถูก เพราะเวกเตอร์สองส่วนตั้งฉากกัน ไม่ได้อยู่แนวเดียวกัน

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"ผลบวกเวกเตอร์เป็นศูนย์ (กรณีเส้นตรงเดียว)",
        q=r"""ให้ $\vec a + \vec b + \vec c = \vec 0$ โดย $|\vec a| = 1$, $|\vec b| = 2$ และ $|\vec c| = 3$ พิจารณาข้อความต่อไปนี้
ก. $\vec a \cdot \vec b + \vec b \cdot \vec c + \vec c \cdot \vec a = -7$
ข. $\vec a \times \vec b = \vec 0$
ค. $\vec a \cdot \vec c = 3$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=2,
        sol=r"""<b>ก.</b> $0 = |\vec a + \vec b + \vec c|^2 = 1 + 4 + 9 + 2S \Rightarrow S = -7$ <b>ถูก</b>
<b>ข.</b> $|\vec a + \vec b| = |\vec c| = 3 = |\vec a| + |\vec b|$ ซึ่งเกิดได้เมื่อ $\vec a$ และ $\vec b$ มีทิศเดียวกันเท่านั้น จึงขนานกันและ $\vec a \times \vec b = \vec 0$ <b>ถูก</b>
<b>ค.</b> $\vec c = -(\vec a + \vec b)$ มีทิศตรงข้ามกับ $\vec a$ จึง $\vec a \cdot \vec c = |\vec a||\vec c|\cos 180^\circ = -3$ <b>ผิด</b>
(ตรวจ ก. อีกทาง: $\vec a \cdot \vec b = 2$, $\vec b \cdot \vec c = -6$, $\vec c \cdot \vec a = -3$ รวม $-7$ ✓)

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"พื้นที่สามเหลี่ยมจากเวกเตอร์ที่กำหนดมุม",
        q=r"""ให้ $|\vec a| = 3$, $|\vec b| = 2$ และมุมระหว่าง $\vec a$ กับ $\vec b$ เท่ากับ $60^\circ$ พื้นที่ของสามเหลี่ยมที่มีด้านประชิดเป็น $\vec a + 2\vec b$ และ $\vec a - \vec b$ เท่ากับข้อใด""",
        choices=[r"$3\sqrt3$", r"$\dfrac{3\sqrt3}{2}$", r"$9\sqrt3$", r"$\dfrac{\sqrt3}{2}$", r"$\dfrac{9\sqrt3}{2}$"],
        answer=5,
        sol=r"""$$(\vec a + 2\vec b) \times (\vec a - \vec b) = -\vec a \times \vec b + 2\vec b \times \vec a = -3(\vec a \times \vec b)$$
$|\vec a \times \vec b| = 3 \cdot 2 \cdot \sin 60^\circ = 3\sqrt3$
$$\text{พื้นที่} = \dfrac12 \cdot 3 \cdot 3\sqrt3 = \dfrac{9\sqrt3}{2}$$
(ตรวจเร็วด้วยดีเทอร์มิแนนต์ของสัมประสิทธิ์ $\begin{vmatrix}1 & 2\\1 & -1\end{vmatrix} = -3$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"มุมในกล่องสี่เหลี่ยมมุมฉาก",
        q=r"""กล่องสี่เหลี่ยมมุมฉากมีจุดยอดที่จุดกำเนิด และขอบอยู่บนแกน $X, Y, Z$ ทางบวกยาว 2, 2 และ 1 หน่วยตามลำดับ ถ้า $\theta$ เป็นมุมระหว่างเส้นทแยงมุมภายในจาก $(0, 0, 0)$ ไป $(2, 2, 1)$ กับเส้นทแยงมุมของหน้าฐานจาก $(0, 0, 0)$ ไป $(2, 2, 0)$ แล้ว $\cos\theta$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{2}{3}$", r"$\dfrac{1}{3}$", r"$\dfrac{2\sqrt2}{3}$", r"$\dfrac{\sqrt2}{3}$", r"$\dfrac{8}{9}$"],
        answer=3,
        sol=r"""$$\cos\theta = \dfrac{(2, 2, 1) \cdot (2, 2, 0)}{|(2, 2, 1)||(2, 2, 0)|} = \dfrac{4 + 4 + 0}{3 \cdot 2\sqrt2} = \dfrac{8}{6\sqrt2} = \dfrac{4}{3\sqrt2} = \dfrac{2\sqrt2}{3}$$
ตรวจด้วยสามเหลี่ยมมุมฉาก: ความสูง 1 เส้นทแยงฐาน $2\sqrt2$ เส้นทแยงภายใน 3 ได้ $\cos\theta = \dfrac{2\sqrt2}{3}$ ✓

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"ส่วนสูงของสามเหลี่ยมด้วยเวกเตอร์",
        q=r"""ให้ $\overrightarrow{OA} = \vec a$, $\overrightarrow{OB} = \vec b$ โดย $|\vec a| = 2$, $|\vec b| = 3$ และ $\vec a \cdot \vec b = 3$ ความยาวของส่วนสูงที่ลากจาก $O$ ตั้งฉากกับ $AB$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{3\sqrt{21}}{7}$", r"$\dfrac{3\sqrt3}{2}$", r"$\sqrt7$", r"$\dfrac{3\sqrt7}{7}$", r"$\sqrt3$"],
        answer=1,
        sol=r"""<b>พื้นที่สามเหลี่ยม $OAB$:</b> $|\vec a \times \vec b| = \sqrt{|\vec a|^2|\vec b|^2 - (\vec a \cdot \vec b)^2} = \sqrt{36 - 9} = 3\sqrt3$ พื้นที่ $= \dfrac{3\sqrt3}{2}$
<b>ความยาว $AB$:</b> $|\vec b - \vec a|^2 = 9 - 6 + 4 = 7 \Rightarrow AB = \sqrt7$
ส่วนสูง: $h = \dfrac{2 \times \text{พื้นที่}}{AB} = \dfrac{3\sqrt3}{\sqrt7} = \dfrac{3\sqrt{21}}{7}$
(ตัวเลือก 2 คือพื้นที่ ไม่ใช่ส่วนสูง)

ตอบ ข้อ 1""",
    ),
    dict(
        level=5,
        topic=r"สมบัติผลคูณเชิงสเกลาร์สามชั้น",
        q=r"""ให้ $\vec u, \vec v, \vec w$ เป็นเวกเตอร์ใด ๆ ที่ไม่เป็นเวกเตอร์ศูนย์ พิจารณาข้อความต่อไปนี้
ก. $\vec u \cdot (\vec v \times \vec w) = (\vec u \times \vec v) \cdot \vec w$
ข. $\vec u \cdot (\vec v \times \vec w) = \vec v \cdot (\vec u \times \vec w)$
ค. ถ้า $\vec u \cdot (\vec v \times \vec w) = 0$ แล้วต้องมีเวกเตอร์อย่างน้อยสองเวกเตอร์ที่ขนานกัน
ข้อใดถูกต้อง""",
        choices=[r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=4,
        sol=r"""<b>ก.</b> ทั้งสองข้างเท่ากับดีเทอร์มิแนนต์ $\det[\vec u\ \vec v\ \vec w]$ (สลับ $\cdot$ กับ $\times$ ได้) <b>ถูก</b>
<b>ข.</b> $\vec v \cdot (\vec u \times \vec w) = \det[\vec v\ \vec u\ \vec w] = -\det[\vec u\ \vec v\ \vec w]$ (สลับสองแถว) จึงเท่ากันเฉพาะเมื่อเป็นศูนย์ ไม่จริงทั่วไป เช่น $\mathbf{i}, \mathbf{j}, \mathbf{k}$ ได้ $1$ กับ $-1$ <b>ผิด</b>
<b>ค.</b> ผลคูณสามชั้นเป็นศูนย์หมายถึงสามเวกเตอร์อยู่บนระนาบเดียวกัน ไม่จำเป็นต้องขนาน เช่น $\mathbf{i}, \mathbf{j}, \mathbf{i} + \mathbf{j}$ ไม่มีคู่ใดขนานกัน <b>ผิด</b>

ตอบ ข้อ 4""",
    ),
    dict(
        level=5,
        topic=r"ค่าต่ำสุดของขนาดเวกเตอร์",
        q=r"""ให้ $|\vec a| = 4$, $|\vec b| = 2$ และ $\vec a \cdot \vec b = 4$ ค่าน้อยที่สุดของ $|\vec a - t\vec b|$ เมื่อ $t$ เป็นจำนวนจริง เท่ากับข้อใด""",
        choices=[r"$2$", r"$2\sqrt3$", r"$12$", r"$4$", r"$\sqrt{10}$"],
        answer=2,
        sol=r"""$$|\vec a - t\vec b|^2 = |\vec a|^2 - 2t\,\vec a \cdot \vec b + t^2|\vec b|^2 = 16 - 8t + 4t^2 = 4(t - 1)^2 + 12$$
ค่าน้อยที่สุดเมื่อ $t = 1$ ได้ $12$ จึงค่าน้อยที่สุดของขนาด $= 2\sqrt3$
<b>เชิงเรขาคณิต:</b> คือระยะจากปลาย $\vec a$ ถึงเส้นตรงในทิศ $\vec b$ $= |\vec a|\sin\theta$ โดย $\cos\theta = \dfrac{4}{8} = \dfrac12$ ได้ $4 \cdot \dfrac{\sqrt3}{2} = 2\sqrt3$ ✓

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"มุมระหว่างเวกเตอร์หนึ่งหน่วย",
        q=r"""ให้ $\vec a$ และ $\vec b$ เป็นเวกเตอร์หนึ่งหน่วย โดย $\vec a + 2\vec b$ ตั้งฉากกับ $5\vec a - 4\vec b$ มุมระหว่าง $\vec a$ และ $\vec b$ เท่ากับข้อใด""",
        choices=[r"$30^\circ$", r"$45^\circ$", r"$90^\circ$", r"$120^\circ$", r"$60^\circ$"],
        answer=5,
        sol=r"""$$(\vec a + 2\vec b) \cdot (5\vec a - 4\vec b) = 5|\vec a|^2 - 4\vec a \cdot \vec b + 10\vec a \cdot \vec b - 8|\vec b|^2 = 0$$
$$5 + 6\vec a \cdot \vec b - 8 = 0 \Rightarrow \vec a \cdot \vec b = \dfrac12$$
เวกเตอร์หนึ่งหน่วย: $\cos\theta = \vec a \cdot \vec b = \dfrac12 \Rightarrow \theta = 60^\circ$

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"สมบัติของเวกเตอร์ชุดหนึ่ง",
        q=r"""ให้ $\vec u = \mathbf{i} + \mathbf{j}$, $\vec v = \mathbf{j} + \mathbf{k}$ และ $\vec w = \mathbf{k} + \mathbf{i}$ พิจารณาข้อความต่อไปนี้
ก. $\vec u, \vec v, \vec w$ ไม่อยู่บนระนาบเดียวกัน
ข. $\vec u \times \vec v = \mathbf{i} - \mathbf{j} + \mathbf{k}$
ค. มุมระหว่างเวกเตอร์คู่ใด ๆ ในสามเวกเตอร์นี้เท่ากับ $60^\circ$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=5,
        sol=r"""<b>ก.</b> $\begin{vmatrix}1 & 1 & 0\\0 & 1 & 1\\1 & 0 & 1\end{vmatrix} = 1(1) - 1(0 - 1) + 0 = 2 \ne 0$ จึงไม่อยู่บนระนาบเดียวกัน <b>ถูก</b>
<b>ข.</b> $\begin{bmatrix}1\\1\\0\end{bmatrix} \times \begin{bmatrix}0\\1\\1\end{bmatrix} = \begin{bmatrix}1 - 0\\0 - 1\\1 - 0\end{bmatrix} = \begin{bmatrix}1\\-1\\1\end{bmatrix}$ <b>ถูก</b>
<b>ค.</b> ทุกคู่มีผลคูณเชิงสเกลาร์ $= 1$ และทุกเวกเตอร์ยาว $\sqrt2$ จึง $\cos\theta = \dfrac{1}{2}$ ได้ $60^\circ$ <b>ถูก</b>

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"ภาพฉายบนเวกเตอร์ที่มีมุมแสดงทิศทางเท่ากัน",
        q=r"""ให้ $\vec e$ เป็นเวกเตอร์หนึ่งหน่วยที่ทำมุมแหลมขนาดเท่ากันกับแกน $X$, $Y$ และ $Z$ ทางบวก ความยาวของภาพฉายของ $\vec u = \begin{bmatrix}2\\3\\6\end{bmatrix}$ บน $\vec e$ เท่ากับข้อใด""",
        choices=[r"$11$", r"$\dfrac{11}{3}$", r"$\dfrac{11\sqrt3}{3}$", r"$7$", r"$\dfrac{11}{7}$"],
        answer=3,
        sol=r"""มุมแสดงทิศทางเท่ากัน: $3\cos^2\alpha = 1 \Rightarrow \cos\alpha = \dfrac{1}{\sqrt3}$ (มุมแหลม) จึง $\vec e = \dfrac{1}{\sqrt3}\begin{bmatrix}1\\1\\1\end{bmatrix}$
ความยาวภาพฉาย $= |\vec u \cdot \vec e| = \dfrac{2 + 3 + 6}{\sqrt3} = \dfrac{11}{\sqrt3} = \dfrac{11\sqrt3}{3}$
(ตัวเลือก $\dfrac{11}{3}$ เกิดจากหารด้วย $|\begin{bmatrix}1\\1\\1\end{bmatrix}|^2$ ซึ่งเป็นสัมประสิทธิ์ของเวกเตอร์ภาพฉาย ไม่ใช่ความยาว)

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"ขนาดต่ำสุดจากสมการผลคูณเชิงเวกเตอร์",
        q=r"""ให้ $\vec u = \begin{bmatrix}2\\1\\-2\end{bmatrix}$ และ $\vec v$ เป็นเวกเตอร์ที่ทำให้ $\vec u \times \vec v = \begin{bmatrix}3\\0\\3\end{bmatrix}$ ค่าน้อยที่สุดที่เป็นไปได้ของ $|\vec v|$ เท่ากับข้อใด""",
        choices=[r"$3\sqrt2$", r"$\sqrt2$", r"$1$", r"$\dfrac{\sqrt2}{3}$", r"$2$"],
        answer=2,
        sol=r"""ก่อนอื่น $\vec u \cdot \begin{bmatrix}3\\0\\3\end{bmatrix} = 6 - 6 = 0$ จึงมี $\vec v$ ที่สอดคล้องได้จริง
$|\vec u \times \vec v| = |\vec u||\vec v|\sin\theta$ โดย $|\vec u| = 3$ และ $|\vec u \times \vec v| = 3\sqrt2$
$$|\vec v| = \dfrac{3\sqrt2}{3\sin\theta} = \dfrac{\sqrt2}{\sin\theta} \ge \sqrt2$$
ค่าน้อยสุด $\sqrt2$ เมื่อ $\sin\theta = 1$ คือ $\vec v \perp \vec u$ (การบวก $t\vec u$ เข้าไปใน $\vec v$ ไม่เปลี่ยน $\vec u \times \vec v$ แต่ทำให้ $|\vec v|$ มากขึ้น)
ตัวอย่างที่ได้ค่าน้อยสุด: $\vec v = \begin{bmatrix}-1/3\\4/3\\1/3\end{bmatrix}$ ตั้งฉากกับ $\vec u$ และให้ $\vec u \times \vec v = \begin{bmatrix}3\\0\\3\end{bmatrix}$ และ $|\vec v| = \sqrt{\tfrac{18}{9}} = \sqrt2$ ✓

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"ระยะจากจุดกำเนิดถึงเส้นตรง",
        q=r"""ระยะทางที่สั้นที่สุดจากจุดกำเนิดไปยังเส้นตรงที่ผ่านจุด $A(1, 1, 1)$ และ $B(3, 3, 2)$ เท่ากับข้อใด""",
        choices=[r"$\sqrt3$", r"$\dfrac{\sqrt2}{9}$", r"$\dfrac{5}{3}$", r"$\dfrac{\sqrt2}{3}$", r"$\dfrac{2}{3}$"],
        answer=4,
        sol=r"""ให้ $P$ บนเส้นตรง: $\overrightarrow{OP} = \overrightarrow{OA} + t\overrightarrow{AB}$ โดย $\overrightarrow{AB} = \begin{bmatrix}2\\2\\1\end{bmatrix}$
ระยะสั้นที่สุดเมื่อ $\overrightarrow{OP} \perp \overrightarrow{AB}$:
$$\overrightarrow{OA} \cdot \overrightarrow{AB} + t|\overrightarrow{AB}|^2 = 0 \Rightarrow 5 + 9t = 0 \Rightarrow t = -\dfrac59$$
$$\overrightarrow{OP} = \begin{bmatrix}1\\1\\1\end{bmatrix} - \dfrac59\begin{bmatrix}2\\2\\1\end{bmatrix} = \begin{bmatrix}-1/9\\-1/9\\4/9\end{bmatrix}, \quad |\overrightarrow{OP}| = \dfrac{\sqrt{1 + 1 + 16}}{9} = \dfrac{\sqrt{18}}{9} = \dfrac{\sqrt2}{3}$$
ตรวจ: $|\overrightarrow{OA} \times \overrightarrow{AB}| / |\overrightarrow{AB}| = |(-1, 1, 0)|/3 = \dfrac{\sqrt2}{3}$ ✓

ตอบ ข้อ 4""",
    ),
    dict(
        level=5,
        topic=r"ปริมาตรทรงสี่หน้าปรกติ",
        q=r"""ให้ $\vec a, \vec b, \vec c$ มีขนาด 2 หน่วยเท่ากัน และทำมุมกัน $60^\circ$ ทุกคู่ ปริมาตรของทรงสี่หน้าที่มีสันประชิดเป็น $\vec a, \vec b, \vec c$ (วางหางที่จุดเดียวกัน) เท่ากับข้อใด""",
        choices=[r"$\dfrac{2\sqrt2}{3}$", r"$4\sqrt2$", r"$\dfrac{4}{3}$", r"$\dfrac{\sqrt2}{3}$", r"$\dfrac{8}{6}$"],
        answer=1,
        sol=r"""$|\vec a - \vec b|^2 = 4 - 2(2)(2)\cos 60^\circ + 4 = 4$ จึงระยะระหว่างปลายเวกเตอร์ทุกคู่ยาว 2 เช่นกัน
ทรงสี่หน้านี้มีขอบทั้งหกยาว 2 เป็น<b>ทรงสี่หน้าปรกติ</b> ปริมาตร $= \dfrac{s^3\sqrt2}{12} = \dfrac{8\sqrt2}{12} = \dfrac{2\sqrt2}{3}$
<b>ตรวจด้วยพิกัด:</b> $\vec a = (2, 0, 0)$, $\vec b = (1, \sqrt3, 0)$, $\vec c = \left(1, \tfrac{1}{\sqrt3}, \tfrac{2\sqrt2}{\sqrt3}\right)$ (ตรวจได้ว่าขนาด 2 และดอตกันได้ 2 ทุกคู่)
ดีเทอร์มิแนนต์ $= 2 \cdot \sqrt3 \cdot \dfrac{2\sqrt2}{\sqrt3} = 4\sqrt2$ ปริมาตรทรงสี่หน้า $= \dfrac{4\sqrt2}{6} = \dfrac{2\sqrt2}{3}$ ✓
(ตัวเลือก $4\sqrt2$ คือปริมาตรทรงสี่เหลี่ยมด้านขนาน)

ตอบ ข้อ 1""",
    ),
    # ---------- เติมคำตอบ ----------
    dict(
        level=4,
        topic=r"มุมแสดงทิศทาง",
        q=r"""ถ้า $\alpha, \beta, \gamma$ เป็นมุมแสดงทิศทางของเวกเตอร์ $\vec v \ne \vec 0$ จงหาค่าของ $\sin^2\alpha + \sin^2\beta + \sin^2\gamma$""",
        answer=2,
        sol=r"""โคไซน์แสดงทิศทางสอดคล้อง $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$
เพราะ $\cos^2\theta = \dfrac{v_i^2}{|\vec v|^2}$ ผลบวกจึงเป็น $\dfrac{v_1^2 + v_2^2 + v_3^2}{|\vec v|^2} = 1$
$$\sin^2\alpha + \sin^2\beta + \sin^2\gamma = 3 - (\cos^2\alpha + \cos^2\beta + \cos^2\gamma) = 3 - 1 = 2$$

ตอบ 2""",
    ),
    dict(
        level=4,
        topic=r"เวกเตอร์ตั้งฉาก (สมบัติ)",
        q=r"""ให้ $|\vec a| = 4$ และ $|\vec b| = 2$ จงหาค่า $\lambda \gt 0$ ที่ทำให้ $\vec a + \lambda\vec b$ ตั้งฉากกับ $\vec a - \lambda\vec b$""",
        answer=2,
        sol=r"""$$(\vec a + \lambda\vec b) \cdot (\vec a - \lambda\vec b) = |\vec a|^2 - \lambda^2|\vec b|^2 = 0$$
(พจน์ $\lambda\,\vec a \cdot \vec b$ หักล้างกัน ไม่ต้องรู้มุม)
$$16 - 4\lambda^2 = 0 \Rightarrow \lambda^2 = 4 \Rightarrow \lambda = 2$$
(เชิงเรขาคณิต: เส้นทแยงมุมของสี่เหลี่ยมด้านขนานตั้งฉากกันเมื่อด้านยาวเท่ากัน คือ $|\vec a| = |\lambda\vec b|$)

ตอบ 2""",
    ),
    dict(
        level=5,
        topic=r"ความสัมพันธ์ของผลคูณสองแบบ",
        q=r"""ให้ $|\vec v| = 2$, $\vec u \cdot \vec v = 3$ และ $|\vec u \times \vec v| = 4$ จงหา $|\vec u|$""",
        answer=2.5,
        sol=r"""ใช้เอกลักษณ์ $|\vec u|^2|\vec v|^2 = (\vec u \cdot \vec v)^2 + |\vec u \times \vec v|^2$
$$4|\vec u|^2 = 9 + 16 = 25 \Rightarrow |\vec u|^2 = \dfrac{25}{4} \Rightarrow |\vec u| = \dfrac52 = 2.5$$
(มาจาก $\cos^2\theta + \sin^2\theta = 1$)

ตอบ 2.5""",
    ),
    dict(
        level=5,
        topic=r"ปริมาตรทรงสี่หน้าที่มีพารามิเตอร์",
        q=r"""ให้ $A(0, 1, 0)$, $B(0, 0, 1)$, $C(1, 1, 1)$ และ $D(d, 0, 0)$ เมื่อ $d \gt 0$ ถ้าทรงสี่หน้า $ABCD$ มีปริมาตร 1 ลูกบาศก์หน่วย จงหาค่า $d$""",
        answer=5,
        sol=r"""$\overrightarrow{AB} = \begin{bmatrix}0\\-1\\1\end{bmatrix}$, $\overrightarrow{AC} = \begin{bmatrix}1\\0\\1\end{bmatrix}$, $\overrightarrow{AD} = \begin{bmatrix}d\\-1\\0\end{bmatrix}$
$$\begin{vmatrix}0 & -1 & 1 \\ 1 & 0 & 1 \\ d & -1 & 0\end{vmatrix} = 0 - (-1)(0 - d) + 1(-1 - 0) = -d - 1$$
ปริมาตร $= \dfrac{|d + 1|}{6} = 1 \Rightarrow d + 1 = \pm 6 \Rightarrow d = 5$ หรือ $d = -7$
เงื่อนไข $d \gt 0$ จึงได้ $d = 5$

ตอบ 5""",
    ),
    dict(
        level=5,
        topic=r"ขนาดของผลบวกเวกเตอร์หนึ่งหน่วย",
        q=r"""ให้ $\vec a, \vec b, \vec c$ เป็นเวกเตอร์หนึ่งหน่วย ที่ $\vec a \cdot \vec b = \vec b \cdot \vec c = \vec c \cdot \vec a = \dfrac12$ จงหาค่าของ $|\vec a + \vec b + \vec c|^2$""",
        answer=6,
        sol=r"""$$|\vec a + \vec b + \vec c|^2 = |\vec a|^2 + |\vec b|^2 + |\vec c|^2 + 2(\vec a \cdot \vec b + \vec b \cdot \vec c + \vec c \cdot \vec a)$$
$$= 3 + 2\left(\dfrac32\right) = 6$$
(เวกเตอร์ทั้งสามทำมุมกัน $60^\circ$ ทุกคู่ ปลายของมันกับจุดเริ่มต้นเป็นทรงสี่หน้าปรกติขอบยาว 1)

ตอบ 6""",
    ),
]
