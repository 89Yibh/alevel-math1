# -*- coding: utf-8 -*-
SET = 1
QUESTIONS = [
    dict(
        level=1,
        topic=r"เรเดียนและองศา",
        q=r"""มุม $150^\circ$ มีขนาดเท่ากับกี่เรเดียน""",
        choices=[r"$\frac{3\pi}{4}$", r"$\frac{5\pi}{6}$", r"$\frac{2\pi}{3}$", r"$\frac{5\pi}{3}$", r"$\frac{7\pi}{6}$"],
        answer=2,
        sol=r"""ใช้ความสัมพันธ์ $180^\circ = \pi$ เรเดียน จึงคูณด้วย $\dfrac{\pi}{180^\circ}$
$$150^\circ = 150\cdot\frac{\pi}{180} = \frac{15\pi}{18} = \frac{5\pi}{6}$$
<b>ตรวจ:</b> $\frac{5\pi}{6} = \frac56(180^\circ) = 150^\circ$ ✓ (ตัวเลือก $\frac{3\pi}{4} = 135^\circ$, $\frac{2\pi}{3} = 120^\circ$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"ค่าฟังก์ชันตรีโกณมิติของมุมพิเศษ",
        q=r"""ค่าของ $\sin 30^\circ + \cos 60^\circ + \tan 45^\circ$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\frac{3}{2}$", r"$1 + \frac{\sqrt3}{2}$", r"$\frac{5}{2}$", r"$2$"],
        answer=5,
        sol=r"""จำค่ามุมพิเศษ
• $\sin 30^\circ = \dfrac12$
• $\cos 60^\circ = \dfrac12$
• $\tan 45^\circ = 1$
รวมกัน $\dfrac12 + \dfrac12 + 1 = 2$
<b>เคล็ดลับ:</b> $\sin\theta = \cos(90^\circ - \theta)$ จึงได้ $\sin 30^\circ = \cos 60^\circ$ เสมอ

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"วงกลมหนึ่งหน่วย",
        q=r"""จุดปลายส่วนโค้งบนวงกลมหนึ่งหน่วยที่ยาว $\dfrac{2\pi}{3}$ หน่วย (วัดจากจุด $(1,0)$ ทวนเข็มนาฬิกา) คือจุดใด""",
        choices=[r"$\left(\frac12, \frac{\sqrt3}{2}\right)$", r"$\left(-\frac{\sqrt3}{2}, \frac12\right)$", r"$\left(-\frac12, \frac{\sqrt3}{2}\right)$", r"$\left(-\frac12, -\frac{\sqrt3}{2}\right)$", r"$\left(\frac{\sqrt3}{2}, -\frac12\right)$"],
        answer=3,
        sol=r"""จุดปลายส่วนโค้งยาว $\theta$ คือ $P(\theta) = (\cos\theta, \sin\theta)$
$\dfrac{2\pi}{3} = 120^\circ$ อยู่ในจตุภาคที่ 2 (ค่า $x$ ลบ ค่า $y$ บวก) มุมอ้างอิง $60^\circ$
$$\cos\frac{2\pi}{3} = -\cos\frac{\pi}{3} = -\frac12,\qquad \sin\frac{2\pi}{3} = \sin\frac{\pi}{3} = \frac{\sqrt3}{2}$$
จุดคือ $\left(-\frac12, \frac{\sqrt3}{2}\right)$
<b>กับดัก:</b> ตัวเลือก 2 สลับค่า $\cos$ กับ $\sin$ (เป็นจุดของ $\frac{5\pi}{6}$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=1,
        topic=r"มุมอ้างอิงและเครื่องหมาย",
        q=r"""ค่าของ $\sin 210^\circ$ เท่ากับข้อใด""",
        choices=[r"$-\frac12$", r"$\frac12$", r"$-\frac{\sqrt3}{2}$", r"$\frac{\sqrt3}{2}$", r"$-\frac{\sqrt2}{2}$"],
        answer=1,
        sol=r"""$210^\circ = 180^\circ + 30^\circ$ อยู่ในจตุภาคที่ 3 ซึ่ง $\sin$ มีค่าเป็นลบ
มุมอ้างอิงคือ $30^\circ$
$$\sin 210^\circ = -\sin 30^\circ = -\frac12$$
<b>จำง่าย:</b> จตุภาค 1 บวกหมด, จตุภาค 2 $\sin$ บวก, จตุภาค 3 $\tan$ บวก, จตุภาค 4 $\cos$ บวก

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"ค่าฟังก์ชันตรีโกณมิติ (เรเดียน)",
        q=r"""ค่าของ $\tan\dfrac{3\pi}{4}\cdot\cos\pi$ เท่ากับข้อใด""",
        choices=[r"$-1$", r"$0$", r"$\sqrt2$", r"$1$", r"$-\frac{\sqrt2}{2}$"],
        answer=4,
        sol=r"""<b>ส่วนแรก:</b> $\dfrac{3\pi}{4} = 135^\circ$ อยู่จตุภาคที่ 2 ซึ่ง $\tan$ เป็นลบ มุมอ้างอิง $45^\circ$ จึงได้ $\tan\dfrac{3\pi}{4} = -1$
<b>ส่วนที่สอง:</b> $P(\pi) = (-1, 0)$ จึงได้ $\cos\pi = -1$
ผลคูณ $(-1)(-1) = 1$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"หาค่าฟังก์ชันจากค่าที่กำหนด",
        q=r"""ถ้า $\sin\theta = \dfrac35$ และ $\dfrac{\pi}{2} \lt \theta \lt \pi$ แล้ว $\cos\theta$ เท่ากับข้อใด""",
        choices=[r"$\frac45$", r"$\frac34$", r"$-\frac34$", r"$-\frac45$", r"$-\frac35$"],
        answer=4,
        sol=r"""จากเอกลักษณ์ $\sin^{2}\theta + \cos^{2}\theta = 1$
$$\cos^{2}\theta = 1 - \frac{9}{25} = \frac{16}{25} \Rightarrow \cos\theta = \pm\frac45$$
$\theta$ อยู่ในจตุภาคที่ 2 ซึ่ง $\cos$ เป็นลบ จึงได้ $\cos\theta = -\dfrac45$
<b>กับดัก:</b> ลืมพิจารณาจตุภาคแล้วตอบ $\frac45$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"เอกลักษณ์ตรีโกณมิติ",
        q=r"""สำหรับ $\theta$ ที่ทำให้นิพจน์นิยามได้ $(1 - \sin^{2}\theta)(1 + \tan^{2}\theta)$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\sin^{2}\theta$", r"$\cos^{2}\theta$", r"$\tan^{2}\theta$", r"$\sec^{2}\theta$"],
        answer=1,
        sol=r"""ใช้เอกลักษณ์พื้นฐาน
• $1 - \sin^{2}\theta = \cos^{2}\theta$
• $1 + \tan^{2}\theta = \sec^{2}\theta = \dfrac{1}{\cos^{2}\theta}$
$$(1 - \sin^{2}\theta)(1 + \tan^{2}\theta) = \cos^{2}\theta\cdot\frac{1}{\cos^{2}\theta} = 1$$

ตอบ ข้อ 1""",
    ),
    dict(
        level=1,
        topic=r"คาบของฟังก์ชัน",
        q=r"""คาบของฟังก์ชัน $y = 3\sin 2x$ เท่ากับข้อใด""",
        choices=[r"$2\pi$", r"$\pi$", r"$\frac{\pi}{2}$", r"$4\pi$", r"$3$"],
        answer=2,
        sol=r"""ฟังก์ชัน $y = A\sin(Bx)$ มีคาบ $\dfrac{2\pi}{|B|}$ และแอมพลิจูด $|A|$
ที่นี่ $B = 2$ จึงได้คาบ $= \dfrac{2\pi}{2} = \pi$
(ส่วน $3$ คือแอมพลิจูด ไม่เกี่ยวกับคาบ)
<b>กับดัก:</b> คูณ $2\pi \times 2 = 4\pi$ แทนการหาร

ตอบ ข้อ 2""",
    ),
    dict(
        level=1,
        topic=r"ค่าสูงสุดของฟังก์ชันตรีโกณมิติ",
        q=r"""ค่าสูงสุดของฟังก์ชัน $y = 2 - 3\cos x$ เท่ากับข้อใด""",
        choices=[r"$2$", r"$-1$", r"$3$", r"$-5$", r"$5$"],
        answer=5,
        sol=r"""เนื่องจาก $-1 \le \cos x \le 1$ คูณด้วย $-3$ (กลับเครื่องหมาย)
$$-3 \le -3\cos x \le 3$$
บวก $2$: $-1 \le 2 - 3\cos x \le 5$
ค่าสูงสุดคือ $5$ เกิดเมื่อ $\cos x = -1$ เช่น $x = \pi$
<b>กับดัก:</b> แทน $\cos x = 1$ จะได้ $-1$ ซึ่งเป็นค่าต่ำสุด

ตอบ ข้อ 5""",
    ),
    dict(
        level=1,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\arcsin\dfrac12 + \arccos\dfrac12$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{3}$", r"$\pi$", r"$\frac{\pi}{2}$", r"$\frac{2\pi}{3}$", r"$\frac{\pi}{6}$"],
        answer=3,
        sol=r"""เรนจ์หลัก: $\arcsin$ อยู่ใน $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ และ $\arccos$ อยู่ใน $[0, \pi]$
• $\arcsin\frac12 = \frac{\pi}{6}$ เพราะ $\sin\frac{\pi}{6} = \frac12$
• $\arccos\frac12 = \frac{\pi}{3}$ เพราะ $\cos\frac{\pi}{3} = \frac12$
รวมกัน $\dfrac{\pi}{6} + \dfrac{\pi}{3} = \dfrac{\pi}{2}$
<b>สมบัติ:</b> $\arcsin x + \arccos x = \dfrac{\pi}{2}$ ทุก $x \in [-1, 1]$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ผลต่างของมุม",
        q=r"""ค่าของ $\sin 15^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt6 + \sqrt2}{4}$", r"$\frac{\sqrt3 - 1}{2}$", r"$\frac{\sqrt6 - \sqrt2}{4}$", r"$\frac{\sqrt2 - \sqrt6}{4}$", r"$\frac{2 - \sqrt3}{4}$"],
        answer=3,
        sol=r"""เขียน $15^\circ = 45^\circ - 30^\circ$ ใช้สูตร $\sin(A - B) = \sin A\cos B - \cos A\sin B$
$$\sin 15^\circ = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} - \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 - \sqrt2}{4}$$
<b>ตรวจ:</b> ค่าต้องเป็นบวกและน้อย ($\approx 0.259$) ตัวเลือก 1 คือ $\cos 15^\circ = \sin 75^\circ$ ($\approx 0.966$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ผลบวก/ผลต่างของมุม",
        q=r"""ค่าของ $\sin 50^\circ\cos 20^\circ - \cos 50^\circ\sin 20^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt3}{2}$", r"$1$", r"$\sin 70^\circ$", r"$\frac12$", r"$0$"],
        answer=4,
        sol=r"""รูปแบบตรงกับสูตร $\sin A\cos B - \cos A\sin B = \sin(A - B)$
$$\sin 50^\circ\cos 20^\circ - \cos 50^\circ\sin 20^\circ = \sin(50^\circ - 20^\circ) = \sin 30^\circ = \frac12$$
<b>กับดัก:</b> ถ้าจำสูตรเป็นผลบวกจะได้ $\sin 70^\circ$ ซึ่งผิด เพราะเครื่องหมายกลางเป็นลบ

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"มุมสองเท่า",
        q=r"""ถ้า $\sin\theta = \dfrac13$ แล้ว $\cos 2\theta$ เท่ากับข้อใด""",
        choices=[r"$\frac23$", r"$\frac89$", r"$-\frac79$", r"$\frac19$", r"$\frac79$"],
        answer=5,
        sol=r"""สูตรมุมสองเท่าที่ใช้ $\sin$ อย่างเดียว: $\cos 2\theta = 1 - 2\sin^{2}\theta$
$$\cos 2\theta = 1 - 2\left(\frac13\right)^{2} = 1 - \frac29 = \frac79$$
(สังเกตว่าไม่ต้องรู้จตุภาคของ $\theta$ เพราะสูตรนี้ใช้แค่ $\sin^2\theta$)
<b>กับดัก:</b> ใช้ $1 - \sin^2\theta = \frac89$ ซึ่งคือ $\cos^2\theta$ ไม่ใช่ $\cos 2\theta$

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"แทนเจนต์ของผลบวกมุม",
        q=r"""ถ้า $\tan A = \dfrac12$ และ $\tan B = \dfrac13$ แล้ว $\tan(A + B)$ เท่ากับข้อใด""",
        choices=[r"$\frac56$", r"$1$", r"$\frac57$", r"$\frac16$", r"$\sqrt3$"],
        answer=2,
        sol=r"""สูตร $\tan(A + B) = \dfrac{\tan A + \tan B}{1 - \tan A\tan B}$
$$\tan(A+B) = \frac{\frac12 + \frac13}{1 - \frac12\cdot\frac13} = \frac{\frac56}{\frac56} = 1$$
<b>กับดัก:</b> ลืมตัวส่วน ตอบ $\frac56$
(ถ้า $A, B$ เป็นมุมแหลม จะได้ $A + B = 45^\circ$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"สมการตรีโกณมิติ",
        q=r"""เซตคำตอบของสมการ $2\sin x - 1 = 0$ เมื่อ $0 \le x \le 2\pi$ คือข้อใด""",
        choices=[r"$\left\{\frac{\pi}{6}, \frac{5\pi}{6}\right\}$", r"$\left\{\frac{\pi}{6}, \frac{11\pi}{6}\right\}$", r"$\left\{\frac{\pi}{3}, \frac{2\pi}{3}\right\}$", r"$\left\{\frac{\pi}{6}\right\}$", r"$\left\{\frac{\pi}{6}, \frac{7\pi}{6}\right\}$"],
        answer=1,
        sol=r"""$2\sin x - 1 = 0 \Rightarrow \sin x = \dfrac12$
$\sin$ เป็นบวกในจตุภาคที่ 1 และ 2 มุมอ้างอิงคือ $\dfrac{\pi}{6}$
• จตุภาคที่ 1: $x = \dfrac{\pi}{6}$
• จตุภาคที่ 2: $x = \pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$
เซตคำตอบ $\left\{\frac{\pi}{6}, \frac{5\pi}{6}\right\}$
<b>กับดัก:</b> ตัวเลือก 2 คือคำตอบของ $\cos x = \frac{\sqrt3}{2}$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"สมการตรีโกณมิติ",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\tan x = \sqrt{3}$ เมื่อ $0 \le x \lt 2\pi$ เท่ากับข้อใด""",
        choices=[r"$\frac{5\pi}{3}$", r"$\frac{4\pi}{3}$", r"$\frac{2\pi}{3}$", r"$\pi$", r"$\frac{7\pi}{3}$"],
        answer=1,
        sol=r"""$\tan x = \sqrt3 \gt 0$ จึงอยู่ในจตุภาคที่ 1 หรือ 3 มุมอ้างอิง $\dfrac{\pi}{3}$
• จตุภาคที่ 1: $x = \dfrac{\pi}{3}$
• จตุภาคที่ 3: $x = \pi + \dfrac{\pi}{3} = \dfrac{4\pi}{3}$ (ฟังก์ชัน $\tan$ มีคาบ $\pi$)
ผลบวก $= \dfrac{\pi}{3} + \dfrac{4\pi}{3} = \dfrac{5\pi}{3}$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"กฎของโคไซน์",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $b = 3$, $c = 5$ และมุม $A = 120^\circ$ ความยาวด้าน $a$ เท่ากับข้อใด""",
        choices=[r"$\sqrt{19}$", r"$8$", r"$7$", r"$\sqrt{34}$", r"$6$"],
        answer=3,
        sol=r"""กฎของโคไซน์ $a^{2} = b^{2} + c^{2} - 2bc\cos A$ และ $\cos 120^\circ = -\dfrac12$
$$a^{2} = 9 + 25 - 2(3)(5)\left(-\frac12\right) = 34 + 15 = 49 \Rightarrow a = 7$$
<b>กับดัก:</b> ใช้ $\cos 120^\circ = +\frac12$ จะได้ $\sqrt{19}$ (ซึ่งเป็นกรณีมุม $60^\circ$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"กฎของไซน์",
        q=r"""รูปสามเหลี่ยม $ABC$ มีมุม $A = 30^\circ$, มุม $B = 45^\circ$ และ $a = 4$ ความยาวด้าน $b$ เท่ากับข้อใด""",
        choices=[r"$2\sqrt2$", r"$4$", r"$8$", r"$4\sqrt2$", r"$2\sqrt6$"],
        answer=4,
        sol=r"""กฎของไซน์ $\dfrac{a}{\sin A} = \dfrac{b}{\sin B}$
$$b = \frac{a\sin B}{\sin A} = \frac{4\cdot\frac{\sqrt2}{2}}{\frac12} = 4\sqrt2$$
<b>ตรวจ:</b> มุม $B \gt A$ ด้าน $b$ จึงต้องยาวกว่า $a = 4$ ✓ (ตัวเลือก 1 กลับอัตราส่วน)

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่รูปสามเหลี่ยม",
        q=r"""รูปสามเหลี่ยมที่มีด้านสองด้านยาว $6$ และ $8$ หน่วย และมุมระหว่างสองด้านนี้เท่ากับ $30^\circ$ มีพื้นที่กี่ตารางหน่วย""",
        choices=[r"$24$", r"$48$", r"$12\sqrt3$", r"$6$", r"$12$"],
        answer=5,
        sol=r"""พื้นที่สามเหลี่ยมเมื่อรู้สองด้านและมุมระหว่าง: $\text{พื้นที่} = \dfrac12 ab\sin C$
$$\frac12(6)(8)\sin 30^\circ = 24\cdot\frac12 = 12 \text{ ตารางหน่วย}$$
<b>กับดัก:</b> ใช้ $\cos 30^\circ$ แทน $\sin$ จะได้ $12\sqrt3$

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"มุมเงย",
        q=r"""ชายคนหนึ่งยืนห่างจากฐานตึก $30$ เมตร มองเห็นยอดตึกเป็นมุมเงย $60^\circ$ (ไม่คิดความสูงของชายคนนั้น) ตึกสูงกี่เมตร""",
        choices=[r"$10\sqrt3$", r"$30\sqrt3$", r"$15$", r"$60$", r"$15\sqrt3$"],
        answer=2,
        sol=r"""ให้ความสูงตึกเป็น $h$ เกิดสามเหลี่ยมมุมฉากที่มีด้านประชิดมุมเงยยาว $30$ เมตร
$$\tan 60^\circ = \frac{h}{30} \Rightarrow h = 30\tan 60^\circ = 30\sqrt3 \text{ เมตร}$$
<b>กับดัก:</b> ใช้ $\tan 30^\circ$ จะได้ $10\sqrt3$ (เป็นกรณีมุมเงย $30^\circ$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\cos\left(\arcsin\dfrac35\right)$ เท่ากับข้อใด""",
        choices=[r"$\frac34$", r"$\frac35$", r"$-\frac45$", r"$\frac54$", r"$\frac45$"],
        answer=5,
        sol=r"""ให้ $\theta = \arcsin\dfrac35$ จะได้ $\sin\theta = \dfrac35$ และ $\theta \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$
เพราะ $\sin\theta \gt 0$ จึงได้ $0 \lt \theta \lt \frac{\pi}{2}$ ทำให้ $\cos\theta \gt 0$
$$\cos\theta = \sqrt{1 - \frac{9}{25}} = \frac45$$
<b>กับดัก:</b> เรนจ์หลักของ $\arcsin$ ทำให้ $\cos(\arcsin x) \ge 0$ เสมอ ตัวเลือก $-\frac45$ จึงผิด

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"เอกลักษณ์ (sin x + cos x)²",
        q=r"""ถ้า $\sin x\cos x = \dfrac14$ แล้ว $(\sin x + \cos x)^{2}$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\frac32$", r"$\frac54$", r"$\frac12$", r"$2$"],
        answer=2,
        sol=r"""กระจายกำลังสองแล้วใช้ $\sin^{2}x + \cos^{2}x = 1$
$$(\sin x + \cos x)^{2} = \sin^{2}x + 2\sin x\cos x + \cos^{2}x = 1 + 2\cdot\frac14 = \frac32$$
<b>กับดัก:</b> ลืมคูณ $2$ ที่พจน์กลาง จะได้ $\frac54$

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"สมบัติของมุม (ข้อความ)",
        q=r"""พิจารณาข้อความต่อไปนี้ (สำหรับ $\theta$ ที่ทำให้นิยามได้)
ก. $\sin(\pi - \theta) = \sin\theta$
ข. $\cos(\pi + \theta) = \cos\theta$
ค. $\tan(-\theta) = -\tan\theta$
ข้อใดถูกต้อง""",
        choices=[r"ก. และ ค. ถูกเท่านั้น", r"ก. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก", r"ค. ถูกเท่านั้น"],
        answer=1,
        sol=r"""<b>ข้อ ก.</b> $\sin(\pi - \theta) = \sin\pi\cos\theta - \cos\pi\sin\theta = 0 + \sin\theta = \sin\theta$ → ถูก
<b>ข้อ ข.</b> $\cos(\pi + \theta) = \cos\pi\cos\theta - \sin\pi\sin\theta = -\cos\theta$ → ผิด (เช่น $\theta = 0$: $\cos\pi = -1 \ne 1$)
<b>ข้อ ค.</b> $\sin$ เป็นฟังก์ชันคี่ $\cos$ เป็นฟังก์ชันคู่ จึงได้ $\tan(-\theta) = \dfrac{-\sin\theta}{\cos\theta} = -\tan\theta$ → ถูก
ถูกเฉพาะ ก. และ ค.

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"เรนจ์ของฟังก์ชันตรีโกณมิติ",
        q=r"""เรนจ์ของฟังก์ชัน $y = 4\sin x\cos x + 1$ คือข้อใด""",
        choices=[r"$[-3, 5]$", r"$[0, 2]$", r"$[-1, 3]$", r"$[-1, 1]$", r"$[-3, 3]$"],
        answer=3,
        sol=r"""ใช้สูตรมุมสองเท่า $2\sin x\cos x = \sin 2x$
$$y = 2(2\sin x\cos x) + 1 = 2\sin 2x + 1$$
เพราะ $-1 \le \sin 2x \le 1$:
$$-2 + 1 \le y \le 2 + 1 \Rightarrow -1 \le y \le 3$$
เรนจ์คือ $[-1, 3]$
<b>กับดัก:</b> คิดว่า $4\sin x\cos x$ มีค่าได้ถึง $\pm 4$ จะได้ $[-3, 5]$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ผลคูณเป็นผลบวก",
        q=r"""ค่าของ $2\sin 75^\circ\cos 15^\circ$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\frac{\sqrt3}{2}$", r"$1 - \frac{\sqrt3}{2}$", r"$1 + \frac{\sqrt3}{2}$", r"$2 + \sqrt3$"],
        answer=4,
        sol=r"""สูตรผลคูณเป็นผลบวก $2\sin A\cos B = \sin(A + B) + \sin(A - B)$
$$2\sin 75^\circ\cos 15^\circ = \sin 90^\circ + \sin 60^\circ = 1 + \frac{\sqrt3}{2}$$
<b>อีกวิธี:</b> $\sin 75^\circ = \cos 15^\circ$ จึงได้ $2\cos^{2}15^\circ = 1 + \cos 30^\circ = 1 + \frac{\sqrt3}{2}$

ตอบ ข้อ 4""",
    ),
    dict(
        level=1,
        topic=r"ค่าฟังก์ชันตรีโกณมิติของมุมพิเศษ",
        q=r"""จงหาค่าของ $8\sin 30^\circ + 6\cos^{2}45^\circ + 4\tan^{2}60^\circ$""",
        answer=19,
        sol=r"""แทนค่ามุมพิเศษ
• $8\sin 30^\circ = 8\cdot\frac12 = 4$
• $6\cos^{2}45^\circ = 6\left(\frac{\sqrt2}{2}\right)^{2} = 6\cdot\frac12 = 3$
• $4\tan^{2}60^\circ = 4\left(\sqrt3\right)^{2} = 12$
รวมกัน $4 + 3 + 12 = 19$

ตอบ 19""",
    ),
    dict(
        level=1,
        topic=r"เรเดียนและองศา",
        q=r"""มุม $\dfrac{3\pi}{5}$ เรเดียน มีขนาดกี่องศา""",
        answer=108,
        sol=r"""แปลงเรเดียนเป็นองศาโดยแทน $\pi$ ด้วย $180^\circ$ (หรือคูณด้วย $\frac{180^\circ}{\pi}$)
$$\frac{3\pi}{5} = \frac{3(180^\circ)}{5} = \frac{540^\circ}{5} = 108^\circ$$
(ตรวจ: $\frac{\pi}{5} = 36^\circ$ สามเท่าคือ $108^\circ$ ✓)

ตอบ 108""",
    ),
    dict(
        level=2,
        topic=r"กฎของโคไซน์ (หามุม)",
        q=r"""รูปสามเหลี่ยมมีด้านยาว $5, 7$ และ $8$ หน่วย มุมที่อยู่ตรงข้ามด้านที่ยาว $7$ หน่วยมีขนาดกี่องศา""",
        answer=60,
        sol=r"""ให้มุมตรงข้ามด้านยาว $7$ เป็น $\theta$ ใช้กฎของโคไซน์
$$7^{2} = 5^{2} + 8^{2} - 2(5)(8)\cos\theta$$
$$49 = 89 - 80\cos\theta \Rightarrow \cos\theta = \frac{40}{80} = \frac12$$
$\theta$ เป็นมุมภายในสามเหลี่ยม ($0^\circ \lt \theta \lt 180^\circ$) จึงได้ $\theta = 60^\circ$

ตอบ 60""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่รูปสามเหลี่ยม",
        q=r"""รูปสามเหลี่ยมที่มีด้านยาว $13, 14$ และ $15$ หน่วย มีพื้นที่กี่ตารางหน่วย""",
        answer=84,
        sol=r"""ใช้สูตรของเฮรอน $\text{พื้นที่} = \sqrt{s(s-a)(s-b)(s-c)}$ เมื่อ $s = \dfrac{a+b+c}{2}$
$$s = \frac{13 + 14 + 15}{2} = 21$$
$$\text{พื้นที่} = \sqrt{21\cdot 8\cdot 7\cdot 6} = \sqrt{7056} = 84$$
<b>อีกวิธี:</b> หา $\cos$ ของมุมตรงข้ามด้าน $13$: $\cos C = \frac{14^2 + 15^2 - 13^2}{2\cdot 14\cdot 15} = \frac35$ จึง $\sin C = \frac45$ และพื้นที่ $= \frac12(14)(15)\frac45 = 84$

ตอบ 84""",
    ),
    dict(
        level=2,
        topic=r"มุมเงยสองตำแหน่ง",
        q=r"""จากจุด $A$ บนพื้นราบ มองเห็นยอดเสาเป็นมุมเงย $30^\circ$ เมื่อเดินตรงเข้าหาเสาอีก $20$ เมตรถึงจุด $B$ มองเห็นยอดเสาเป็นมุมเงย $60^\circ$
จุด $B$ อยู่ห่างจากโคนเสากี่เมตร""",
        answer=10,
        sol=r"""ให้เสาสูง $h$ และ $B$ ห่างโคนเสา $x$ เมตร ดังนั้น $A$ ห่างโคนเสา $x + 20$ เมตร
• จาก $B$: $\tan 60^\circ = \dfrac{h}{x} \Rightarrow h = \sqrt3\,x$
• จาก $A$: $\tan 30^\circ = \dfrac{h}{x + 20} \Rightarrow h = \dfrac{x + 20}{\sqrt3}$
ตั้งเท่ากัน: $\sqrt3\,x = \dfrac{x + 20}{\sqrt3} \Rightarrow 3x = x + 20 \Rightarrow x = 10$ เมตร
(เสาสูง $10\sqrt3$ เมตร; สังเกตว่าสามเหลี่ยม $AB$-ยอดเสา เป็นหน้าจั่ว จึงได้ $B$ ถึงยอดเสายาว $20$ เมตร และ $x = 20\cos 60^\circ = 10$)

ตอบ 10""",
    ),
]
