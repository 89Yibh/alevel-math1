# -*- coding: utf-8 -*-
SET = 2
QUESTIONS = [
    dict(
        level=2,
        topic=r"มุมแสดงทิศทาง",
        q=r"""เวกเตอร์ $\vec v$ ทำมุม $60^\circ$ กับแกน $X$ ทางบวก และทำมุม $45^\circ$ กับแกน $Y$ ทางบวก มุมที่ $\vec v$ ทำกับแกน $Z$ ทางบวกเป็นไปได้ตามข้อใด""",
        choices=[r"$60^\circ$ เท่านั้น", r"$90^\circ$", r"$60^\circ$ หรือ $120^\circ$", r"$45^\circ$ หรือ $135^\circ$", r"$75^\circ$"],
        answer=3,
        sol=r"""มุมแสดงทิศทาง $\alpha, \beta, \gamma$ สอดคล้องกับ $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$
$$\cos^2 60^\circ + \cos^2 45^\circ + \cos^2\gamma = 1 \Rightarrow \dfrac14 + \dfrac12 + \cos^2\gamma = 1 \Rightarrow \cos^2\gamma = \dfrac14$$
$\cos\gamma = \pm\dfrac12$ และมุมแสดงทิศทางอยู่ในช่วง $[0^\circ, 180^\circ]$ จึงได้ $\gamma = 60^\circ$ หรือ $120^\circ$
<b>กับดัก:</b> คิดว่ามุมสามมุมรวมกันได้ $180^\circ$ แล้วตอบ $75^\circ$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"การเท่ากันของเวกเตอร์",
        q=r"""ถ้า $\begin{bmatrix}a + b\\2a - b\\c\end{bmatrix} = \begin{bmatrix}5\\4\\a\end{bmatrix}$ แล้ว $a + b + c$ เท่ากับข้อใด""",
        choices=[r"$8$", r"$6$", r"$10$", r"$7$", r"$9$"],
        answer=1,
        sol=r"""เวกเตอร์เท่ากันก็ต่อเมื่อส่วนประกอบที่ตรงกันเท่ากันทุกตัว
$$a + b = 5, \quad 2a - b = 4, \quad c = a$$
บวกสองสมการแรก: $3a = 9 \Rightarrow a = 3$ จึง $b = 2$ และ $c = 3$
$$a + b + c = 3 + 2 + 3 = 8$$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"การรวมเชิงเส้นของเวกเตอร์",
        q=r"""ถ้า $\begin{bmatrix}3\\-1\\4\end{bmatrix} = a\begin{bmatrix}1\\1\\0\end{bmatrix} + b\begin{bmatrix}0\\1\\1\end{bmatrix} + c\begin{bmatrix}1\\0\\1\end{bmatrix}$ แล้ว $a + 2b + 3c$ เท่ากับข้อใด""",
        choices=[r"$3$", r"$7$", r"$9$", r"$13$", r"$11$"],
        answer=5,
        sol=r"""เทียบส่วนประกอบ:
$$a + c = 3, \quad a + b = -1, \quad b + c = 4$$
บวกทั้งสามสมการ: $2(a + b + c) = 6 \Rightarrow a + b + c = 3$
จึงได้ $c = 3 - (a + b) = 4$, $a = 3 - (b + c) = -1$, $b = 3 - (a + c) = 0$
$$a + 2b + 3c = -1 + 0 + 12 = 11$$
ตรวจ: $-1\begin{bmatrix}1\\1\\0\end{bmatrix} + 4\begin{bmatrix}1\\0\\1\end{bmatrix} = \begin{bmatrix}3\\-1\\4\end{bmatrix}$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์ภาพฉาย",
        q=r"""เวกเตอร์ภาพฉายของ $\vec u = \begin{bmatrix}3\\-1\\2\end{bmatrix}$ บน $\vec w = \begin{bmatrix}1\\1\\1\end{bmatrix}$ คือข้อใด""",
        choices=[r"$\dfrac{4}{\sqrt3}\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\dfrac{4}{3}\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\dfrac{4}{9}\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\dfrac{4}{14}\begin{bmatrix}3\\-1\\2\end{bmatrix}$", r"$\begin{bmatrix}1\\1\\1\end{bmatrix}$"],
        answer=2,
        sol=r"""เวกเตอร์ภาพฉายของ $\vec u$ บน $\vec w$ คือ $\text{proj}_{\vec w}\vec u = \dfrac{\vec u \cdot \vec w}{|\vec w|^2}\vec w$
$$\vec u \cdot \vec w = 3 - 1 + 2 = 4, \qquad |\vec w|^2 = 3$$
$$\text{proj}_{\vec w}\vec u = \dfrac43\begin{bmatrix}1\\1\\1\end{bmatrix}$$
<b>กับดัก:</b> หารด้วย $|\vec w|$ แทน $|\vec w|^2$ ได้ตัวเลือก 1 หรือฉายผิดทิศ (ใช้ $|\vec u|^2$ และคูณ $\vec u$) ได้ตัวเลือก 4

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"จุดที่อยู่บนเส้นตรงเดียวกัน",
        q=r"""ถ้าจุด $A(1, 2, 3)$, $B(3, 5, 4)$ และ $C(7, k, 6)$ อยู่บนเส้นตรงเดียวกัน แล้ว $k$ เท่ากับข้อใด""",
        choices=[r"$8$", r"$9$", r"$13$", r"$11$", r"$14$"],
        answer=4,
        sol=r"""สามจุดอยู่บนเส้นตรงเดียวกันเมื่อ $\overrightarrow{AC}$ ขนานกับ $\overrightarrow{AB}$
$$\overrightarrow{AB} = \begin{bmatrix}2\\3\\1\end{bmatrix}, \qquad \overrightarrow{AC} = \begin{bmatrix}6\\k - 2\\3\end{bmatrix}$$
จากส่วนประกอบที่ 1 และ 3 จะได้ $\overrightarrow{AC} = 3\overrightarrow{AB}$ จึงต้อง $k - 2 = 3(3) = 9 \Rightarrow k = 11$

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"มุมในสามเหลี่ยม",
        q=r"""สามเหลี่ยม $ABC$ มี $A(0, 0, 0)$, $B(1, 2, 2)$ และ $C(2, -2, 1)$ มุม $BAC$ มีขนาดเท่าใด""",
        choices=[r"$60^\circ$", r"$45^\circ$", r"$90^\circ$", r"$120^\circ$", r"$30^\circ$"],
        answer=3,
        sol=r"""มุม $BAC$ คือมุมระหว่าง $\overrightarrow{AB} = \begin{bmatrix}1\\2\\2\end{bmatrix}$ และ $\overrightarrow{AC} = \begin{bmatrix}2\\-2\\1\end{bmatrix}$
$$\overrightarrow{AB} \cdot \overrightarrow{AC} = 2 - 4 + 2 = 0$$
ผลคูณเชิงสเกลาร์เป็นศูนย์ เวกเตอร์ทั้งสองจึงตั้งฉากกัน มุม $BAC = 90^\circ$
(สามเหลี่ยมนี้เป็นสามเหลี่ยมมุมฉากหน้าจั่ว เพราะ $|\overrightarrow{AB}| = |\overrightarrow{AC}| = 3$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ขนาดของผลรวมเชิงเส้น",
        q=r"""ถ้า $|\vec u| = 2$, $|\vec v| = 3$ และมุมระหว่าง $\vec u$ กับ $\vec v$ เท่ากับ $60^\circ$ แล้ว $|2\vec u - \vec v|$ เท่ากับข้อใด""",
        choices=[r"$\sqrt{13}$", r"$\sqrt{37}$", r"$\sqrt7$", r"$1$", r"$5$"],
        answer=1,
        sol=r"""$\vec u \cdot \vec v = |\vec u||\vec v|\cos 60^\circ = 2 \cdot 3 \cdot \dfrac12 = 3$
$$|2\vec u - \vec v|^2 = 4|\vec u|^2 - 4\vec u \cdot \vec v + |\vec v|^2 = 4(4) - 4(3) + 9 = 13$$
ดังนั้น $|2\vec u - \vec v| = \sqrt{13}$
<b>กับดัก:</b> $\sqrt{37}$ คือ $|2\vec u + \vec v|$ (เครื่องหมายกลางผิด)

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"ผลคูณเชิงเวกเตอร์",
        q=r"""$(2\mathbf{i} - \mathbf{j}) \times (\mathbf{i} + 3\mathbf{k})$ เท่ากับข้อใด""",
        choices=[r"$3\mathbf{i} + 6\mathbf{j} - \mathbf{k}$", r"$-3\mathbf{i} + 6\mathbf{j} + \mathbf{k}$", r"$2\mathbf{i}$", r"$-3\mathbf{i} - 6\mathbf{j} - \mathbf{k}$", r"$-3\mathbf{i} - 6\mathbf{j} + \mathbf{k}$"],
        answer=5,
        sol=r"""ใช้ดีเทอร์มิแนนต์กับ $\begin{bmatrix}2\\-1\\0\end{bmatrix}$ และ $\begin{bmatrix}1\\0\\3\end{bmatrix}$
$$\begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ 2 & -1 & 0 \\ 1 & 0 & 3\end{vmatrix} = \mathbf{i}(-3 - 0) - \mathbf{j}(6 - 0) + \mathbf{k}(0 + 1) = -3\mathbf{i} - 6\mathbf{j} + \mathbf{k}$$
หรือกระจายด้วย $\mathbf{i} \times \mathbf{i} = \vec 0$, $\mathbf{i} \times \mathbf{k} = -\mathbf{j}$, $\mathbf{j} \times \mathbf{i} = -\mathbf{k}$, $\mathbf{j} \times \mathbf{k} = \mathbf{i}$:
$2(\mathbf{i} \times \mathbf{i}) + 6(\mathbf{i} \times \mathbf{k}) - (\mathbf{j} \times \mathbf{i}) - 3(\mathbf{j} \times \mathbf{k}) = -6\mathbf{j} + \mathbf{k} - 3\mathbf{i}$ ✓

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์หนึ่งหน่วยที่ตั้งฉาก",
        q=r"""เวกเตอร์หนึ่งหน่วยที่ตั้งฉากกับทั้ง $\begin{bmatrix}1\\0\\1\end{bmatrix}$ และ $\begin{bmatrix}0\\1\\1\end{bmatrix}$ คือข้อใด""",
        choices=[r"$\dfrac13\begin{bmatrix}-1\\-1\\1\end{bmatrix}$", r"$\dfrac{1}{\sqrt2}\begin{bmatrix}1\\-1\\0\end{bmatrix}$", r"$\dfrac{1}{\sqrt3}\begin{bmatrix}1\\1\\1\end{bmatrix}$", r"$\dfrac{1}{\sqrt3}\begin{bmatrix}1\\1\\-1\end{bmatrix}$", r"$\begin{bmatrix}-1\\-1\\1\end{bmatrix}$"],
        answer=4,
        sol=r"""หาผลคูณเชิงเวกเตอร์:
$$\begin{bmatrix}1\\0\\1\end{bmatrix} \times \begin{bmatrix}0\\1\\1\end{bmatrix} = \begin{bmatrix}0 \cdot 1 - 1 \cdot 1\\1 \cdot 0 - 1 \cdot 1\\1 \cdot 1 - 0 \cdot 0\end{bmatrix} = \begin{bmatrix}-1\\-1\\1\end{bmatrix}$$
ขนาด $\sqrt3$ เวกเตอร์หนึ่งหน่วยที่ตั้งฉากคือ $\pm\dfrac{1}{\sqrt3}\begin{bmatrix}-1\\-1\\1\end{bmatrix}$ ซึ่งเครื่องหมายลบคือตัวเลือก 4
ตัวเลือก 5 ตั้งฉากแต่ขนาดไม่เป็น 1 และตัวเลือก 1 มีขนาด $\dfrac{\sqrt3}{3} \ne 1$

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"จุดเซนทรอยด์ในสามมิติ",
        q=r"""จุดเซนทรอยด์ของสามเหลี่ยมที่มีจุดยอด $A(1, 2, 3)$, $B(3, 0, -1)$ และ $C(2, 4, 1)$ คือข้อใด""",
        choices=[r"$(6, 6, 3)$", r"$(2, 2, 1)$", r"$\left(3, 3, \dfrac32\right)$", r"$(2, 1, 1)$", r"$(1, 2, 2)$"],
        answer=2,
        sol=r"""เวกเตอร์บอกตำแหน่งของเซนทรอยด์คือค่าเฉลี่ยของเวกเตอร์บอกตำแหน่งของจุดยอด $\vec g = \dfrac{\vec a + \vec b + \vec c}{3}$
$$G = \left(\dfrac{1 + 3 + 2}{3}, \dfrac{2 + 0 + 4}{3}, \dfrac{3 - 1 + 1}{3}\right) = (2, 2, 1)$$
(ตัวเลือก 1 คือผลบวกที่ยังไม่หาร 3 และตัวเลือก 3 หารด้วย 2)

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"สมบัติของผลคูณเวกเตอร์",
        q=r"""ให้ $\vec u$, $\vec v$ เป็นเวกเตอร์ในสามมิติ พิจารณาข้อความต่อไปนี้
ก. $|\vec u \cdot \vec v| \le |\vec u||\vec v|$ เสมอ
ข. ถ้า $\vec u \cdot \vec v = 0$ แล้ว $\vec u = \vec 0$ หรือ $\vec v = \vec 0$
ค. ถ้า $\vec u \ne \vec 0$, $\vec v \ne \vec 0$ และ $\vec u \times \vec v = \vec 0$ แล้ว $\vec u$ ขนานกับ $\vec v$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=4,
        sol=r"""<b>ก.</b> $|\vec u \cdot \vec v| = |\vec u||\vec v||\cos\theta| \le |\vec u||\vec v|$ เพราะ $|\cos\theta| \le 1$ <b>ถูก</b>
<b>ข.</b> ตัวอย่างค้าน $\vec u = \mathbf{i}$, $\vec v = \mathbf{j}$ ได้ $\vec u \cdot \vec v = 0$ แต่ไม่เป็นเวกเตอร์ศูนย์ทั้งคู่ (ตั้งฉากกัน) <b>ผิด</b>
<b>ค.</b> $|\vec u \times \vec v| = |\vec u||\vec v|\sin\theta = 0$ และขนาดไม่เป็นศูนย์ จึง $\sin\theta = 0$ ได้ $\theta = 0^\circ$ หรือ $180^\circ$ คือขนานกัน <b>ถูก</b>

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"ผลคูณเชิงสเกลาร์สามชั้น",
        q=r"""$\left[(\mathbf{i} + \mathbf{j}) \times (\mathbf{j} + \mathbf{k})\right] \cdot (\mathbf{k} + \mathbf{i})$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$0$", r"$1$", r"$3$", r"$-2$"],
        answer=1,
        sol=r"""กระจายผลคูณเชิงเวกเตอร์:
$$(\mathbf{i} + \mathbf{j}) \times (\mathbf{j} + \mathbf{k}) = \mathbf{i} \times \mathbf{j} + \mathbf{i} \times \mathbf{k} + \mathbf{j} \times \mathbf{j} + \mathbf{j} \times \mathbf{k} = \mathbf{k} - \mathbf{j} + \vec 0 + \mathbf{i}$$
ได้ $\mathbf{i} - \mathbf{j} + \mathbf{k}$ แล้วดอตกับ $\mathbf{i} + \mathbf{k}$:
$$(1)(1) + (-1)(0) + (1)(1) = 2$$
(หรือคิดเป็นดีเทอร์มิแนนต์ $\begin{vmatrix}1 & 1 & 0\\0 & 1 & 1\\1 & 0 & 1\end{vmatrix} = 1(1) - 1(0 - 1) + 0 = 2$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"จุดแบ่งส่วนของเส้นตรงในสามมิติ",
        q=r"""จุด $P$ อยู่บนส่วนของเส้นตรง $AB$ โดย $AP : PB = 2 : 1$ เมื่อ $A(1, -1, 2)$ และ $B(4, 5, -1)$ พิกัดของ $P$ คือข้อใด""",
        choices=[r"$(2, 1, 1)$", r"$\left(\dfrac52, 2, \dfrac12\right)$", r"$(3, 3, 0)$", r"$(7, 11, -4)$", r"$(-2, -7, 5)$"],
        answer=3,
        sol=r"""$\overrightarrow{AP} = \dfrac{2}{3}\overrightarrow{AB}$ เพราะ $AP$ เป็น 2 ส่วนจาก 3 ส่วน
$$\overrightarrow{AB} = \begin{bmatrix}3\\6\\-3\end{bmatrix} \Rightarrow \overrightarrow{AP} = \begin{bmatrix}2\\4\\-2\end{bmatrix}$$
$$P = (1 + 2, -1 + 4, 2 - 2) = (3, 3, 0)$$
<b>กับดัก:</b> $(2, 1, 1)$ คือจุดที่ $AP : PB = 1 : 2$ และ $(7, 11, -4)$ คือจุดแบ่งภายนอก

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ในรูปสามเหลี่ยม",
        q=r"""ในสามเหลี่ยม $ABC$ ให้ $\overrightarrow{AB} = \vec u$ และ $\overrightarrow{AC} = \vec v$ ถ้า $D$ เป็นจุดบน $BC$ ที่ $BD : DC = 1 : 2$ แล้ว $\overrightarrow{AD}$ เท่ากับข้อใด""",
        choices=[r"$\dfrac{\vec u + \vec v}{2}$", r"$\dfrac{\vec u + 2\vec v}{3}$", r"$\dfrac{\vec u + \vec v}{3}$", r"$\dfrac{2\vec u - \vec v}{3}$", r"$\dfrac{2\vec u + \vec v}{3}$"],
        answer=5,
        sol=r"""$D$ อยู่ห่างจาก $B$ เป็น $\dfrac13$ ของ $BC$:
$$\overrightarrow{AD} = \overrightarrow{AB} + \dfrac13\overrightarrow{BC} = \vec u + \dfrac13(\vec v - \vec u) = \dfrac{2\vec u + \vec v}{3}$$
<b>ตรวจด้วยสามัญสำนึก:</b> $D$ ใกล้ $B$ มากกว่า สัมประสิทธิ์ของ $\vec u$ (ทิศไป $B$) จึงต้องมากกว่า
<b>กับดัก:</b> สลับน้ำหนักได้ $\dfrac{\vec u + 2\vec v}{3}$ ซึ่งเป็นกรณี $BD : DC = 2 : 1$

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ภาพฉาย",
        q=r"""เวกเตอร์ภาพฉายของ $\vec u = \begin{bmatrix}2\\3\\-1\end{bmatrix}$ บน $\vec v = \begin{bmatrix}1\\-1\\2\end{bmatrix}$ คือข้อใด""",
        choices=[r"$\begin{bmatrix}-1/2\\1/2\\-1\end{bmatrix}$", r"$\begin{bmatrix}1/2\\-1/2\\1\end{bmatrix}$", r"$-\dfrac{3}{14}\begin{bmatrix}2\\3\\-1\end{bmatrix}$", r"$-\dfrac{3}{\sqrt6}\begin{bmatrix}1\\-1\\2\end{bmatrix}$", r"$\begin{bmatrix}-1\\1\\-2\end{bmatrix}$"],
        answer=1,
        sol=r"""$$\vec u \cdot \vec v = 2 - 3 - 2 = -3, \qquad |\vec v|^2 = 1 + 1 + 4 = 6$$
$$\text{proj}_{\vec v}\vec u = \dfrac{-3}{6}\vec v = -\dfrac12\begin{bmatrix}1\\-1\\2\end{bmatrix} = \begin{bmatrix}-1/2\\1/2\\-1\end{bmatrix}$$
ผลคูณเชิงสเกลาร์เป็นลบ ภาพฉายจึงมีทิศ<b>ตรงข้าม</b>กับ $\vec v$
<b>กับดัก:</b> ตัวเลือก 2 ลืมเครื่องหมายลบ ตัวเลือก 3 ฉายผิดทิศ (ฉาย $\vec v$ บน $\vec u$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"ปริมาตรทรงสี่หน้า",
        q=r"""ทรงสี่หน้าที่มีจุดยอด $O(0, 0, 0)$, $A(1, 2, 0)$, $B(0, 1, 3)$ และ $C(2, 0, 1)$ มีปริมาตรเท่าใด""",
        choices=[r"$13$", r"$\dfrac{13}{6}$", r"$\dfrac{13}{3}$", r"$\dfrac{13}{2}$", r"$\dfrac{11}{6}$"],
        answer=2,
        sol=r"""ปริมาตรทรงสี่หน้า $= \dfrac16$ ของปริมาตรทรงสี่เหลี่ยมด้านขนานที่มีสันประชิดเดียวกัน $= \dfrac16\left|\overrightarrow{OA} \cdot (\overrightarrow{OB} \times \overrightarrow{OC})\right|$
$$\begin{vmatrix}1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1\end{vmatrix} = 1(1 - 0) - 2(0 - 6) + 0 = 1 + 12 = 13$$
ปริมาตร $= \dfrac{13}{6}$
<b>กับดัก:</b> ใช้ $\dfrac12$ (สูตรพื้นที่สามเหลี่ยม) หรือ $\dfrac13$ แทน $\dfrac16$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ที่อยู่บนระนาบเดียวกัน",
        q=r"""ถ้าเวกเตอร์ $\begin{bmatrix}1\\2\\3\end{bmatrix}$, $\begin{bmatrix}2\\k\\1\end{bmatrix}$ และ $\begin{bmatrix}1\\1\\1\end{bmatrix}$ อยู่บนระนาบเดียวกัน แล้ว $k$ เท่ากับข้อใด""",
        choices=[r"$3$", r"$-\dfrac{3}{2}$", r"$\dfrac{2}{3}$", r"$\dfrac{3}{2}$", r"$1$"],
        answer=4,
        sol=r"""เวกเตอร์สามเวกเตอร์อยู่บนระนาบเดียวกันก็ต่อเมื่อปริมาตรทรงสี่เหลี่ยมด้านขนานเป็นศูนย์ คือผลคูณเชิงสเกลาร์สามชั้นเป็นศูนย์
$$\begin{vmatrix}1 & 2 & 3 \\ 2 & k & 1 \\ 1 & 1 & 1\end{vmatrix} = 1(k - 1) - 2(2 - 1) + 3(2 - k) = 3 - 2k = 0$$
$$k = \dfrac32$$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ตั้งฉากกับขนาด",
        q=r"""ถ้า $|\vec u| = 3$, $|\vec v| = 4$ และ $|\vec u + \vec v| = |\vec u - \vec v|$ แล้ว $|\vec u + \vec v|$ เท่ากับข้อใด""",
        choices=[r"$7$", r"$1$", r"$5$", r"$\sqrt7$", r"$25$"],
        answer=3,
        sol=r"""ยกกำลังสองทั้งสองข้าง:
$$|\vec u|^2 + 2\vec u \cdot \vec v + |\vec v|^2 = |\vec u|^2 - 2\vec u \cdot \vec v + |\vec v|^2 \Rightarrow 4\vec u \cdot \vec v = 0$$
จึง $\vec u \perp \vec v$ (เส้นทแยงมุมของสี่เหลี่ยมด้านขนานยาวเท่ากัน คือเป็นสี่เหลี่ยมมุมฉาก)
$$|\vec u + \vec v|^2 = 9 + 0 + 16 = 25 \Rightarrow |\vec u + \vec v| = 5$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์หนึ่งหน่วยกับมุม",
        q=r"""ให้ $\vec a$ และ $\vec b$ เป็นเวกเตอร์หนึ่งหน่วยที่ทำมุมกัน $60^\circ$ ค่าของ $|\vec a + 2\vec b|$ เท่ากับข้อใด""",
        choices=[r"$3$", r"$\sqrt5$", r"$7$", r"$\sqrt3$", r"$\sqrt7$"],
        answer=5,
        sol=r"""$\vec a \cdot \vec b = (1)(1)\cos 60^\circ = \dfrac12$
$$|\vec a + 2\vec b|^2 = |\vec a|^2 + 4\vec a \cdot \vec b + 4|\vec b|^2 = 1 + 4\left(\dfrac12\right) + 4 = 7$$
$$|\vec a + 2\vec b| = \sqrt7$$
<b>กับดัก:</b> ตอบ 3 คือ $|\vec a| + 2|\vec b|$ ซึ่งเป็นจริงเฉพาะเมื่อเวกเตอร์มีทิศเดียวกัน

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"พื้นที่สี่เหลี่ยมด้านขนานจากเส้นทแยงมุม",
        q=r"""รูปสี่เหลี่ยมด้านขนานรูปหนึ่งมีเส้นทแยงมุมเป็นเวกเตอร์ $\begin{bmatrix}3\\1\\2\end{bmatrix}$ และ $\begin{bmatrix}1\\-1\\0\end{bmatrix}$ พื้นที่ของรูปนี้เท่ากับข้อใด""",
        choices=[r"$2\sqrt6$", r"$\sqrt6$", r"$\dfrac{\sqrt6}{2}$", r"$12$", r"$6$"],
        answer=2,
        sol=r"""ให้ด้านประชิดเป็น $\vec u, \vec v$ เส้นทแยงมุมคือ $\vec d_1 = \vec u + \vec v$ และ $\vec d_2 = \vec u - \vec v$
$$\vec d_1 \times \vec d_2 = (\vec u + \vec v) \times (\vec u - \vec v) = -\vec u \times \vec v + \vec v \times \vec u = -2(\vec u \times \vec v)$$
ดังนั้นพื้นที่ $= |\vec u \times \vec v| = \dfrac12|\vec d_1 \times \vec d_2|$
$$\vec d_1 \times \vec d_2 = \begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ 3 & 1 & 2 \\ 1 & -1 & 0\end{vmatrix} = \begin{bmatrix}2\\2\\-4\end{bmatrix}, \quad |\vec d_1 \times \vec d_2| = \sqrt{24} = 2\sqrt6$$
พื้นที่ $= \sqrt6$
<b>กับดัก:</b> ใช้เส้นทแยงมุมเป็นด้านประชิดได้ $2\sqrt6$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"มุมระหว่างเวกเตอร์จากเงื่อนไขตั้งฉาก",
        q=r"""ให้ $\vec a$, $\vec b$ เป็นเวกเตอร์ที่ไม่เป็นเวกเตอร์ศูนย์ โดย $\vec a + 3\vec b$ ตั้งฉากกับ $7\vec a - 5\vec b$ และ $\vec a - 4\vec b$ ตั้งฉากกับ $7\vec a - 2\vec b$ มุมระหว่าง $\vec a$ และ $\vec b$ เท่ากับข้อใด""",
        choices=[r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$", r"$120^\circ$"],
        answer=3,
        sol=r"""ให้ $p = \vec a \cdot \vec b$ กระจายเงื่อนไขตั้งฉาก (ดอตเป็นศูนย์):
$$(\vec a + 3\vec b) \cdot (7\vec a - 5\vec b) = 7|\vec a|^2 + 16p - 15|\vec b|^2 = 0 \quad (1)$$
$$(\vec a - 4\vec b) \cdot (7\vec a - 2\vec b) = 7|\vec a|^2 - 30p + 8|\vec b|^2 = 0 \quad (2)$$
$(1) - (2)$: $46p - 23|\vec b|^2 = 0 \Rightarrow p = \dfrac{|\vec b|^2}{2}$
แทนใน (1): $7|\vec a|^2 + 8|\vec b|^2 - 15|\vec b|^2 = 0 \Rightarrow |\vec a| = |\vec b|$
$$\cos\theta = \dfrac{p}{|\vec a||\vec b|} = \dfrac{|\vec b|^2/2}{|\vec b|^2} = \dfrac12 \Rightarrow \theta = 60^\circ$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"สมบัติของเวกเตอร์",
        q=r"""กำหนด $\vec u = \begin{bmatrix}1\\2\\-2\end{bmatrix}$ และ $\vec v = \begin{bmatrix}2\\-1\\2\end{bmatrix}$ พิจารณาข้อความต่อไปนี้
ก. $|\vec u| = |\vec v|$
ข. มุมระหว่าง $\vec u$ และ $\vec v$ เป็นมุมป้าน
ค. $\vec u \times \vec v = \begin{bmatrix}2\\6\\-5\end{bmatrix}$
ข้อใดถูกต้อง""",
        choices=[r"ก. และ ข. ถูกเท่านั้น", r"ก. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก"],
        answer=1,
        sol=r"""<b>ก.</b> $|\vec u| = \sqrt{1 + 4 + 4} = 3$ และ $|\vec v| = \sqrt{4 + 1 + 4} = 3$ <b>ถูก</b>
<b>ข.</b> $\vec u \cdot \vec v = 2 - 2 - 4 = -4 \lt 0$ จึง $\cos\theta \lt 0$ มุมเป็นมุมป้าน <b>ถูก</b>
<b>ค.</b> $\vec u \times \vec v = \begin{bmatrix}(2)(2) - (-2)(-1)\\(-2)(2) - (1)(2)\\(1)(-1) - (2)(2)\end{bmatrix} = \begin{bmatrix}2\\-6\\-5\end{bmatrix}$ ส่วนประกอบที่สองเป็น $-6$ ไม่ใช่ $6$ <b>ผิด</b>
(ตรวจ: $\begin{bmatrix}2\\-6\\-5\end{bmatrix} \cdot \vec u = 2 - 12 + 10 = 0$ ✓)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"ค่าต่ำสุดของขนาดเวกเตอร์",
        q=r"""กำหนด $\vec u = \begin{bmatrix}1\\2\\3\end{bmatrix}$ และ $\vec v = \begin{bmatrix}1\\0\\-1\end{bmatrix}$ ค่าน้อยที่สุดของ $|\vec u + t\vec v|$ เมื่อ $t$ เป็นจำนวนจริง เท่ากับข้อใด""",
        choices=[r"$\sqrt{14}$", r"$12$", r"$\sqrt3$", r"$2\sqrt3$", r"$\sqrt{13}$"],
        answer=4,
        sol=r"""$$\vec u + t\vec v = \begin{bmatrix}1 + t\\2\\3 - t\end{bmatrix}, \quad |\vec u + t\vec v|^2 = (1 + t)^2 + 4 + (3 - t)^2 = 2t^2 - 4t + 14$$
$$= 2(t - 1)^2 + 12$$
ค่าน้อยที่สุดเมื่อ $t = 1$ ได้ $|\vec u + t\vec v|^2 = 12$ จึงค่าน้อยที่สุด $= 2\sqrt3$
<b>ความหมายเชิงเรขาคณิต:</b> ที่ $t = 1$ เวกเตอร์ $\vec u + \vec v = \begin{bmatrix}2\\2\\2\end{bmatrix}$ ตั้งฉากกับ $\vec v$ ($2 + 0 - 2 = 0$) คือระยะจากปลาย $\vec u$ ถึงเส้นตรงที่มีทิศ $\vec v$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"สมบัติผลคูณเชิงสเกลาร์สามชั้น",
        q=r"""ถ้า $\vec u \cdot (\vec v \times \vec w) = 5$ แล้ว $(2\vec u) \cdot (\vec w \times \vec v)$ เท่ากับข้อใด""",
        choices=[r"$10$", r"$5$", r"$-5$", r"$20$", r"$-10$"],
        answer=5,
        sol=r"""ใช้สองสมบัติ:
(1) สลับลำดับในผลคูณเชิงเวกเตอร์เปลี่ยนเครื่องหมาย: $\vec w \times \vec v = -(\vec v \times \vec w)$
(2) สเกลาร์ดึงออกได้: $(2\vec u) \cdot \vec x = 2(\vec u \cdot \vec x)$
$$(2\vec u) \cdot (\vec w \times \vec v) = 2\vec u \cdot \left(-(\vec v \times \vec w)\right) = -2\left[\vec u \cdot (\vec v \times \vec w)\right] = -2(5) = -10$$
(คิดเป็นดีเทอร์มิแนนต์: คูณแถวหนึ่งด้วย 2 และสลับสองแถว)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"พื้นที่สี่เหลี่ยมด้านขนาน (สมบัติผลคูณเชิงเวกเตอร์)",
        q=r"""ถ้า $|\vec u \times \vec v| = 3$ พื้นที่ของรูปสี่เหลี่ยมด้านขนานที่มี $\vec u + \vec v$ และ $\vec u - \vec v$ เป็นด้านประชิด เท่ากับข้อใด""",
        choices=[r"$3$", r"$6$", r"$12$", r"$9$", r"$0$"],
        answer=2,
        sol=r"""$$(\vec u + \vec v) \times (\vec u - \vec v) = \vec u \times \vec u - \vec u \times \vec v + \vec v \times \vec u - \vec v \times \vec v$$
เพราะ $\vec u \times \vec u = \vec v \times \vec v = \vec 0$ และ $\vec v \times \vec u = -\vec u \times \vec v$:
$$= -2(\vec u \times \vec v)$$
พื้นที่ $= |-2(\vec u \times \vec v)| = 2 \times 3 = 6$
<b>กับดัก:</b> คิดว่า $\vec u \times \vec v$ และ $\vec v \times \vec u$ หักล้างกันจนได้ 0

ตอบ ข้อ 2""",
    ),
    # ---------- เติมคำตอบ ----------
    dict(
        level=2,
        topic=r"ขนาดของผลรวมเชิงเส้น",
        q=r"""กำหนด $\vec u = \begin{bmatrix}1\\2\\-1\end{bmatrix}$ และ $\vec v = \begin{bmatrix}1\\1\\0\end{bmatrix}$ จงหาค่าของ $|2\vec u - 3\vec v|^2$""",
        answer=6,
        sol=r"""$$2\vec u - 3\vec v = \begin{bmatrix}2\\4\\-2\end{bmatrix} - \begin{bmatrix}3\\3\\0\end{bmatrix} = \begin{bmatrix}-1\\1\\-2\end{bmatrix}$$
$$|2\vec u - 3\vec v|^2 = (-1)^2 + 1^2 + (-2)^2 = 1 + 1 + 4 = 6$$
<b>ข้อสังเกต:</b> โจทย์ถามกำลังสองของขนาด จึงไม่ต้องถอดราก

ตอบ 6""",
    ),
    dict(
        level=2,
        topic=r"เวกเตอร์ตั้งฉาก",
        q=r"""ถ้าเวกเตอร์ $\begin{bmatrix}2\\k\\1\end{bmatrix}$ ตั้งฉากกับเวกเตอร์ $\begin{bmatrix}k\\3\\-4\end{bmatrix}$ จงหาค่า $k$""",
        answer=0.8,
        sol=r"""ตั้งฉากก็ต่อเมื่อผลคูณเชิงสเกลาร์เป็นศูนย์
$$(2)(k) + (k)(3) + (1)(-4) = 0 \Rightarrow 5k - 4 = 0 \Rightarrow k = \dfrac45 = 0.8$$
ตรวจ: $\begin{bmatrix}2\\0.8\\1\end{bmatrix} \cdot \begin{bmatrix}0.8\\3\\-4\end{bmatrix} = 1.6 + 2.4 - 4 = 0$ ✓

ตอบ 0.8""",
    ),
    dict(
        level=3,
        topic=r"พื้นที่สามเหลี่ยมในสามมิติ",
        q=r"""จงหาพื้นที่ของสามเหลี่ยมที่มีจุดยอด $A(1, 1, 1)$, $B(3, 2, 3)$ และ $C(3, -1, 0)$""",
        answer=4.5,
        sol=r"""$$\overrightarrow{AB} = \begin{bmatrix}2\\1\\2\end{bmatrix}, \qquad \overrightarrow{AC} = \begin{bmatrix}2\\-2\\-1\end{bmatrix}$$
$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{bmatrix}(1)(-1) - (2)(-2)\\(2)(2) - (2)(-1)\\(2)(-2) - (1)(2)\end{bmatrix} = \begin{bmatrix}3\\6\\-6\end{bmatrix}$$
ขนาด $= \sqrt{9 + 36 + 36} = 9$ พื้นที่ $= \dfrac92 = 4.5$
(ตรวจอีกทาง: $\overrightarrow{AB} \cdot \overrightarrow{AC} = 4 - 2 - 2 = 0$ ตั้งฉากกัน และยาว 3 ทั้งคู่ พื้นที่ $= \tfrac12 \cdot 3 \cdot 3 = 4.5$ ✓)

ตอบ 4.5""",
    ),
    dict(
        level=3,
        topic=r"เวกเตอร์ภาพฉาย (หาสเกลาร์)",
        q=r"""กำหนด $\vec u = \begin{bmatrix}3\\2\\7\end{bmatrix}$ และ $\vec v = \begin{bmatrix}1\\1\\0\end{bmatrix}$ ถ้า $\vec u - t\vec v$ ตั้งฉากกับ $\vec v$ จงหาค่า $t$""",
        answer=2.5,
        sol=r"""$(\vec u - t\vec v) \cdot \vec v = 0 \Rightarrow \vec u \cdot \vec v - t|\vec v|^2 = 0 \Rightarrow t = \dfrac{\vec u \cdot \vec v}{|\vec v|^2}$
$$\vec u \cdot \vec v = 3 + 2 + 0 = 5, \qquad |\vec v|^2 = 2 \Rightarrow t = \dfrac52 = 2.5$$
<b>ความหมาย:</b> $t\vec v$ คือเวกเตอร์ภาพฉายของ $\vec u$ บน $\vec v$ และ $\vec u - t\vec v$ คือส่วนที่ตั้งฉาก

ตอบ 2.5""",
    ),
    dict(
        level=3,
        topic=r"กฎสี่เหลี่ยมด้านขนาน",
        q=r"""ถ้า $|\vec u + \vec v| = 7$ และ $|\vec u - \vec v| = 5$ จงหาค่าของ $\vec u \cdot \vec v$""",
        answer=6,
        sol=r"""$$|\vec u + \vec v|^2 = |\vec u|^2 + 2\vec u \cdot \vec v + |\vec v|^2 = 49$$
$$|\vec u - \vec v|^2 = |\vec u|^2 - 2\vec u \cdot \vec v + |\vec v|^2 = 25$$
นำมาลบกัน: $4\vec u \cdot \vec v = 24 \Rightarrow \vec u \cdot \vec v = 6$
(ไม่จำเป็นต้องรู้ $|\vec u|$ หรือ $|\vec v|$ แยกกัน)

ตอบ 6""",
    ),
]
