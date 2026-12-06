# -*- coding: utf-8 -*-
SET = 2
QUESTIONS = [
    dict(
        level=2,
        topic=r"ผลบวกของมุม",
        q=r"""ค่าของ $\cos 105^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt6 + \sqrt2}{4}$", r"$\frac{\sqrt6 - \sqrt2}{4}$", r"$-\frac{\sqrt6 + \sqrt2}{4}$", r"$\frac{\sqrt2 - \sqrt6}{4}$", r"$\frac{1 - \sqrt3}{2}$"],
        answer=4,
        sol=r"""เขียน $105^\circ = 60^\circ + 45^\circ$ ใช้ $\cos(A + B) = \cos A\cos B - \sin A\sin B$
$$\cos 105^\circ = \frac12\cdot\frac{\sqrt2}{2} - \frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2} = \frac{\sqrt2 - \sqrt6}{4}$$
<b>ตรวจเครื่องหมาย:</b> $105^\circ$ อยู่จตุภาคที่ 2 ค่า $\cos$ ต้องเป็นลบ และ $\sqrt2 - \sqrt6 \lt 0$ ✓ (ค่าประมาณ $-0.259$)
ตัวเลือก 3 มีขนาด $0.966$ ใหญ่เกินไป

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"หาค่าฟังก์ชันจากค่าที่กำหนด",
        q=r"""ถ้า $\tan\theta = -2$ และ $\dfrac{3\pi}{2} \lt \theta \lt 2\pi$ แล้ว $\sin\theta$ เท่ากับข้อใด""",
        choices=[r"$-\frac{2\sqrt5}{5}$", r"$\frac{2\sqrt5}{5}$", r"$-\frac{\sqrt5}{5}$", r"$\frac{\sqrt5}{5}$", r"$-\frac{2\sqrt3}{3}$"],
        answer=1,
        sol=r"""$\theta$ อยู่ในจตุภาคที่ 4: $\sin\theta \lt 0$, $\cos\theta \gt 0$
จาก $1 + \tan^{2}\theta = \sec^{2}\theta$: $\sec^{2}\theta = 1 + 4 = 5 \Rightarrow \cos\theta = \dfrac{1}{\sqrt5}$ (เลือกบวก)
$$\sin\theta = \tan\theta\cdot\cos\theta = -2\cdot\frac{1}{\sqrt5} = -\frac{2}{\sqrt5} = -\frac{2\sqrt5}{5}$$
<b>วาดสามเหลี่ยมอ้างอิง:</b> ข้ามยาว $2$ ชิดยาว $1$ ด้านตรงข้ามมุมฉาก $\sqrt5$ แล้วใส่เครื่องหมายตามจตุภาค

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"มุมสองเท่า",
        q=r"""สำหรับ $\theta$ ที่ทำให้นิยามได้ $\dfrac{\sin 2\theta}{1 + \cos 2\theta}$ เท่ากับข้อใด""",
        choices=[r"$\cot\theta$", r"$\sin\theta$", r"$2\tan\theta$", r"$\cos\theta$", r"$\tan\theta$"],
        answer=5,
        sol=r"""ใช้สูตรมุมสองเท่า $\sin 2\theta = 2\sin\theta\cos\theta$ และ $1 + \cos 2\theta = 2\cos^{2}\theta$
$$\frac{\sin 2\theta}{1 + \cos 2\theta} = \frac{2\sin\theta\cos\theta}{2\cos^{2}\theta} = \frac{\sin\theta}{\cos\theta} = \tan\theta$$
<b>สังเกต:</b> ถ้าเป็น $\dfrac{\sin 2\theta}{1 - \cos 2\theta}$ จะได้ $\cot\theta$ (ตัวลวง)

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"แอมพลิจูดและคาบ",
        q=r"""ฟังก์ชัน $y = -2\cos\dfrac{x}{3} + 1$ มีแอมพลิจูดและคาบเท่ากับข้อใดตามลำดับ""",
        choices=[r"$-2$ และ $6\pi$", r"$2$ และ $6\pi$", r"$2$ และ $\frac{2\pi}{3}$", r"$3$ และ $6\pi$", r"$2$ และ $3\pi$"],
        answer=2,
        sol=r"""สำหรับ $y = A\cos(Bx) + C$: แอมพลิจูด $= |A|$ และคาบ $= \dfrac{2\pi}{|B|}$
• $A = -2$ จึงได้แอมพลิจูด $= |-2| = 2$ (แอมพลิจูดเป็นบวกเสมอ เครื่องหมายลบแค่สะท้อนกราฟ)
• $B = \dfrac13$ จึงได้คาบ $= \dfrac{2\pi}{1/3} = 6\pi$
• $C = 1$ เป็นการเลื่อนขึ้น ไม่กระทบแอมพลิจูดและคาบ
<b>กับดัก:</b> ตัวเลือก 3 คูณแทนหาร

ตอบ ข้อ 2""",
    ),
    dict(
        level=2,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\sin\left(\arccos\left(-\dfrac12\right)\right)$ เท่ากับข้อใด""",
        choices=[r"$-\frac{\sqrt3}{2}$", r"$\frac12$", r"$\frac{\sqrt3}{2}$", r"$-\frac12$", r"$1$"],
        answer=3,
        sol=r"""เรนจ์หลักของ $\arccos$ คือ $[0, \pi]$ หามุมในช่วงนี้ที่ $\cos = -\frac12$ ได้ $\dfrac{2\pi}{3}$
$$\arccos\left(-\frac12\right) = \frac{2\pi}{3}$$
$$\sin\frac{2\pi}{3} = \frac{\sqrt3}{2}$$
<b>กับดัก:</b> ถ้าเลือกมุม $-\frac{2\pi}{3}$ หรือ $\frac{4\pi}{3}$ (นอกเรนจ์หลัก) จะได้ $-\frac{\sqrt3}{2}$ ซึ่งผิด
(ทั่วไป $\sin(\arccos x) = \sqrt{1 - x^{2}} \ge 0$)

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\arctan\dfrac12 + \arctan\dfrac13$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{4}$", r"$\frac{\pi}{3}$", r"$\frac{\pi}{6}$", r"$\frac{3\pi}{4}$", r"$\frac{\pi}{2}$"],
        answer=1,
        sol=r"""ให้ $A = \arctan\frac12$, $B = \arctan\frac13$ ทั้งคู่อยู่ใน $\left(0, \frac{\pi}{4}\right)$ จึงได้ $0 \lt A + B \lt \frac{\pi}{2}$
$$\tan(A + B) = \frac{\frac12 + \frac13}{1 - \frac16} = \frac{5/6}{5/6} = 1$$
มุมใน $\left(0, \frac{\pi}{2}\right)$ ที่ $\tan = 1$ คือ $\dfrac{\pi}{4}$
<b>หมายเหตุ:</b> ต้องระบุช่วงของ $A + B$ ก่อน เพราะ $\tan = 1$ ที่ $\frac{5\pi}{4}$ ด้วย

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"มุมสองเท่า",
        q=r"""ค่าของ $\cos^{4}\dfrac{\pi}{8} - \sin^{4}\dfrac{\pi}{8}$ เท่ากับข้อใด""",
        choices=[r"$\frac12$", r"$1$", r"$\frac{\sqrt2}{2}$", r"$\frac{\sqrt3}{2}$", r"$0$"],
        answer=3,
        sol=r"""แยกตัวประกอบแบบผลต่างกำลังสอง
$$\cos^{4}x - \sin^{4}x = (\cos^{2}x - \sin^{2}x)(\cos^{2}x + \sin^{2}x) = \cos 2x\cdot 1$$
แทน $x = \dfrac{\pi}{8}$:
$$\cos\frac{\pi}{4} = \frac{\sqrt2}{2}$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=2,
        topic=r"จำนวนคำตอบของสมการตรีโกณมิติ",
        q=r"""สมการ $\sin 2x = \dfrac12$ มีคำตอบในช่วง $[0, 2\pi)$ ทั้งหมดกี่คำตอบ""",
        choices=[r"$1$", r"$2$", r"$3$", r"$4$", r"$8$"],
        answer=4,
        sol=r"""ให้ $u = 2x$ เมื่อ $x \in [0, 2\pi)$ จะได้ $u \in [0, 4\pi)$ (สองรอบวงกลม)
$\sin u = \frac12$ มีคำตอบ $2$ ค่าต่อรอบ คือ $u = \frac{\pi}{6}, \frac{5\pi}{6}$ และรอบที่สอง $u = \frac{13\pi}{6}, \frac{17\pi}{6}$
จึงได้ $x = \dfrac{\pi}{12}, \dfrac{5\pi}{12}, \dfrac{13\pi}{12}, \dfrac{17\pi}{12}$ รวม $4$ คำตอบ
<b>กับดัก:</b> ลืมขยายช่วงของ $u$ เป็นสองรอบ จะได้แค่ $2$ คำตอบ

ตอบ ข้อ 4""",
    ),
    dict(
        level=2,
        topic=r"กฎของโคไซน์ (หามุม)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 7$, $b = 8$ และ $c = 13$ มุม $C$ มีขนาดเท่าใด""",
        choices=[r"$60^\circ$", r"$90^\circ$", r"$135^\circ$", r"$150^\circ$", r"$120^\circ$"],
        answer=5,
        sol=r"""กฎของโคไซน์ $\cos C = \dfrac{a^{2} + b^{2} - c^{2}}{2ab}$
$$\cos C = \frac{49 + 64 - 169}{2(7)(8)} = \frac{-56}{112} = -\frac12$$
$0^\circ \lt C \lt 180^\circ$ จึงได้ $C = 120^\circ$
(ด้าน $c = 13$ ยาวที่สุด มุม $C$ จึงใหญ่ที่สุด และ $\cos C \lt 0$ แสดงว่าเป็นมุมป้าน)

ตอบ ข้อ 5""",
    ),
    dict(
        level=2,
        topic=r"พื้นที่รูปสี่เหลี่ยมด้านขนาน",
        q=r"""รูปสี่เหลี่ยมด้านขนานมีด้านยาว $6$ และ $10$ หน่วย และมีมุมภายในมุมหนึ่งเท่ากับ $150^\circ$ พื้นที่ของรูปนี้เท่ากับกี่ตารางหน่วย""",
        choices=[r"$60$", r"$30$", r"$15$", r"$30\sqrt3$", r"$15\sqrt3$"],
        answer=2,
        sol=r"""เส้นทแยงมุมแบ่งสี่เหลี่ยมด้านขนานเป็นสามเหลี่ยมเท่ากันสองรูป
$$\text{พื้นที่} = 2\cdot\frac12(6)(10)\sin 150^\circ = 60\cdot\frac12 = 30$$
(สังเกต $\sin 150^\circ = \sin 30^\circ = \frac12$ มุมภายในอีกมุมคือ $30^\circ$ ให้ผลเดียวกัน)
<b>กับดัก:</b> คิดแค่สามเหลี่ยมรูปเดียวได้ $15$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"มุมสองเท่า",
        q=r"""ถ้า $\sin x + \cos x = \dfrac13$ เมื่อ $0 \lt x \lt \pi$ แล้ว $\sin 2x$ เท่ากับข้อใด""",
        choices=[r"$\frac89$", r"$\frac29$", r"$-\frac29$", r"$-\frac49$", r"$-\frac89$"],
        answer=5,
        sol=r"""ยกกำลังสองทั้งสองข้าง
$$\sin^{2}x + 2\sin x\cos x + \cos^{2}x = \frac19 \Rightarrow 1 + \sin 2x = \frac19$$
$$\sin 2x = \frac19 - 1 = -\frac89$$
(สอดคล้องกับ $x$ ในจตุภาคที่ 2 ที่ $\sin x \gt 0$, $\cos x \lt 0$ ทำให้ $\sin 2x = 2\sin x\cos x \lt 0$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"มุมสามเท่า",
        q=r"""ถ้า $\sin\theta = \dfrac13$ แล้ว $\sin 3\theta$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\frac{23}{27}$", r"$\frac{19}{27}$", r"$\frac{5}{27}$", r"$\frac{25}{27}$"],
        answer=2,
        sol=r"""สูตรมุมสามเท่า $\sin 3\theta = 3\sin\theta - 4\sin^{3}\theta$
$$\sin 3\theta = 3\cdot\frac13 - 4\cdot\frac{1}{27} = 1 - \frac{4}{27} = \frac{23}{27}$$
<b>กับดัก:</b> $\sin 3\theta \ne 3\sin\theta = 1$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"ครึ่งมุม",
        q=r"""ถ้า $\cos\theta = -\dfrac{7}{25}$ และ $\pi \lt \theta \lt \dfrac{3\pi}{2}$ แล้ว $\sin\dfrac{\theta}{2}$ เท่ากับข้อใด""",
        choices=[r"$\frac45$", r"$-\frac45$", r"$\frac35$", r"$-\frac35$", r"$\frac34$"],
        answer=1,
        sol=r"""สูตรครึ่งมุม $\sin^{2}\dfrac{\theta}{2} = \dfrac{1 - \cos\theta}{2} = \dfrac{1 + \frac{7}{25}}{2} = \dfrac{32}{50} = \dfrac{16}{25}$
จึงได้ $\sin\dfrac{\theta}{2} = \pm\dfrac45$
<b>เลือกเครื่องหมาย:</b> $\pi \lt \theta \lt \dfrac{3\pi}{2} \Rightarrow \dfrac{\pi}{2} \lt \dfrac{\theta}{2} \lt \dfrac{3\pi}{4}$ อยู่จตุภาคที่ 2 ซึ่ง $\sin$ เป็นบวก
ดังนั้น $\sin\dfrac{\theta}{2} = \dfrac45$
<b>กับดัก:</b> ใช้จตุภาคของ $\theta$ (จตุภาค 3) แทน $\frac{\theta}{2}$ จะได้ $-\frac45$

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"ผลคูณเป็นผลบวก",
        q=r"""ค่าของ $\sin 20^\circ\sin 40^\circ\sin 80^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac18$", r"$\frac{\sqrt3}{4}$", r"$\frac{\sqrt3}{8}$", r"$\frac14$", r"$\frac38$"],
        answer=3,
        sol=r"""ใช้ $2\sin A\sin B = \cos(A - B) - \cos(A + B)$ กับ $\sin 20^\circ\sin 40^\circ$
$$\sin 20^\circ\sin 40^\circ = \frac12(\cos 20^\circ - \cos 60^\circ) = \frac12\cos 20^\circ - \frac14$$
คูณด้วย $\sin 80^\circ$:
$$\frac12\cos 20^\circ\sin 80^\circ - \frac14\sin 80^\circ$$
และ $\cos 20^\circ\sin 80^\circ = \frac12(\sin 100^\circ + \sin 60^\circ) = \frac12\sin 80^\circ + \frac{\sqrt3}{4}$ (เพราะ $\sin 100^\circ = \sin 80^\circ$)
$$\frac12\left(\frac12\sin 80^\circ + \frac{\sqrt3}{4}\right) - \frac14\sin 80^\circ = \frac{\sqrt3}{8}$$
<b>สูตรลัด:</b> $\sin\theta\sin(60^\circ - \theta)\sin(60^\circ + \theta) = \frac14\sin 3\theta$ ที่ $\theta = 20^\circ$ ได้ $\frac14\sin 60^\circ = \frac{\sqrt3}{8}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"ผลบวกเป็นผลคูณ",
        q=r"""ค่าของ $\cos 20^\circ + \cos 100^\circ + \cos 140^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac12$", r"$-\frac12$", r"$1$", r"$0$", r"$\frac{\sqrt3}{2}$"],
        answer=4,
        sol=r"""ใช้ $\cos A + \cos B = 2\cos\dfrac{A+B}{2}\cos\dfrac{A-B}{2}$ กับสองพจน์หลัง
$$\cos 100^\circ + \cos 140^\circ = 2\cos 120^\circ\cos 20^\circ = 2\left(-\frac12\right)\cos 20^\circ = -\cos 20^\circ$$
รวมกับพจน์แรก: $\cos 20^\circ - \cos 20^\circ = 0$
(มุมทั้งสาม $20^\circ, 140^\circ, 260^\circ$ ห่างกัน $120^\circ$ เท่ากัน ผลบวก $\cos$ จึงเป็น $0$ และ $\cos 100^\circ = \cos 260^\circ$)

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"สมการตรีโกณมิติรูปกำลังสอง",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $2\cos^{2}x - 3\cos x + 1 = 0$ เมื่อ $0 \le x \lt 2\pi$ เท่ากับข้อใด""",
        choices=[r"$\pi$", r"$2\pi$", r"$\frac{7\pi}{3}$", r"$\frac{5\pi}{3}$", r"$3\pi$"],
        answer=2,
        sol=r"""แยกตัวประกอบโดยมอง $\cos x$ เป็นตัวแปร
$$(2\cos x - 1)(\cos x - 1) = 0 \Rightarrow \cos x = \frac12 \ \text{หรือ}\ \cos x = 1$$
• $\cos x = 1$: $x = 0$
• $\cos x = \frac12$: $x = \dfrac{\pi}{3}, \dfrac{5\pi}{3}$
ผลบวก $= 0 + \dfrac{\pi}{3} + \dfrac{5\pi}{3} = 2\pi$
<b>กับดัก:</b> ลืม $x = 0$ ไม่กระทบผลบวกในข้อนี้ แต่ถ้าถามจำนวนคำตอบต้องนับเป็น $3$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"สมการตรีโกณมิติ (ใช้มุมสองเท่า)",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\sin x = \cos 2x$ เมื่อ $0 \le x \lt 2\pi$ เท่ากับข้อใด""",
        choices=[r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$", r"$\frac{5\pi}{2}$", r"$3\pi$"],
        answer=4,
        sol=r"""เปลี่ยน $\cos 2x = 1 - 2\sin^{2}x$ ให้เหลือแต่ $\sin$
$$\sin x = 1 - 2\sin^{2}x \Rightarrow 2\sin^{2}x + \sin x - 1 = 0 \Rightarrow (2\sin x - 1)(\sin x + 1) = 0$$
• $\sin x = \frac12$: $x = \dfrac{\pi}{6}, \dfrac{5\pi}{6}$
• $\sin x = -1$: $x = \dfrac{3\pi}{2}$
ผลบวก $= \dfrac{\pi}{6} + \dfrac{5\pi}{6} + \dfrac{3\pi}{2} = \pi + \dfrac{3\pi}{2} = \dfrac{5\pi}{2}$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"ค่าสูงสุดของ a sin x + b cos x",
        q=r"""ค่าสูงสุดของฟังก์ชัน $y = 3\sin x + 4\cos x + 2$ เท่ากับข้อใด""",
        choices=[r"$9$", r"$5$", r"$7$", r"$6$", r"$3$"],
        answer=3,
        sol=r"""ทฤษฎี: $a\sin x + b\cos x = R\sin(x + \alpha)$ เมื่อ $R = \sqrt{a^{2} + b^{2}}$ จึงมีค่าอยู่ใน $[-R, R]$
$$R = \sqrt{3^{2} + 4^{2}} = 5$$
ดังนั้น $-5 + 2 \le y \le 5 + 2$ ค่าสูงสุดคือ $7$
<b>กับดัก:</b> คิดว่าค่าสูงสุดของ $3\sin x$ และ $4\cos x$ เกิดพร้อมกัน ได้ $3 + 4 + 2 = 9$ ซึ่งเป็นไปไม่ได้

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\tan\left(\arcsin\dfrac13\right)$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt2}{4}$", r"$2\sqrt2$", r"$\frac{\sqrt2}{3}$", r"$\frac13$", r"$\frac{3\sqrt2}{4}$"],
        answer=1,
        sol=r"""ให้ $\theta = \arcsin\frac13$ จึงได้ $\sin\theta = \frac13$ และ $\theta \in \left(0, \frac{\pi}{2}\right)$
$$\cos\theta = \sqrt{1 - \frac19} = \frac{2\sqrt2}{3}$$
$$\tan\theta = \frac{1/3}{2\sqrt2/3} = \frac{1}{2\sqrt2} = \frac{\sqrt2}{4}$$
<b>กับดัก:</b> ตัวเลือก $2\sqrt2$ คือ $\cot\theta$ (กลับเศษส่วน)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"เรนจ์หลักของฟังก์ชันผกผัน",
        q=r"""ค่าของ $\arcsin\left(\sin\dfrac{5\pi}{6}\right)$ เท่ากับข้อใด""",
        choices=[r"$\frac{5\pi}{6}$", r"$-\frac{\pi}{6}$", r"$-\frac{5\pi}{6}$", r"$\frac{7\pi}{6}$", r"$\frac{\pi}{6}$"],
        answer=5,
        sol=r"""คำนวณข้างในก่อน: $\sin\dfrac{5\pi}{6} = \dfrac12$
จากนั้น $\arcsin\dfrac12$ ต้องเป็นมุมในเรนจ์หลัก $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ ที่ $\sin = \frac12$ คือ $\dfrac{\pi}{6}$
<b>กับดัก:</b> $\arcsin(\sin x) = x$ จริงเฉพาะเมื่อ $x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ แต่ $\frac{5\pi}{6}$ อยู่นอกช่วง จึงตอบ $\frac{5\pi}{6}$ ไม่ได้

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"กฎของไซน์ (กรณีกำกวม)",
        q=r"""รูปสามเหลี่ยม $ABC$ ที่มีมุม $A = 30^\circ$, $a = 5$ และ $b = 8$ สามารถสร้างได้ทั้งหมดกี่รูป (ที่ไม่เท่ากันทุกประการ)""",
        choices=[r"$0$ รูป", r"$1$ รูป", r"$2$ รูป", r"$3$ รูป", r"มากมายนับไม่ถ้วน"],
        answer=3,
        sol=r"""กฎของไซน์: $\sin B = \dfrac{b\sin A}{a} = \dfrac{8\cdot\frac12}{5} = \dfrac45$
มุม $B$ ที่ $\sin B = 0.8$ มีสองค่า: $B_1 \approx 53.1^\circ$ (มุมแหลม) และ $B_2 = 180^\circ - B_1 \approx 126.9^\circ$ (มุมป้าน)
ตรวจว่ามุมรวมไม่เกิน $180^\circ$:
• $A + B_1 \approx 83.1^\circ \lt 180^\circ$ ✓
• $A + B_2 \approx 156.9^\circ \lt 180^\circ$ ✓
ใช้ได้ทั้งสองกรณี จึงสร้างได้ $2$ รูป
<b>เกณฑ์จำ:</b> มุม $A$ แหลม และ $b\sin A \lt a \lt b$ ($4 \lt 5 \lt 8$) → ได้ $2$ รูป

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"กฎของไซน์ (รัศมีวงกลมล้อมรอบ)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 6$ และมุม $A = 30^\circ$ รัศมีของวงกลมที่ล้อมรอบรูปสามเหลี่ยมนี้ยาวเท่าใด""",
        choices=[r"$3$", r"$12$", r"$6\sqrt3$", r"$3\sqrt3$", r"$6$"],
        answer=5,
        sol=r"""กฎของไซน์แบบเต็ม: $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$ เมื่อ $R$ คือรัศมีวงกลมล้อมรอบ
$$2R = \frac{6}{\sin 30^\circ} = \frac{6}{1/2} = 12 \Rightarrow R = 6$$
<b>กับดัก:</b> ลืมหารด้วย $2$ ตอบ $12$ (ซึ่งเป็นเส้นผ่านศูนย์กลาง)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"มุมก้ม",
        q=r"""ชายคนหนึ่งอยู่บนยอดประภาคารสูง $50$ เมตร มองเห็นเรือสองลำซึ่งอยู่ในแนวเส้นตรงเดียวกันกับฐานประภาคาร (อยู่ด้านเดียวกัน) เป็นมุมก้ม $45^\circ$ และ $30^\circ$ เรือทั้งสองลำอยู่ห่างกันกี่เมตร""",
        choices=[r"$50\sqrt3$", r"$50(\sqrt3 - 1)$", r"$50(\sqrt3 + 1)$", r"$100$", r"$25(\sqrt3 - 1)$"],
        answer=2,
        sol=r"""มุมก้มจากยอดเท่ากับมุมเงยจากเรือ (มุมแย้ง)
• เรือลำใกล้ (มุม $45^\circ$): ระยะจากฐาน $= \dfrac{50}{\tan 45^\circ} = 50$ เมตร
• เรือลำไกล (มุม $30^\circ$): ระยะจากฐาน $= \dfrac{50}{\tan 30^\circ} = 50\sqrt3$ เมตร
เรืออยู่ด้านเดียวกัน ระยะห่าง $= 50\sqrt3 - 50 = 50(\sqrt3 - 1) \approx 36.6$ เมตร
<b>กับดัก:</b> ถ้าอยู่คนละด้านจึงจะบวกกัน (ตัวเลือก 3)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"กราฟ คาบ และการเพิ่ม/ลด (ข้อความ)",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. $y = \sin x$ เป็นฟังก์ชันเพิ่มบนช่วง $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$
ข. คาบของ $y = \sin 2x + \cos 3x$ คือ $2\pi$
ค. คาบของ $y = |\sin x|$ คือ $\pi$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก", r"ก. และ ค. ถูกเท่านั้น"],
        answer=4,
        sol=r"""<b>ข้อ ก.</b> บนวงกลมหนึ่งหน่วย เมื่อมุมเพิ่มจาก $-\frac{\pi}{2}$ ถึง $\frac{\pi}{2}$ พิกัด $y$ เพิ่มจาก $-1$ ถึง $1$ ตลอด → ถูก (เป็นเหตุผลที่ใช้ช่วงนี้เป็นโดเมนของ $\arcsin$)
<b>ข้อ ข.</b> คาบของ $\sin 2x$ คือ $\pi$ และของ $\cos 3x$ คือ $\frac{2\pi}{3}$ คาบรวมคือ ค.ร.น. ของ $\pi$ กับ $\frac{2\pi}{3}$ ซึ่งคือ $2\pi$ ($= 2\cdot\pi = 3\cdot\frac{2\pi}{3}$) → ถูก
<b>ข้อ ค.</b> $|\sin(x + \pi)| = |-\sin x| = |\sin x|$ และไม่มีคาบที่เล็กกว่า $\pi$ → ถูก
ถูกทั้งสามข้อ

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"ผลบวกเป็นผลคูณ (เอกลักษณ์)",
        q=r"""สำหรับ $x$ ที่ทำให้นิยามได้ $\dfrac{\sin x + \sin 3x}{\cos x + \cos 3x}$ เท่ากับข้อใด""",
        choices=[r"$\tan 2x$", r"$\tan x$", r"$\cot 2x$", r"$\tan 4x$", r"$\sin 2x$"],
        answer=1,
        sol=r"""ใช้สูตรผลบวกเป็นผลคูณ
• $\sin 3x + \sin x = 2\sin\dfrac{3x + x}{2}\cos\dfrac{3x - x}{2} = 2\sin 2x\cos x$
• $\cos 3x + \cos x = 2\cos\dfrac{3x + x}{2}\cos\dfrac{3x - x}{2} = 2\cos 2x\cos x$
$$\frac{2\sin 2x\cos x}{2\cos 2x\cos x} = \frac{\sin 2x}{\cos 2x} = \tan 2x$$

ตอบ ข้อ 1""",
    ),
    dict(
        level=2,
        topic=r"มุมสองเท่า",
        q=r"""จงหาค่าของ $16\sin\dfrac{\pi}{12}\cos\dfrac{\pi}{12}$""",
        answer=4,
        sol=r"""ใช้ $2\sin\theta\cos\theta = \sin 2\theta$
$$16\sin\frac{\pi}{12}\cos\frac{\pi}{12} = 8\left(2\sin\frac{\pi}{12}\cos\frac{\pi}{12}\right) = 8\sin\frac{\pi}{6} = 8\cdot\frac12 = 4$$
(ไม่ต้องหาค่า $\sin 15^\circ$ และ $\cos 15^\circ$ แยก)

ตอบ 4""",
    ),
    dict(
        level=2,
        topic=r"ค่า tan ของมุม 15° และ 75°",
        q=r"""จงหาค่าของ $\tan^{2}15^\circ + \tan^{2}75^\circ$""",
        answer=14,
        sol=r"""หาค่า $\tan 15^\circ = \tan(45^\circ - 30^\circ) = \dfrac{1 - \frac{1}{\sqrt3}}{1 + \frac{1}{\sqrt3}} = \dfrac{\sqrt3 - 1}{\sqrt3 + 1} = 2 - \sqrt3$
และ $\tan 75^\circ = \cot 15^\circ = \dfrac{1}{2 - \sqrt3} = 2 + \sqrt3$
$$(2 - \sqrt3)^{2} + (2 + \sqrt3)^{2} = (7 - 4\sqrt3) + (7 + 4\sqrt3) = 14$$
<b>วิธีลัด:</b> $a + b = 4$, $ab = 1$ จึงได้ $a^{2} + b^{2} = (a+b)^{2} - 2ab = 16 - 2 = 14$

ตอบ 14""",
    ),
    dict(
        level=3,
        topic=r"ผลบวกค่าตรีโกณมิติ (มุมประกอบ)",
        q=r"""จงหาค่าของ $\sin^{2}1^\circ + \sin^{2}2^\circ + \sin^{2}3^\circ + \cdots + \sin^{2}89^\circ$""",
        answer=44.5,
        sol=r"""ใช้ $\sin(90^\circ - \theta) = \cos\theta$ จับคู่พจน์หัวท้าย
$$\sin^{2}k^\circ + \sin^{2}(90 - k)^\circ = \sin^{2}k^\circ + \cos^{2}k^\circ = 1$$
จับคู่ $(1^\circ, 89^\circ), (2^\circ, 88^\circ), \ldots, (44^\circ, 46^\circ)$ ได้ $44$ คู่ รวม $44$
เหลือพจน์กลาง $\sin^{2}45^\circ = \left(\frac{\sqrt2}{2}\right)^{2} = \frac12$
ผลรวม $= 44 + 0.5 = 44.5$

ตอบ 44.5""",
    ),
    dict(
        level=3,
        topic=r"กฎของโคไซน์ (หาด้าน)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 7$, $b = 3$ และมุม $A = 60^\circ$ จงหาความยาวด้าน $c$""",
        answer=8,
        sol=r"""กฎของโคไซน์ที่มุม $A$: $a^{2} = b^{2} + c^{2} - 2bc\cos A$
$$49 = 9 + c^{2} - 2(3)c\cdot\frac12 = 9 + c^{2} - 3c$$
$$c^{2} - 3c - 40 = 0 \Rightarrow (c - 8)(c + 5) = 0$$
ความยาวต้องเป็นบวก จึงได้ $c = 8$
<b>ตรวจ:</b> $9 + 64 - 2(3)(8)\frac12 = 73 - 24 = 49$ ✓

ตอบ 8""",
    ),
    dict(
        level=3,
        topic=r"ค่าสูงสุด/ต่ำสุดรูปกำลังสอง",
        q=r"""ให้ $M$ และ $m$ เป็นค่าสูงสุดและค่าต่ำสุดของฟังก์ชัน $f(x) = 2\sin^{2}x + 4\cos x$ ตามลำดับ จงหาค่าของ $M - m$""",
        answer=8,
        sol=r"""เปลี่ยน $\sin^{2}x = 1 - \cos^{2}x$ ให้ $c = \cos x$ โดย $-1 \le c \le 1$
$$f = 2(1 - c^{2}) + 4c = -2c^{2} + 4c + 2 = -2(c - 1)^{2} + 4$$
พาราโบลาคว่ำ จุดยอดที่ $c = 1$ (อยู่ในช่วง) → $M = 4$
ค่าต่ำสุดอยู่ที่ปลายช่วงที่ห่างจุดยอดที่สุด คือ $c = -1$:
$$m = -2(-2)^{2} + 4 = -4$$
$$M - m = 4 - (-4) = 8$$

ตอบ 8""",
    ),
]
