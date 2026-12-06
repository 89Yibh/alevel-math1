# -*- coding: utf-8 -*-
SET = 3
QUESTIONS = [
    dict(
        level=3,
        topic=r"แทนเจนต์ของผลบวกมุม",
        q=r"""ค่าของ $\tan 20^\circ + \tan 25^\circ + \tan 20^\circ\tan 25^\circ$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\sqrt3$", r"$2$", r"$\frac{1}{\sqrt3}$", r"$0$"],
        answer=1,
        sol=r"""สังเกต $20^\circ + 25^\circ = 45^\circ$ และ $\tan 45^\circ = 1$
$$\tan(20^\circ + 25^\circ) = \frac{\tan 20^\circ + \tan 25^\circ}{1 - \tan 20^\circ\tan 25^\circ} = 1$$
คูณไขว้: $\tan 20^\circ + \tan 25^\circ = 1 - \tan 20^\circ\tan 25^\circ$
ย้ายข้าง: $\tan 20^\circ + \tan 25^\circ + \tan 20^\circ\tan 25^\circ = 1$
<b>สูตรจำ:</b> ถ้า $A + B = 45^\circ$ แล้ว $(1 + \tan A)(1 + \tan B) = 2$

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"ค่าตรีโกณมิติของ 36° และ 72°",
        q=r"""ค่าของ $\cos 36^\circ - \cos 72^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt5}{4}$", r"$\frac14$", r"$\frac{\sqrt5 - 1}{4}$", r"$\frac12$", r"$1$"],
        answer=4,
        sol=r"""ให้ $x = \cos 36^\circ - \cos 72^\circ$ และ $y = \cos 36^\circ\cos 72^\circ$
<b>หา $y$:</b> คูณด้วย $\sin 36^\circ$ แล้วใช้มุมสองเท่าซ้ำ
$$y\sin 36^\circ = \tfrac12\sin 72^\circ\cos 72^\circ = \tfrac14\sin 144^\circ = \tfrac14\sin 36^\circ \Rightarrow y = \tfrac14$$
<b>หา $x$:</b> ใช้ $\cos 72^\circ = 2\cos^{2}36^\circ - 1$ และ $\cos 36^\circ = 1 - 2\sin^{2}18^\circ = 1 - 2\cos^{2}72^\circ$
$$x = (1 - 2\cos^{2}72^\circ) - (2\cos^{2}36^\circ - 1) = 2 - 2(\cos^{2}36^\circ + \cos^{2}72^\circ)$$
$$= 2 - 2\left[x^{2} + 2y\right] = 2 - 2x^{2} - 1 \Rightarrow 2x^{2} + x - 1 = 0 \Rightarrow (2x - 1)(x + 1) = 0$$
เพราะ $x \gt 0$ จึงได้ $x = \frac12$
<b>ตรวจด้วยค่าที่รู้:</b> $\cos 36^\circ = \frac{1 + \sqrt5}{4}$, $\cos 72^\circ = \frac{\sqrt5 - 1}{4}$ ผลต่าง $= \frac24 = \frac12$ ✓

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"เอกลักษณ์กำลังสูง",
        q=r"""ถ้า $\sin 2x = \dfrac23$ แล้ว $\sin^{6}x + \cos^{6}x$ เท่ากับข้อใด""",
        choices=[r"$\frac13$", r"$\frac23$", r"$\frac59$", r"$\frac79$", r"$\frac12$"],
        answer=2,
        sol=r"""ใช้ $a^{3} + b^{3} = (a + b)^{3} - 3ab(a + b)$ กับ $a = \sin^{2}x$, $b = \cos^{2}x$ ซึ่ง $a + b = 1$
$$\sin^{6}x + \cos^{6}x = 1 - 3\sin^{2}x\cos^{2}x = 1 - \frac34(2\sin x\cos x)^{2} = 1 - \frac34\sin^{2}2x$$
แทน $\sin 2x = \frac23$:
$$1 - \frac34\cdot\frac49 = 1 - \frac13 = \frac23$$

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"มุมสองเท่าในรูป tan",
        q=r"""ถ้า $\tan\theta = 3$ แล้ว $\sin 2\theta + \cos 2\theta$ เท่ากับข้อใด""",
        choices=[r"$\frac75$", r"$\frac15$", r"$-\frac75$", r"$\frac35$", r"$-\frac15$"],
        answer=5,
        sol=r"""ใช้สูตรมุมสองเท่าในรูป $\tan$ (ไม่ต้องรู้จตุภาค)
$$\sin 2\theta = \frac{2\tan\theta}{1 + \tan^{2}\theta} = \frac{6}{10} = \frac35,\qquad \cos 2\theta = \frac{1 - \tan^{2}\theta}{1 + \tan^{2}\theta} = \frac{-8}{10} = -\frac45$$
$$\sin 2\theta + \cos 2\theta = \frac35 - \frac45 = -\frac15$$
<b>กับดัก:</b> ใช้ $\cos 2\theta = +\frac45$ ได้ $\frac75$

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\cos\left(\arctan\dfrac34 - \arcsin\dfrac{5}{13}\right)$ เท่ากับข้อใด""",
        choices=[r"$\frac{33}{65}$", r"$\frac{16}{65}$", r"$\frac{63}{65}$", r"$\frac{56}{65}$", r"$\frac{48}{65}$"],
        answer=3,
        sol=r"""ให้ $A = \arctan\frac34$ และ $B = \arcsin\frac{5}{13}$ ทั้งคู่เป็นมุมแหลม
• $\tan A = \frac34$ → สามเหลี่ยม $3$-$4$-$5$: $\sin A = \frac35$, $\cos A = \frac45$
• $\sin B = \frac{5}{13}$ → สามเหลี่ยม $5$-$12$-$13$: $\cos B = \frac{12}{13}$
$$\cos(A - B) = \cos A\cos B + \sin A\sin B = \frac45\cdot\frac{12}{13} + \frac35\cdot\frac{5}{13} = \frac{48 + 15}{65} = \frac{63}{65}$$
<b>กับดัก:</b> ใช้เครื่องหมายลบ (สูตรของ $\cos(A+B)$) ได้ $\frac{33}{65}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\arctan 2 + \arctan 3$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{4}$", r"$-\frac{\pi}{4}$", r"$\frac{\pi}{2}$", r"$\frac{5\pi}{4}$", r"$\frac{3\pi}{4}$"],
        answer=5,
        sol=r"""ให้ $A = \arctan 2$, $B = \arctan 3$ เพราะ $2, 3 \gt 1$ จึงได้ $\frac{\pi}{4} \lt A, B \lt \frac{\pi}{2}$ ดังนั้น $\frac{\pi}{2} \lt A + B \lt \pi$
$$\tan(A + B) = \frac{2 + 3}{1 - 6} = -1$$
มุมในช่วง $\left(\frac{\pi}{2}, \pi\right)$ ที่ $\tan = -1$ คือ $\dfrac{3\pi}{4}$
<b>กับดัก:</b> ตอบ $\arctan(-1) = -\frac{\pi}{4}$ ทันที โดยไม่ดูช่วงของ $A + B$ (ผลบวกของมุมบวกจะติดลบไม่ได้)

ตอบ ข้อ 5""",
    ),
    dict(
        level=3,
        topic=r"สมการ a sin x + b cos x = c",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\sin x + \sqrt3\cos x = 1$ เมื่อ $0 \le x \lt 2\pi$ เท่ากับข้อใด""",
        choices=[r"$2\pi$", r"$\frac{7\pi}{3}$", r"$\frac{5\pi}{2}$", r"$\frac{8\pi}{3}$", r"$3\pi$"],
        answer=2,
        sol=r"""หารด้วย $R = \sqrt{1 + 3} = 2$
$$\frac12\sin x + \frac{\sqrt3}{2}\cos x = \frac12 \Rightarrow \sin\left(x + \frac{\pi}{3}\right) = \frac12$$
ให้ $u = x + \frac{\pi}{3}$ ซึ่งอยู่ในช่วง $\left[\frac{\pi}{3}, \frac{7\pi}{3}\right)$
$\sin u = \frac12$ ในช่วงนี้: $u = \frac{5\pi}{6}$ หรือ $u = \frac{\pi}{6} + 2\pi = \frac{13\pi}{6}$
จึงได้ $x = \frac{5\pi}{6} - \frac{\pi}{3} = \frac{\pi}{2}$ และ $x = \frac{13\pi}{6} - \frac{\pi}{3} = \frac{11\pi}{6}$
ผลบวก $= \frac{\pi}{2} + \frac{11\pi}{6} = \frac{14\pi}{6} = \frac{7\pi}{3}$
<b>ตรวจ:</b> $x = \frac{\pi}{2}$: $1 + 0 = 1$ ✓ ; $x = \frac{11\pi}{6}$: $-\frac12 + \sqrt3\cdot\frac{\sqrt3}{2} = 1$ ✓

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"สมการ cos A = cos B",
        q=r"""สมการ $\cos 3x = \cos x$ มีคำตอบในช่วง $[0, \pi]$ ทั้งหมดกี่คำตอบ""",
        choices=[r"$2$", r"$4$", r"$3$", r"$5$", r"$6$"],
        answer=3,
        sol=r"""ใช้ $\cos A - \cos B = -2\sin\dfrac{A + B}{2}\sin\dfrac{A - B}{2}$
$$\cos 3x - \cos x = -2\sin 2x\sin x = 0$$
• $\sin x = 0$: $x = 0, \pi$
• $\sin 2x = 0$: $2x = 0, \pi, 2\pi \Rightarrow x = 0, \frac{\pi}{2}, \pi$
รวมคำตอบไม่ซ้ำ: $\left\{0, \frac{\pi}{2}, \pi\right\}$ มี $3$ คำตอบ
<b>กับดัก:</b> นับ $0$ และ $\pi$ ซ้ำ จะได้ $5$

ตอบ ข้อ 3""",
    ),
    dict(
        level=3,
        topic=r"กฎของไซน์ (กรณีกำกวม)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 2$, $b = \sqrt6$ และมุม $A = 45^\circ$ ผลบวกของค่าที่เป็นไปได้ทั้งหมดของมุม $C$ เท่ากับข้อใด""",
        choices=[r"$90^\circ$", r"$75^\circ$", r"$15^\circ$", r"$105^\circ$", r"$120^\circ$"],
        answer=1,
        sol=r"""กฎของไซน์: $\sin B = \dfrac{b\sin A}{a} = \dfrac{\sqrt6\cdot\frac{\sqrt2}{2}}{2} = \dfrac{\sqrt{12}}{4} = \dfrac{\sqrt3}{2}$
จึงได้ $B = 60^\circ$ หรือ $B = 120^\circ$ ตรวจ $A + B \lt 180^\circ$ ได้ทั้งคู่ ($105^\circ$ และ $165^\circ$)
• $B = 60^\circ$: $C = 180^\circ - 45^\circ - 60^\circ = 75^\circ$
• $B = 120^\circ$: $C = 180^\circ - 45^\circ - 120^\circ = 15^\circ$
ผลบวกค่า $C$ ทั้งหมด $= 75^\circ + 15^\circ = 90^\circ$
<b>กับดัก:</b> ลืมกรณีมุมป้าน ($a \lt b$ จึงเกิดกรณีกำกวมได้)

ตอบ ข้อ 1""",
    ),
    dict(
        level=3,
        topic=r"กฎของไซน์และโคไซน์",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $\sin A : \sin B : \sin C = 3 : 5 : 7$ ค่าโคไซน์ของมุมที่ใหญ่ที่สุดเท่ากับข้อใด""",
        choices=[r"$\frac12$", r"$-\frac14$", r"$-\frac{\sqrt3}{2}$", r"$-\frac12$", r"$-\frac17$"],
        answer=4,
        sol=r"""จากกฎของไซน์ $a : b : c = \sin A : \sin B : \sin C = 3 : 5 : 7$ ให้ $a = 3k$, $b = 5k$, $c = 7k$
มุมที่ใหญ่ที่สุดอยู่ตรงข้ามด้านที่ยาวที่สุด คือมุม $C$
$$\cos C = \frac{a^{2} + b^{2} - c^{2}}{2ab} = \frac{9 + 25 - 49}{2(3)(5)} = \frac{-15}{30} = -\frac12$$
(มุม $C = 120^\circ$)

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"รัศมีวงกลมแนบใน",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 8$, $c = 5$ และมุม $B = 60^\circ$ รัศมีของวงกลมแนบในรูปสามเหลี่ยมนี้ยาวเท่าใด""",
        choices=[r"$2\sqrt3$", r"$\sqrt3$", r"$\frac{5\sqrt3}{3}$", r"$\frac{7\sqrt3}{3}$", r"$2$"],
        answer=2,
        sol=r"""<b>หาด้าน $b$:</b> $b^{2} = 64 + 25 - 2(8)(5)\cos 60^\circ = 89 - 40 = 49 \Rightarrow b = 7$
<b>หาพื้นที่:</b> $\dfrac12 ac\sin B = \dfrac12(8)(5)\dfrac{\sqrt3}{2} = 10\sqrt3$
<b>ครึ่งเส้นรอบรูป:</b> $s = \dfrac{8 + 7 + 5}{2} = 10$
รัศมีวงกลมแนบใน $r = \dfrac{\text{พื้นที่}}{s} = \dfrac{10\sqrt3}{10} = \sqrt3$
(ตัวลวง $\frac{7\sqrt3}{3}$ คือรัศมีวงกลมล้อมรอบ $R = \frac{b}{2\sin B}$)

ตอบ ข้อ 2""",
    ),
    dict(
        level=3,
        topic=r"มุมเงยในสามมิติ",
        q=r"""เสาธงตั้งตรงที่จุด $O$ บนพื้นราบ จุด $A$ อยู่ทางทิศใต้ของ $O$ และมองเห็นยอดเสาเป็นมุมเงย $45^\circ$ ส่วนจุด $B$ อยู่ทางทิศตะวันออกของ $O$ และมองเห็นยอดเสาเป็นมุมเงย $30^\circ$
ถ้า $A$ และ $B$ อยู่ห่างกัน $100$ เมตร เสาธงสูงกี่เมตร""",
        choices=[r"$25$", r"$50\sqrt3$", r"$50$", r"$\frac{100}{3}$", r"$25\sqrt3$"],
        answer=3,
        sol=r"""ให้เสาสูง $h$ เมตร
• จาก $A$: $OA = \dfrac{h}{\tan 45^\circ} = h$
• จาก $B$: $OB = \dfrac{h}{\tan 30^\circ} = h\sqrt3$
ทิศใต้กับทิศตะวันออกตั้งฉากกัน มุม $AOB = 90^\circ$ ใช้พีทาโกรัส
$$OA^{2} + OB^{2} = AB^{2} \Rightarrow h^{2} + 3h^{2} = 100^{2} \Rightarrow 4h^{2} = 10000 \Rightarrow h = 50$$
<b>กับดัก:</b> คิดว่า $A, O, B$ อยู่ในแนวเส้นตรงเดียวกันแล้วบวกระยะ

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ผลคูณโคไซน์แบบมุมสองเท่า",
        q=r"""ค่าของ $\cos\dfrac{\pi}{7}\cos\dfrac{2\pi}{7}\cos\dfrac{4\pi}{7}$ เท่ากับข้อใด""",
        choices=[r"$\frac18$", r"$-\frac14$", r"$\frac14$", r"$-\frac18$", r"$0$"],
        answer=4,
        sol=r"""ให้ $P$ เป็นผลคูณ และ $\theta = \frac{\pi}{7}$ คูณทั้งสองข้างด้วย $8\sin\theta$ แล้วใช้ $2\sin u\cos u = \sin 2u$ ซ้ำ ๆ
$$8\sin\theta\,P = 4\sin 2\theta\cos 2\theta\cos 4\theta = 2\sin 4\theta\cos 4\theta = \sin 8\theta$$
$\sin 8\theta = \sin\frac{8\pi}{7} = \sin\left(\pi + \frac{\pi}{7}\right) = -\sin\frac{\pi}{7}$
$$8\sin\theta\,P = -\sin\theta \Rightarrow P = -\frac18$$
<b>ตรวจเครื่องหมาย:</b> $\cos\frac{4\pi}{7} \lt 0$ (มุมเกิน $90^\circ$) ส่วนอีกสองตัวบวก ผลคูณจึงติดลบ ✓

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ผลคูณ tan แบบมุมสามเท่า",
        q=r"""ค่าของ $\tan 10^\circ\tan 50^\circ\tan 70^\circ$ เท่ากับข้อใด""",
        choices=[r"$\sqrt3$", r"$1$", r"$\frac12$", r"$3$", r"$\frac{\sqrt3}{3}$"],
        answer=5,
        sol=r"""ใช้เอกลักษณ์ $\tan\theta\tan(60^\circ - \theta)\tan(60^\circ + \theta) = \tan 3\theta$ กับ $\theta = 10^\circ$
($60^\circ - 10^\circ = 50^\circ$, $60^\circ + 10^\circ = 70^\circ$)
$$\tan 10^\circ\tan 50^\circ\tan 70^\circ = \tan 30^\circ = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}$$
<b>ที่มาของเอกลักษณ์:</b> $\tan(60^\circ - \theta)\tan(60^\circ + \theta) = \dfrac{3 - \tan^{2}\theta}{1 - 3\tan^{2}\theta}$ คูณด้วย $\tan\theta$ ได้ $\dfrac{3\tan\theta - \tan^{3}\theta}{1 - 3\tan^{2}\theta} = \tan 3\theta$

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"ผลบวกเป็นผลคูณ",
        q=r"""ถ้า $\sin A + \sin B = \dfrac12$ และ $\cos A + \cos B = \dfrac{\sqrt3}{2}$ แล้ว $\cos(A + B)$ เท่ากับข้อใด""",
        choices=[r"$\frac12$", r"$-\frac12$", r"$\frac{\sqrt3}{2}$", r"$0$", r"$-\frac{\sqrt3}{2}$"],
        answer=1,
        sol=r"""ใช้สูตรผลบวกเป็นผลคูณ
$$\sin A + \sin B = 2\sin\tfrac{A+B}{2}\cos\tfrac{A-B}{2},\qquad \cos A + \cos B = 2\cos\tfrac{A+B}{2}\cos\tfrac{A-B}{2}$$
หารกัน (ตัวประกอบ $2\cos\frac{A-B}{2}$ ไม่เป็นศูนย์ เพราะผลบวก $\cos$ ไม่เป็นศูนย์):
$$\tan\frac{A+B}{2} = \frac{1/2}{\sqrt3/2} = \frac{1}{\sqrt3}$$
ใช้สูตร $\cos 2u = \dfrac{1 - \tan^{2}u}{1 + \tan^{2}u}$ กับ $u = \frac{A+B}{2}$:
$$\cos(A + B) = \frac{1 - \frac13}{1 + \frac13} = \frac{2/3}{4/3} = \frac12$$

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"จำนวนคำตอบของสมการตรีโกณมิติ",
        q=r"""สมการ $\sin 3x = \sin x$ มีคำตอบในช่วง $[0, 2\pi]$ ทั้งหมดกี่คำตอบ""",
        choices=[r"$5$", r"$6$", r"$8$", r"$7$", r"$4$"],
        answer=4,
        sol=r"""ใช้ $\sin A - \sin B = 2\cos\dfrac{A+B}{2}\sin\dfrac{A-B}{2}$
$$\sin 3x - \sin x = 2\cos 2x\sin x = 0$$
• $\sin x = 0$: $x = 0, \pi, 2\pi$ ($3$ คำตอบ)
• $\cos 2x = 0$: $2x \in \left\{\frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}, \frac{7\pi}{2}\right\} \Rightarrow x = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}$ ($4$ คำตอบ)
สองกลุ่มไม่ซ้ำกัน รวม $7$ คำตอบ
<b>กับดัก:</b> ช่วงปิด $[0, 2\pi]$ ต้องนับทั้ง $0$ และ $2\pi$ และถ้าหารด้วย $\sin x$ จะทำคำตอบหาย

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ค่าสูงสุดโดยแทนตัวแปร sin x + cos x",
        q=r"""ค่าสูงสุดของฟังก์ชัน $f(x) = \sin x\cos x + \sin x + \cos x$ เท่ากับข้อใด""",
        choices=[r"$\frac12 + \sqrt2$", r"$\sqrt2$", r"$1 + \sqrt2$", r"$\frac32$", r"$2$"],
        answer=1,
        sol=r"""ให้ $t = \sin x + \cos x = \sqrt2\sin\left(x + \frac{\pi}{4}\right)$ จึงได้ $-\sqrt2 \le t \le \sqrt2$
และ $t^{2} = 1 + 2\sin x\cos x \Rightarrow \sin x\cos x = \dfrac{t^{2} - 1}{2}$
$$f = \frac{t^{2} - 1}{2} + t = \frac12(t + 1)^{2} - 1$$
พาราโบลาหงาย จุดยอดที่ $t = -1$ บนช่วง $[-\sqrt2, \sqrt2]$ ค่าสูงสุดอยู่ที่ปลาย $t = \sqrt2$ (ไกลจุดยอดกว่า)
$$f_{\max} = \frac{2 - 1}{2} + \sqrt2 = \frac12 + \sqrt2$$
<b>กับดัก:</b> คิดว่าแต่ละพจน์มีค่าสูงสุดพร้อมกันได้ ตอบ $\frac12 + 2$ หรือ $1 + \sqrt2$

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"กฎของโคไซน์ (หามุมจากความสัมพันธ์ของด้าน)",
        q=r"""รูปสามเหลี่ยม $ABC$ มีความยาวด้านสอดคล้องกับ $(b + c)^{2} - a^{2} = 3bc$ มุม $A$ มีขนาดเท่าใด""",
        choices=[r"$30^\circ$", r"$45^\circ$", r"$120^\circ$", r"$90^\circ$", r"$60^\circ$"],
        answer=5,
        sol=r"""กระจาย: $b^{2} + 2bc + c^{2} - a^{2} = 3bc \Rightarrow b^{2} + c^{2} - a^{2} = bc$
จากกฎของโคไซน์
$$\cos A = \frac{b^{2} + c^{2} - a^{2}}{2bc} = \frac{bc}{2bc} = \frac12$$
$0^\circ \lt A \lt 180^\circ$ จึงได้ $A = 60^\circ$
<b>กับดัก:</b> ถ้ากระจายผิดเป็น $b^{2} + c^{2} - a^{2} = -bc$ จะได้ $120^\circ$

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"ฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""ค่าของ $\tan\left(2\arctan\dfrac13 - \dfrac{\pi}{4}\right)$ เท่ากับข้อใด""",
        choices=[r"$\frac17$", r"$7$", r"$-\frac17$", r"$-7$", r"$\frac13$"],
        answer=3,
        sol=r"""ให้ $\alpha = \arctan\frac13$ จึงได้ $\tan\alpha = \frac13$
<b>มุมสองเท่า:</b> $\tan 2\alpha = \dfrac{2\cdot\frac13}{1 - \frac19} = \dfrac{2/3}{8/9} = \dfrac34$
<b>ผลต่างมุม:</b>
$$\tan\left(2\alpha - \frac{\pi}{4}\right) = \frac{\tan 2\alpha - 1}{1 + \tan 2\alpha} = \frac{\frac34 - 1}{1 + \frac34} = \frac{-1/4}{7/4} = -\frac17$$

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"มุมเงยและมุมก้ม",
        q=r"""จากดาดฟ้าตึกสูง $30$ เมตร มองเห็นยอดหอคอยเป็นมุมเงย $30^\circ$ และมองเห็นโคนหอคอยเป็นมุมก้ม $45^\circ$ หอคอยสูงกี่เมตร""",
        choices=[r"$30\sqrt3$", r"$30 + 10\sqrt3$", r"$40\sqrt3$", r"$60$", r"$30 + 30\sqrt3$"],
        answer=2,
        sol=r"""<b>หาระยะห่างระหว่างตึกกับหอคอย ($d$):</b> มุมก้ม $45^\circ$ ไปที่โคนหอคอย ซึ่งต่ำกว่าระดับสายตา $30$ เมตร
$$\tan 45^\circ = \frac{30}{d} \Rightarrow d = 30 \text{ เมตร}$$
<b>ส่วนของหอคอยที่สูงกว่าดาดฟ้า:</b> $d\tan 30^\circ = \dfrac{30}{\sqrt3} = 10\sqrt3$ เมตร
ความสูงหอคอย $= 30 + 10\sqrt3 \approx 47.3$ เมตร
<b>กับดัก:</b> ลืมบวกความสูงของตึกส่วนล่าง หรือใช้ $\tan 60^\circ$

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"สมการ tan x + cot x",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\tan x + \cot x = 4$ เมื่อ $0 \lt x \lt \pi$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{3}$", r"$\frac{5\pi}{12}$", r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{2\pi}{3}$"],
        answer=3,
        sol=r"""รวมเศษส่วน
$$\tan x + \cot x = \frac{\sin^{2}x + \cos^{2}x}{\sin x\cos x} = \frac{1}{\sin x\cos x} = \frac{2}{\sin 2x}$$
จึงได้ $\dfrac{2}{\sin 2x} = 4 \Rightarrow \sin 2x = \dfrac12$
$x \in (0, \pi) \Rightarrow 2x \in (0, 2\pi)$: $2x = \frac{\pi}{6}, \frac{5\pi}{6} \Rightarrow x = \frac{\pi}{12}, \frac{5\pi}{12}$
(ทั้งสองค่าทำให้ $\tan, \cot$ นิยาม)
ผลบวก $= \dfrac{\pi}{12} + \dfrac{5\pi}{12} = \dfrac{\pi}{2}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"อสมการตรีโกณมิติ",
        q=r"""เซตคำตอบของอสมการ $2\cos^{2}x + 3\sin x - 3 \gt 0$ เมื่อ $0 \le x \le 2\pi$ คือข้อใด""",
        choices=[r"$\left(\frac{\pi}{6}, \frac{5\pi}{6}\right)$", r"$\left[\frac{\pi}{6}, \frac{5\pi}{6}\right]$", r"$\left(0, \frac{\pi}{6}\right) \cup \left(\frac{5\pi}{6}, \pi\right)$", r"$\left(\frac{\pi}{6}, \frac{\pi}{2}\right)$", r"$\left(\frac{\pi}{6}, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \frac{5\pi}{6}\right)$"],
        answer=5,
        sol=r"""แทน $\cos^{2}x = 1 - \sin^{2}x$ ให้ $s = \sin x$
$$2 - 2s^{2} + 3s - 3 \gt 0 \Rightarrow 2s^{2} - 3s + 1 \lt 0 \Rightarrow (2s - 1)(s - 1) \lt 0 \Rightarrow \frac12 \lt s \lt 1$$
บน $[0, 2\pi]$: $\sin x \gt \frac12$ เมื่อ $\frac{\pi}{6} \lt x \lt \frac{5\pi}{6}$ และต้องตัดจุดที่ $\sin x = 1$ คือ $x = \frac{\pi}{2}$
เซตคำตอบ $\left(\frac{\pi}{6}, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \frac{5\pi}{6}\right)$
<b>ตรวจ:</b> $x = \frac{\pi}{2}$: $0 + 3 - 3 = 0$ ไม่มากกว่า $0$ จึงต้องตัดออก (ตัวเลือก 1 ผิด)

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"หาค่า tan จากผลต่าง sin - cos",
        q=r"""ถ้า $\sin x - \cos x = \dfrac15$ และ $0 \lt x \lt \pi$ แล้ว $\tan x$ เท่ากับข้อใด""",
        choices=[r"$\frac43$", r"$\frac34$", r"$-\frac34$", r"$-\frac43$", r"$\frac{24}{7}$"],
        answer=1,
        sol=r"""ยกกำลังสอง: $1 - 2\sin x\cos x = \frac{1}{25} \Rightarrow \sin x\cos x = \frac{12}{25}$
จึงได้ $(\sin x + \cos x)^{2} = 1 + \frac{24}{25} = \frac{49}{25}$
เพราะ $\sin x\cos x \gt 0$ และ $0 \lt x \lt \pi$ ($\sin x \gt 0$) จึงได้ $\cos x \gt 0$ ด้วย ดังนั้น $\sin x + \cos x = \frac75$
แก้ระบบ: $\sin x - \cos x = \frac15$ และ $\sin x + \cos x = \frac75$ ได้ $\sin x = \frac45$, $\cos x = \frac35$
$$\tan x = \frac{4/5}{3/5} = \frac43$$
<b>กับดัก:</b> ตัวเลือก $\frac{24}{7}$ คือ $\tan 2x$

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"สมบัติฟังก์ชันตรีโกณมิติผกผัน (ข้อความ)",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. $\arcsin x + \arccos x = \dfrac{\pi}{2}$ สำหรับทุก $x \in [-1, 1]$
ข. $\arctan x + \arctan\dfrac{1}{x} = \dfrac{\pi}{2}$ สำหรับทุกจำนวนจริง $x \ne 0$
ค. $\cos(\arcsin x) = \sqrt{1 - x^{2}}$ สำหรับทุก $x \in [-1, 1]$
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ก. และ ค. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก", r"ค. ถูกเท่านั้น"],
        answer=2,
        sol=r"""<b>ข้อ ก.</b> ให้ $\theta = \arcsin x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ จะได้ $\frac{\pi}{2} - \theta \in [0, \pi]$ และ $\cos\left(\frac{\pi}{2} - \theta\right) = \sin\theta = x$ จึงได้ $\arccos x = \frac{\pi}{2} - \theta$ → ถูก
<b>ข้อ ข.</b> ลอง $x = -1$: $\arctan(-1) + \arctan(-1) = -\frac{\pi}{4} - \frac{\pi}{4} = -\frac{\pi}{2} \ne \frac{\pi}{2}$ → ผิด (จริงเฉพาะ $x \gt 0$)
<b>ข้อ ค.</b> $\theta = \arcsin x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ ทำให้ $\cos\theta \ge 0$ จึงได้ $\cos\theta = \sqrt{1 - \sin^{2}\theta} = \sqrt{1 - x^{2}}$ → ถูก
ถูกเฉพาะ ก. และ ค.

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"เรนจ์ของฟังก์ชันตรีโกณมิติ",
        q=r"""เรนจ์ของฟังก์ชัน $f(x) = \cos 2x + 2\sin x$ คือข้อใด""",
        choices=[r"$[-3, 1]$", r"$\left[-1, \frac32\right]$", r"$[-3, 3]$", r"$\left[-3, \frac32\right]$", r"$\left[1, \frac32\right]$"],
        answer=4,
        sol=r"""ใช้ $\cos 2x = 1 - 2\sin^{2}x$ ให้ $s = \sin x \in [-1, 1]$
$$f = 1 - 2s^{2} + 2s = -2\left(s - \frac12\right)^{2} + \frac32$$
พาราโบลาคว่ำ จุดยอด $s = \frac12$ อยู่ในช่วง → ค่าสูงสุด $\frac32$
ค่าต่ำสุดที่ปลายซึ่งไกลจุดยอดกว่า คือ $s = -1$: $f = -2\cdot\frac94 + \frac32 = -3$
(ปลาย $s = 1$ ให้ $f = 1$ ไม่ใช่ค่าต่ำสุด)
$f$ ต่อเนื่อง จึงได้ทุกค่าระหว่างนั้น เรนจ์คือ $\left[-3, \frac32\right]$

ตอบ ข้อ 4""",
    ),
    dict(
        level=3,
        topic=r"กฎของโคไซน์ (การเดินทาง)",
        q=r"""เรือลำหนึ่งแล่นจากท่าเรือไปทางทิศเหนือ $6$ กิโลเมตร แล้วเลี้ยวไปในทิศทำมุม $60^\circ$ ไปทางตะวันออกของทิศเหนือ (ทิศ N$60^\circ$E) อีก $10$ กิโลเมตร ขณะนั้นเรืออยู่ห่างจากท่าเรือกี่กิโลเมตร""",
        answer=14,
        sol=r"""ให้ท่าเรือ $O$ จุดเลี้ยว $P$ และจุดสุดท้าย $Q$
ที่จุด $P$: แนว $PO$ ชี้ไปทางใต้ แนว $PQ$ ทำมุม $60^\circ$ จากทิศเหนือ มุม $OPQ = 180^\circ - 60^\circ = 120^\circ$
กฎของโคไซน์:
$$OQ^{2} = 6^{2} + 10^{2} - 2(6)(10)\cos 120^\circ = 36 + 100 + 60 = 196$$
$$OQ = 14 \text{ กิโลเมตร}$$
<b>กับดัก:</b> ใช้มุม $60^\circ$ ที่จุดเลี้ยวจะได้ $\sqrt{76}$ ซึ่งผิด

ตอบ 14""",
    ),
    dict(
        level=3,
        topic=r"ผลคูณโคไซน์",
        q=r"""จงหาค่าของ $8\cos 20^\circ\cos 40^\circ\cos 80^\circ$""",
        answer=1,
        sol=r"""คูณและหารด้วย $\sin 20^\circ$ แล้วใช้ $2\sin u\cos u = \sin 2u$ ซ้ำ
$$8\sin 20^\circ\cos 20^\circ\cos 40^\circ\cos 80^\circ = 4\sin 40^\circ\cos 40^\circ\cos 80^\circ = 2\sin 80^\circ\cos 80^\circ = \sin 160^\circ$$
และ $\sin 160^\circ = \sin 20^\circ$ จึงได้
$$8\cos 20^\circ\cos 40^\circ\cos 80^\circ = \frac{\sin 160^\circ}{\sin 20^\circ} = 1$$

ตอบ 1""",
    ),
    dict(
        level=4,
        topic=r"กฎของโคไซน์และมุมสองเท่า",
        q=r"""รูปสามเหลี่ยมมีด้านยาว $4, 5$ และ $6$ หน่วย ให้ $\alpha$ เป็นมุมที่เล็กที่สุด และ $\beta$ เป็นมุมที่ใหญ่ที่สุด จงหาค่าของ $\dfrac{\beta}{\alpha}$""",
        answer=2,
        sol=r"""มุมเล็กสุดอยู่ตรงข้ามด้าน $4$ และมุมใหญ่สุดอยู่ตรงข้ามด้าน $6$
$$\cos\alpha = \frac{5^{2} + 6^{2} - 4^{2}}{2(5)(6)} = \frac{45}{60} = \frac34,\qquad \cos\beta = \frac{4^{2} + 5^{2} - 6^{2}}{2(4)(5)} = \frac{5}{40} = \frac18$$
ตรวจมุมสองเท่าของ $\alpha$:
$$\cos 2\alpha = 2\cos^{2}\alpha - 1 = 2\cdot\frac{9}{16} - 1 = \frac18 = \cos\beta$$
ทั้ง $2\alpha$ และ $\beta$ อยู่ใน $(0^\circ, 180^\circ)$ ซึ่ง $\cos$ เป็นหนึ่งต่อหนึ่ง จึงได้ $\beta = 2\alpha$
ดังนั้น $\dfrac{\beta}{\alpha} = 2$

ตอบ 2""",
    ),
    dict(
        level=4,
        topic=r"จำนวนคำตอบของสมการตรีโกณมิติ",
        q=r"""จงหาจำนวนคำตอบของสมการ $\sin x\cos x\cos 2x = \dfrac18$ ในช่วง $[0, 2\pi]$""",
        answer=8,
        sol=r"""ใช้มุมสองเท่าสองครั้ง
$$\sin x\cos x\cos 2x = \frac12\sin 2x\cos 2x = \frac14\sin 4x$$
สมการกลายเป็น $\sin 4x = \dfrac12$
เมื่อ $x \in [0, 2\pi]$ จะได้ $4x \in [0, 8\pi]$ คือ $4$ รอบวงกลม
ในแต่ละรอบ $\sin u = \frac12$ มี $2$ คำตอบ ($u = \frac{\pi}{6}, \frac{5\pi}{6}$ บวก $2k\pi$) และไม่มีคำตอบตรงปลายช่วง
รวม $4 \times 2 = 8$ คำตอบ

ตอบ 8""",
    ),
    dict(
        level=4,
        topic=r"มุมเงยที่เป็นมุมประกอบกัน",
        q=r"""จุด $A$ และ $B$ อยู่บนพื้นราบด้านเดียวกันของเสาต้นหนึ่ง โดยห่างจากโคนเสา $9$ เมตร และ $16$ เมตร ตามลำดับ ถ้ามุมเงยจาก $A$ และ $B$ ไปยังยอดเสารวมกันได้ $90^\circ$ เสาต้นนี้สูงกี่เมตร""",
        answer=12,
        sol=r"""ให้เสาสูง $h$ และมุมเงยจาก $A$ เป็น $\alpha$ จาก $B$ เป็น $90^\circ - \alpha$
$$\tan\alpha = \frac{h}{9},\qquad \tan(90^\circ - \alpha) = \cot\alpha = \frac{h}{16}$$
คูณกัน: $\tan\alpha\cot\alpha = 1 = \dfrac{h}{9}\cdot\dfrac{h}{16}$
$$h^{2} = 144 \Rightarrow h = 12 \text{ เมตร}$$
(ความสูงเป็นค่าเฉลี่ยเรขาคณิตของระยะทั้งสอง $\sqrt{9\cdot 16}$)

ตอบ 12""",
    ),
]
