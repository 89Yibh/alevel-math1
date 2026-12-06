# -*- coding: utf-8 -*-
SET = 4
QUESTIONS = [
    dict(
        level=4,
        topic=r"ผลคูณไซน์",
        q=r"""ค่าของ $\sin 10^\circ\sin 30^\circ\sin 50^\circ\sin 70^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac18$", r"$\frac{1}{32}$", r"$\frac{1}{16}$", r"$\frac{\sqrt3}{16}$", r"$\frac14$"],
        answer=3,
        sol=r"""เปลี่ยนเป็นโคไซน์: $\sin 10^\circ = \cos 80^\circ$, $\sin 50^\circ = \cos 40^\circ$, $\sin 70^\circ = \cos 20^\circ$ และ $\sin 30^\circ = \frac12$
$$\text{ค่าที่ต้องการ} = \frac12\cos 20^\circ\cos 40^\circ\cos 80^\circ$$
คูณและหารด้วย $8\sin 20^\circ$ แล้วใช้ $2\sin u\cos u = \sin 2u$ สามครั้ง
$$8\sin 20^\circ\cos 20^\circ\cos 40^\circ\cos 80^\circ = \sin 160^\circ = \sin 20^\circ \Rightarrow \cos 20^\circ\cos 40^\circ\cos 80^\circ = \frac18$$
ดังนั้นค่าที่ต้องการ $= \frac12\cdot\frac18 = \frac{1}{16}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ค่า sin 18°",
        q=r"""ค่าของ $\sin 18^\circ$ เท่ากับข้อใด""",
        choices=[r"$\frac{\sqrt5 + 1}{4}$", r"$\frac{\sqrt5 - 1}{2}$", r"$\frac{\sqrt3 - 1}{4}$", r"$\frac{\sqrt{10 - 2\sqrt5}}{4}$", r"$\frac{\sqrt5 - 1}{4}$"],
        answer=5,
        sol=r"""ให้ $\theta = 18^\circ$ จะได้ $5\theta = 90^\circ$ หรือ $2\theta = 90^\circ - 3\theta$
ดังนั้น $\sin 2\theta = \cos 3\theta$
$$2\sin\theta\cos\theta = 4\cos^{3}\theta - 3\cos\theta$$
หารด้วย $\cos\theta \ne 0$: $2\sin\theta = 4\cos^{2}\theta - 3 = 4(1 - \sin^{2}\theta) - 3 = 1 - 4\sin^{2}\theta$
ให้ $s = \sin\theta$: $4s^{2} + 2s - 1 = 0 \Rightarrow s = \dfrac{-2 \pm \sqrt{4 + 16}}{8} = \dfrac{-1 \pm \sqrt5}{4}$
$\sin 18^\circ \gt 0$ จึงได้ $\sin 18^\circ = \dfrac{\sqrt5 - 1}{4} \approx 0.309$
(ตัวเลือก 1 คือ $\cos 36^\circ$, ตัวเลือก 4 คือ $\sin 36^\circ$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"เอกลักษณ์ sec และ tan",
        q=r"""ถ้า $\sec\theta + \tan\theta = 2$ แล้ว $\sin\theta$ เท่ากับข้อใด""",
        choices=[r"$\frac45$", r"$\frac35$", r"$\frac12$", r"$\frac34$", r"$\frac54$"],
        answer=2,
        sol=r"""จากเอกลักษณ์ $\sec^{2}\theta - \tan^{2}\theta = 1$ แยกตัวประกอบ
$$(\sec\theta + \tan\theta)(\sec\theta - \tan\theta) = 1 \Rightarrow \sec\theta - \tan\theta = \frac12$$
แก้ระบบกับ $\sec\theta + \tan\theta = 2$:
$$\sec\theta = \frac54,\qquad \tan\theta = \frac34$$
$$\sin\theta = \tan\theta\cos\theta = \frac{\tan\theta}{\sec\theta} = \frac{3/4}{5/4} = \frac35$$

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"กรณีเท่ากับของ a sin x + b cos x",
        q=r"""ถ้า $3\sin x + 4\cos x = 5$ แล้ว $\tan x$ เท่ากับข้อใด""",
        choices=[r"$\frac43$", r"$-\frac34$", r"$1$", r"$\frac34$", r"$\frac54$"],
        answer=4,
        sol=r"""ค่าสูงสุดของ $3\sin x + 4\cos x$ คือ $\sqrt{9 + 16} = 5$ จึงเป็นกรณีที่เกิดค่าสูงสุดพอดี
เขียน $3\sin x + 4\cos x = 5\left(\frac35\sin x + \frac45\cos x\right) = 5\cos(x - \alpha)$ เมื่อ $\cos\alpha = \frac45$, $\sin\alpha = \frac35$
ได้ $\cos(x - \alpha) = 1 \Rightarrow x = \alpha + 2k\pi$ จึงได้ $\sin x = \frac35$, $\cos x = \frac45$
$$\tan x = \frac{3/5}{4/5} = \frac34$$
<b>อีกวิธี (โคชี):</b> $(3\sin x + 4\cos x)^{2} \le (3^2 + 4^2)(\sin^2 x + \cos^2 x) = 25$ เท่ากับเมื่อ $\frac{\sin x}{3} = \frac{\cos x}{4}$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"เรนจ์หลักของ arccos",
        q=r"""ค่าของ $\arccos(\cos 10)$ (เมื่อ $10$ หน่วยเป็นเรเดียน) เท่ากับข้อใด""",
        choices=[r"$4\pi - 10$", r"$10 - 2\pi$", r"$10 - 3\pi$", r"$3\pi - 10$", r"$10$"],
        answer=1,
        sol=r"""ต้องหามุม $\theta \in [0, \pi]$ ที่ $\cos\theta = \cos 10$
ใช้สมบัติ $\cos(2k\pi - x) = \cos x$ และ $\cos(x - 2k\pi) = \cos x$
• $10 - 2\pi \approx 3.717$ อยู่นอก $[0, \pi]$ (เกิน $\pi \approx 3.142$)
• $4\pi - 10 \approx 12.566 - 10 = 2.566$ อยู่ใน $[0, \pi]$ ✓ และ $\cos(4\pi - 10) = \cos(-10) = \cos 10$
ดังนั้น $\arccos(\cos 10) = 4\pi - 10$
<b>กับดัก:</b> $10 - 3\pi \approx 0.575$ อยู่ในช่วงก็จริง แต่ $\cos(10 - 3\pi) = -\cos 10$ ผิดเครื่องหมาย

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"สมการตรีโกณมิติ",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $2\sin^{2}x + \sin^{2}2x = 2$ เมื่อ $0 \le x \le \pi$ เท่ากับข้อใด""",
        choices=[r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$", r"$\frac{5\pi}{4}$", r"$\frac{3\pi}{4}$"],
        answer=2,
        sol=r"""ย้ายข้าง: $\sin^{2}2x = 2 - 2\sin^{2}x = 2\cos^{2}x$
และ $\sin^{2}2x = 4\sin^{2}x\cos^{2}x$
$$4\sin^{2}x\cos^{2}x - 2\cos^{2}x = 0 \Rightarrow 2\cos^{2}x\,(2\sin^{2}x - 1) = 0$$
• $\cos x = 0$: $x = \dfrac{\pi}{2}$
• $\sin^{2}x = \frac12$: บน $[0, \pi]$ มี $\sin x = \frac{\sqrt2}{2}$ ได้ $x = \dfrac{\pi}{4}, \dfrac{3\pi}{4}$
ผลบวก $= \dfrac{\pi}{4} + \dfrac{\pi}{2} + \dfrac{3\pi}{4} = \dfrac{3\pi}{2}$
<b>กับดัก:</b> หารด้วย $\cos^2 x$ จะทำให้ $x = \frac{\pi}{2}$ หายไป

ตอบ ข้อ 2""",
    ),
    dict(
        level=4,
        topic=r"กฎของโคไซน์ (ชนิดของสามเหลี่ยม)",
        q=r"""รูปสามเหลี่ยม $ABC$ มีความยาวด้านสอดคล้องกับ $a = 2b\cos C$ ข้อใดจริงเสมอ""",
        choices=[r"$A = 90^\circ$", r"$a = b$", r"$a = c$", r"$b = c$", r"$C = 60^\circ$"],
        answer=4,
        sol=r"""แทน $\cos C$ ด้วยกฎของโคไซน์ $\cos C = \dfrac{a^{2} + b^{2} - c^{2}}{2ab}$
$$a = 2b\cdot\frac{a^{2} + b^{2} - c^{2}}{2ab} = \frac{a^{2} + b^{2} - c^{2}}{a}$$
$$a^{2} = a^{2} + b^{2} - c^{2} \Rightarrow b^{2} = c^{2} \Rightarrow b = c$$
สามเหลี่ยมเป็นหน้าจั่วที่มี $b = c$ (มุม $B = C$)
<b>อีกวิธี:</b> สูตรภาพฉาย $a = b\cos C + c\cos B$ เทียบกับ $a = 2b\cos C$ ได้ $b\cos C = c\cos B$ ซึ่งนำไปสู่ $\sin(B - C) = 0$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"เส้นแบ่งครึ่งมุม (พื้นที่สามเหลี่ยม)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $AB = 5$, $AC = 8$ และมุม $A = 60^\circ$ ถ้า $AD$ เป็นเส้นแบ่งครึ่งมุม $A$ โดย $D$ อยู่บน $BC$ แล้ว $AD$ ยาวเท่าใด""",
        choices=[r"$\frac{40\sqrt3}{13}$", r"$\frac{20\sqrt3}{13}$", r"$\frac{40}{13}$", r"$7$", r"$\frac{13\sqrt3}{6}$"],
        answer=1,
        sol=r"""ใช้พื้นที่: พื้นที่ $\triangle ABC$ = พื้นที่ $\triangle ABD$ + พื้นที่ $\triangle ADC$ โดยแต่ละมุมย่อยที่ $A$ เท่ากับ $30^\circ$
$$\frac12(5)(8)\sin 60^\circ = \frac12(5)(AD)\sin 30^\circ + \frac12(8)(AD)\sin 30^\circ$$
$$10\sqrt3 = \frac{AD}{4}(5 + 8) = \frac{13\,AD}{4} \Rightarrow AD = \frac{40\sqrt3}{13}$$
<b>สูตรทั่วไป:</b> $AD = \dfrac{2bc\cos\frac{A}{2}}{b + c}$
(ตัวเลือก $7$ คือความยาว $BC$)

ตอบ ข้อ 1""",
    ),
    dict(
        level=4,
        topic=r"จำนวนจุดตัดของกราฟ",
        q=r"""สมการ $\sin x = \log x$ (ลอการิทึมฐาน $10$) มีคำตอบที่เป็นจำนวนจริงทั้งหมดกี่คำตอบ""",
        choices=[r"$1$", r"$2$", r"$4$", r"$10$", r"$3$"],
        answer=5,
        sol=r"""ต้องมี $x \gt 0$ และเพราะ $\sin x \le 1$ จึงต้องมี $\log x \le 1$ คือ $0 \lt x \le 10$
พิจารณาเป็นช่วง ($\pi \approx 3.14$, $2\pi \approx 6.28$, $3\pi \approx 9.42$):
• $0 \lt x \lt 1$: $\log x \lt 0 \lt \sin x$ ไม่ตัด
• $[1, \pi]$: ที่ $x = \frac{\pi}{2}$ $\sin = 1 \gt \log\frac{\pi}{2} \approx 0.2$ และที่ $x = \pi$ $\sin = 0 \lt \log\pi \approx 0.5$ ตัด $1$ ครั้ง (บน $\left[1, \frac{\pi}{2}\right]$ ได้ $\sin x \ge 0.84 \gt \log x$ และบน $\left[\frac{\pi}{2}, \pi\right]$ $\sin$ ลดขณะที่ $\log$ เพิ่ม จึงตัดได้ครั้งเดียว)
• $(\pi, 2\pi)$: $\sin x \lt 0 \lt \log x$ ไม่ตัด
• $[2\pi, 3\pi]$: $\sin$ ขึ้นจาก $0$ ถึง $1$ ที่ $x = \frac{5\pi}{2} \approx 7.85$ ซึ่ง $\log 7.85 \approx 0.89 \lt 1$ แล้วลงถึง $0$ ขณะที่ $\log x \approx 0.8$–$0.97$ จึงตัด $2$ ครั้ง
• $(3\pi, 10]$: $\sin x \lt 0$ ไม่ตัด
รวม $1 + 2 = 3$ คำตอบ

ตอบ ข้อ 5""",
    ),
    dict(
        level=4,
        topic=r"ผลบวกโคไซน์ของมุมในสามเหลี่ยม",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 3$, $b = 5$ และ $c = 7$ ค่าของ $\cos A + \cos B + \cos C$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$\frac32$", r"$\frac{17}{14}$", r"$\frac{13}{14}$", r"$\frac{15}{14}$"],
        answer=3,
        sol=r"""ใช้กฎของโคไซน์ทีละมุม
$$\cos A = \frac{25 + 49 - 9}{2(5)(7)} = \frac{65}{70} = \frac{13}{14},\quad \cos B = \frac{9 + 49 - 25}{2(3)(7)} = \frac{33}{42} = \frac{11}{14}$$
$$\cos C = \frac{9 + 25 - 49}{2(3)(5)} = -\frac12 = -\frac{7}{14}$$
รวม: $\dfrac{13 + 11 - 7}{14} = \dfrac{17}{14}$
<b>ตรวจด้วยเอกลักษณ์</b> $\cos A + \cos B + \cos C = 1 + \frac{r}{R}$: พื้นที่ $= \frac{15\sqrt3}{4}$, $s = 7.5$ ได้ $r = \frac{\sqrt3}{2}$ และ $R = \frac{7}{\sqrt3}$ จึงได้ $1 + \frac{3}{14} = \frac{17}{14}$ ✓

ตอบ ข้อ 3""",
    ),
    dict(
        level=4,
        topic=r"ครึ่งมุม (tan π/8)",
        q=r"""ค่าของ $\tan^{2}\dfrac{\pi}{8} + \cot^{2}\dfrac{\pi}{8}$ เท่ากับข้อใด""",
        choices=[r"$4$", r"$2\sqrt2$", r"$8$", r"$6$", r"$4\sqrt2$"],
        answer=4,
        sol=r"""สูตรครึ่งมุม $\tan\dfrac{\theta}{2} = \dfrac{1 - \cos\theta}{\sin\theta}$ กับ $\theta = \dfrac{\pi}{4}$
$$\tan\frac{\pi}{8} = \frac{1 - \frac{\sqrt2}{2}}{\frac{\sqrt2}{2}} = \sqrt2 - 1,\qquad \cot\frac{\pi}{8} = \frac{1}{\sqrt2 - 1} = \sqrt2 + 1$$
$$(\sqrt2 - 1)^{2} + (\sqrt2 + 1)^{2} = (3 - 2\sqrt2) + (3 + 2\sqrt2) = 6$$
<b>อีกวิธี:</b> $\tan^{2}u + \cot^{2}u = (\tan u + \cot u)^{2} - 2 = \left(\frac{2}{\sin 2u}\right)^{2} - 2 = \frac{4}{1/2} - 2 = 6$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ผลบวก arctan สามพจน์",
        q=r"""ค่าของ $\arctan\dfrac12 + \arctan\dfrac15 + \arctan\dfrac18$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{4}$", r"$\frac{\pi}{3}$", r"$\frac{\pi}{6}$", r"$\frac{\pi}{2}$", r"$\frac{3\pi}{4}$"],
        answer=1,
        sol=r"""รวมทีละคู่ด้วย $\tan(A + B) = \dfrac{\tan A + \tan B}{1 - \tan A\tan B}$
<b>คู่แรก:</b> $\dfrac{\frac12 + \frac15}{1 - \frac{1}{10}} = \dfrac{7/10}{9/10} = \dfrac79$
<b>รวมพจน์ที่สาม:</b> $\dfrac{\frac79 + \frac18}{1 - \frac{7}{72}} = \dfrac{65/72}{65/72} = 1$
แต่ละมุมเป็นบวกและน้อยกว่า $\arctan\frac12 \lt \frac{\pi}{6}$ ผลบวกจึงอยู่ใน $\left(0, \frac{\pi}{2}\right)$ มุมที่ $\tan = 1$ คือ $\dfrac{\pi}{4}$

ตอบ ข้อ 1""",
    ),
    dict(
        level=5,
        topic=r"สมการตรีโกณมิติ (ผลบวกเป็นผลคูณ)",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\sin x + \sin 2x + \sin 3x = 0$ เมื่อ $0 \le x \le \pi$ เท่ากับข้อใด""",
        choices=[r"$\frac{3\pi}{2}$", r"$\frac{7\pi}{6}$", r"$\frac{13\pi}{6}$", r"$2\pi$", r"$\frac{5\pi}{2}$"],
        answer=3,
        sol=r"""จับคู่ $\sin x + \sin 3x = 2\sin 2x\cos x$
$$2\sin 2x\cos x + \sin 2x = \sin 2x\,(2\cos x + 1) = 0$$
• $\sin 2x = 0$: $2x \in \{0, \pi, 2\pi\} \Rightarrow x = 0, \frac{\pi}{2}, \pi$
• $\cos x = -\frac12$: บน $[0, \pi]$ ได้ $x = \frac{2\pi}{3}$
ผลบวก $= 0 + \frac{\pi}{2} + \pi + \frac{2\pi}{3} = \frac{3\pi + 6\pi + 4\pi}{6} = \frac{13\pi}{6}$
<b>กับดัก:</b> ลืมปลายช่วง $x = \pi$ จะได้ $\frac{7\pi}{6}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"ค่าต่ำสุดของนิพจน์ตรีโกณมิติ",
        q=r"""ค่าต่ำสุดของ $\left(\sin x + \dfrac{1}{\sin x}\right)^{2} + \left(\cos x + \dfrac{1}{\cos x}\right)^{2}$ เมื่อ $0 \lt x \lt \dfrac{\pi}{2}$ เท่ากับข้อใด""",
        choices=[r"$8$", r"$9$", r"$4$", r"$5$", r"$10$"],
        answer=2,
        sol=r"""กระจายกำลังสอง
$$\sin^{2}x + 2 + \frac{1}{\sin^{2}x} + \cos^{2}x + 2 + \frac{1}{\cos^{2}x} = 5 + \frac{1}{\sin^{2}x} + \frac{1}{\cos^{2}x}$$
และ $\dfrac{1}{\sin^{2}x} + \dfrac{1}{\cos^{2}x} = \dfrac{\cos^{2}x + \sin^{2}x}{\sin^{2}x\cos^{2}x} = \dfrac{4}{\sin^{2}2x} \ge 4$
(เพราะ $\sin^{2}2x \le 1$ เท่ากับเมื่อ $x = \frac{\pi}{4}$)
ค่าต่ำสุด $= 5 + 4 = 9$
<b>กับดัก:</b> ใช้ AM–GM แยกแต่ละวงเล็บ ($\ge 2$ แต่ละตัว ได้ $8$) แต่เครื่องหมายเท่ากับต้องการ $\sin x = 1$ และ $\cos x = 1$ พร้อมกัน ซึ่งเป็นไปไม่ได้

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"เอกลักษณ์ tan ในรูปสามเหลี่ยม",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $\tan A : \tan B : \tan C = 1 : 2 : 3$ ค่าของ $\tan A\tan B\tan C$ เท่ากับข้อใด""",
        choices=[r"$1$", r"$2$", r"$3$", r"$36$", r"$6$"],
        answer=5,
        sol=r"""ในรูปสามเหลี่ยม (ที่ไม่มีมุมฉาก) $A + B + C = \pi$ จะได้เอกลักษณ์
$$\tan A + \tan B + \tan C = \tan A\tan B\tan C$$
(มาจาก $\tan C = -\tan(A + B) = -\dfrac{\tan A + \tan B}{1 - \tan A\tan B}$)
ให้ $\tan A = k$, $\tan B = 2k$, $\tan C = 3k$:
$$6k = 6k^{3} \Rightarrow k^{2} = 1 \Rightarrow k = \pm 1$$
ถ้า $k = -1$ ทุกมุมจะเป็นมุมป้าน ซึ่งเป็นไปไม่ได้ จึงได้ $k = 1$
$$\tan A\tan B\tan C = 1\cdot 2\cdot 3 = 6$$
(มุมจริงคือ $45^\circ$, $\approx 63.4^\circ$, $\approx 71.6^\circ$ รวม $180^\circ$ ✓)

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"สมการฟังก์ชันตรีโกณมิติผกผัน",
        q=r"""คำตอบของสมการ $\arctan 2x + \arctan 3x = \dfrac{\pi}{4}$ คือข้อใด""",
        choices=[r"$-1$", r"$\frac16$ และ $-1$", r"$\frac13$", r"$-\frac16$", r"$\frac16$"],
        answer=5,
        sol=r"""ใส่ $\tan$ ทั้งสองข้าง
$$\frac{2x + 3x}{1 - 6x^{2}} = 1 \Rightarrow 6x^{2} + 5x - 1 = 0 \Rightarrow (6x - 1)(x + 1) = 0$$
ได้ $x = \frac16$ หรือ $x = -1$ ต้อง<b>ตรวจกลับ</b> เพราะการใส่ $\tan$ อาจเพิ่มคำตอบเกิน
• $x = \frac16$: $\arctan\frac13 + \arctan\frac12 = \frac{\pi}{4}$ ✓ (ทั้งคู่บวก)
• $x = -1$: $\arctan(-2) + \arctan(-3)$ เป็นผลบวกของมุมลบ ได้ $-\frac{3\pi}{4} \ne \frac{\pi}{4}$ ✗
คำตอบคือ $x = \frac16$ เท่านั้น

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"คาบ ค่าสูงสุด และจำนวนคำตอบ (ข้อความ)",
        q=r"""พิจารณาข้อความต่อไปนี้
ก. คาบของฟังก์ชัน $y = \sin^{4}x + \cos^{4}x$ คือ $\dfrac{\pi}{2}$
ข. ค่าสูงสุดของ $y = \sin x + \cos 2x$ คือ $\dfrac98$
ค. สมการ $\sin x = 2\cos x$ มีคำตอบในช่วง $[0, 2\pi)$ จำนวน $2$ คำตอบ
ข้อใดถูกต้อง""",
        choices=[r"ก. ถูกเท่านั้น", r"ข. ถูกเท่านั้น", r"ก. ข. และ ค. ถูก", r"ก. และ ข. ถูกเท่านั้น", r"ข. และ ค. ถูกเท่านั้น"],
        answer=3,
        sol=r"""<b>ข้อ ก.</b> $\sin^{4}x + \cos^{4}x = 1 - 2\sin^{2}x\cos^{2}x = 1 - \frac12\sin^{2}2x = 1 - \frac{1 - \cos 4x}{4} = \frac34 + \frac14\cos 4x$ มีคาบ $\frac{2\pi}{4} = \frac{\pi}{2}$ → ถูก
<b>ข้อ ข.</b> ให้ $s = \sin x$: $y = s + 1 - 2s^{2} = -2\left(s - \frac14\right)^{2} + \frac98$ จุดยอด $s = \frac14 \in [-1, 1]$ ค่าสูงสุด $\frac98$ → ถูก
<b>ข้อ ค.</b> $\cos x \ne 0$ (ถ้า $\cos x = 0$ จะได้ $\sin x = \pm 1 \ne 0$) จึงหารได้ $\tan x = 2$ มีคำตอบในจตุภาค 1 และ 3 รวม $2$ คำตอบ → ถูก
ถูกทั้งสามข้อ

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"มุมเงยในสามมิติ",
        q=r"""หอคอยตั้งตรงที่จุด $O$ ชายคนหนึ่งยืนที่จุด $A$ ซึ่งอยู่ทางทิศใต้ของหอคอย มองเห็นยอดหอคอยเป็นมุมเงย $60^\circ$ จากนั้นเดินไปทางทิศตะวันออก $200$ เมตรถึงจุด $B$ มองเห็นยอดหอคอยเป็นมุมเงย $30^\circ$ หอคอยสูงกี่เมตร""",
        choices=[r"$100\sqrt3$", r"$50\sqrt3$", r"$100$", r"$50\sqrt6$", r"$100\sqrt6$"],
        answer=4,
        sol=r"""ให้หอคอยสูง $h$
• $OA = \dfrac{h}{\tan 60^\circ} = \dfrac{h}{\sqrt3}$
• $OB = \dfrac{h}{\tan 30^\circ} = h\sqrt3$
$A$ อยู่ทางใต้ของ $O$ และ $B$ อยู่ทางตะวันออกของ $A$ จึงได้มุม $OAB = 90^\circ$
$$OB^{2} = OA^{2} + AB^{2} \Rightarrow 3h^{2} = \frac{h^{2}}{3} + 200^{2} \Rightarrow \frac{8h^{2}}{3} = 40000 \Rightarrow h^{2} = 15000$$
$$h = \sqrt{15000} = 50\sqrt6 \approx 122.5 \text{ เมตร}$$
<b>กับดัก:</b> มุมฉากอยู่ที่ $A$ ไม่ใช่ที่ $O$

ตอบ ข้อ 4""",
    ),
    dict(
        level=5,
        topic=r"ผลบวกโคไซน์ (มุม 2π/7)",
        q=r"""ค่าของ $\cos\dfrac{2\pi}{7} + \cos\dfrac{4\pi}{7} + \cos\dfrac{6\pi}{7}$ เท่ากับข้อใด""",
        choices=[r"$-\frac12$", r"$\frac12$", r"$0$", r"$-1$", r"$-\frac18$"],
        answer=1,
        sol=r"""ให้ $S$ เป็นผลบวก และ $\theta = \frac{\pi}{7}$ คูณด้วย $2\sin\theta$ แล้วใช้ $2\sin\theta\cos k\theta = \sin(k+1)\theta - \sin(k-1)\theta$
$$2\sin\theta\,S = (\sin 3\theta - \sin\theta) + (\sin 5\theta - \sin 3\theta) + (\sin 7\theta - \sin 5\theta)$$
หักล้างกันเหลือ $\sin 7\theta - \sin\theta = \sin\pi - \sin\frac{\pi}{7} = -\sin\theta$
$$2\sin\theta\,S = -\sin\theta \Rightarrow S = -\frac12$$

ตอบ ข้อ 1""",
    ),
    dict(
        level=5,
        topic=r"สมการกำลังสี่",
        q=r"""ผลบวกของคำตอบทั้งหมดของสมการ $\sin^{4}x + \cos^{4}x = \dfrac58$ เมื่อ $0 \le x \lt \pi$ เท่ากับข้อใด""",
        choices=[r"$\pi$", r"$2\pi$", r"$\frac{3\pi}{2}$", r"$\frac{5\pi}{2}$", r"$3\pi$"],
        answer=2,
        sol=r"""$\sin^{4}x + \cos^{4}x = (\sin^{2}x + \cos^{2}x)^{2} - 2\sin^{2}x\cos^{2}x = 1 - \frac12\sin^{2}2x$
$$1 - \frac12\sin^{2}2x = \frac58 \Rightarrow \sin^{2}2x = \frac34 \Rightarrow \sin 2x = \pm\frac{\sqrt3}{2}$$
$x \in [0, \pi) \Rightarrow 2x \in [0, 2\pi)$: $2x = \frac{\pi}{3}, \frac{2\pi}{3}, \frac{4\pi}{3}, \frac{5\pi}{3}$
จึงได้ $x = \frac{\pi}{6}, \frac{\pi}{3}, \frac{2\pi}{3}, \frac{5\pi}{6}$
ผลบวก $= \frac{\pi + 2\pi + 4\pi + 5\pi}{6} = 2\pi$
<b>กับดัก:</b> ลืมกรณี $\sin 2x = -\frac{\sqrt3}{2}$ จะได้ $\frac{\pi}{2}$

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"ผลบวกมุมจากค่า tan",
        q=r"""กำหนดให้ $\alpha, \beta$ เป็นมุมแหลม ซึ่ง $\tan\alpha = \dfrac17$ และ $\tan\beta = \dfrac13$ ค่าของ $\alpha + 2\beta$ เท่ากับข้อใด""",
        choices=[r"$\frac{\pi}{4}$", r"$\frac{\pi}{3}$", r"$\frac{\pi}{2}$", r"$\frac{3\pi}{4}$", r"$\frac{\pi}{6}$"],
        answer=1,
        sol=r"""<b>มุมสองเท่า:</b> $\tan 2\beta = \dfrac{2\cdot\frac13}{1 - \frac19} = \dfrac34$
<b>ผลบวก:</b> $\tan(\alpha + 2\beta) = \dfrac{\frac17 + \frac34}{1 - \frac17\cdot\frac34} = \dfrac{25/28}{25/28} = 1$
<b>ระบุช่วง:</b> $\tan\beta = \frac13 \lt \frac{1}{\sqrt3}$ จึงได้ $\beta \lt \frac{\pi}{6}$ และ $2\beta \lt \frac{\pi}{3}$; $\tan\alpha = \frac17 \lt \frac{1}{\sqrt3}$ จึงได้ $\alpha \lt \frac{\pi}{6}$
ดังนั้น $0 \lt \alpha + 2\beta \lt \frac{\pi}{2}$ และมุมที่ $\tan = 1$ คือ $\dfrac{\pi}{4}$

ตอบ ข้อ 1""",
    ),
    dict(
        level=5,
        topic=r"ผลคูณไซน์ (มุม π/14)",
        q=r"""ค่าของ $\sin\dfrac{\pi}{14}\sin\dfrac{3\pi}{14}\sin\dfrac{5\pi}{14}$ เท่ากับข้อใด""",
        choices=[r"$\frac14$", r"$\frac18$", r"$\frac{1}{16}$", r"$\frac{\sqrt7}{8}$", r"$\frac{\sqrt7}{16}$"],
        answer=2,
        sol=r"""ใช้ $\sin\theta = \cos\left(\frac{\pi}{2} - \theta\right)$:
$\sin\frac{\pi}{14} = \cos\frac{6\pi}{14} = \cos\frac{3\pi}{7}$, $\sin\frac{3\pi}{14} = \cos\frac{2\pi}{7}$, $\sin\frac{5\pi}{14} = \cos\frac{\pi}{7}$
ผลคูณ $= \cos\frac{\pi}{7}\cos\frac{2\pi}{7}\cos\frac{3\pi}{7}$ และ $\cos\frac{3\pi}{7} = -\cos\frac{4\pi}{7}$
หา $P = \cos\frac{\pi}{7}\cos\frac{2\pi}{7}\cos\frac{4\pi}{7}$: คูณด้วย $8\sin\frac{\pi}{7}$ ได้ $\sin\frac{8\pi}{7} = -\sin\frac{\pi}{7}$ จึงได้ $P = -\frac18$
ดังนั้นค่าที่ต้องการ $= -P = \frac18$

ตอบ ข้อ 2""",
    ),
    dict(
        level=5,
        topic=r"กฎของไซน์และโคไซน์ (นิพจน์มุม)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 2$, $b = 3$ และ $c = 4$ ค่าของ $\dfrac{\sin(A - B)}{\sin C}$ เท่ากับข้อใด""",
        choices=[r"$\frac{5}{16}$", r"$-\frac14$", r"$\frac14$", r"$-\frac59$", r"$-\frac{5}{16}$"],
        answer=5,
        sol=r"""กระจาย $\sin(A - B) = \sin A\cos B - \cos A\sin B$ แล้วหารด้วย $\sin C$ ใช้กฎของไซน์ $\dfrac{\sin A}{\sin C} = \dfrac ac$, $\dfrac{\sin B}{\sin C} = \dfrac bc$
$$\frac{\sin(A - B)}{\sin C} = \frac{a\cos B - b\cos A}{c}$$
แทนกฎของโคไซน์: $a\cos B = \dfrac{a^{2} + c^{2} - b^{2}}{2c}$, $b\cos A = \dfrac{b^{2} + c^{2} - a^{2}}{2c}$
$$\frac{a\cos B - b\cos A}{c} = \frac{2a^{2} - 2b^{2}}{2c^{2}} = \frac{a^{2} - b^{2}}{c^{2}} = \frac{4 - 9}{16} = -\frac{5}{16}$$
(ค่าเป็นลบสมเหตุสมผล เพราะ $a \lt b$ ทำให้ $A \lt B$)

ตอบ ข้อ 5""",
    ),
    dict(
        level=5,
        topic=r"กฎของโคไซน์ (ทิศทางการเดินเรือ)",
        q=r"""เรือสองลำออกจากท่าพร้อมกัน ลำแรกแล่นในทิศ N$10^\circ$E ด้วยอัตราเร็ว $20$ กิโลเมตรต่อชั่วโมง ลำที่สองแล่นในทิศ S$50^\circ$E ด้วยอัตราเร็ว $15$ กิโลเมตรต่อชั่วโมง เมื่อผ่านไป $2$ ชั่วโมง เรือทั้งสองอยู่ห่างกันกี่กิโลเมตร""",
        choices=[r"$50$", r"$10\sqrt{13}$", r"$10\sqrt{37}$", r"$70$", r"$10\sqrt{31}$"],
        answer=3,
        sol=r"""<b>หามุมระหว่างเส้นทาง:</b> วัดมุมจากทิศเหนือตามเข็มนาฬิกา
• N$10^\circ$E คือ $10^\circ$
• S$50^\circ$E คือ $180^\circ - 50^\circ = 130^\circ$
มุมระหว่างเส้นทาง $= 130^\circ - 10^\circ = 120^\circ$
<b>ระยะทาง:</b> ลำแรก $40$ กม. ลำที่สอง $30$ กม.
$$d^{2} = 40^{2} + 30^{2} - 2(40)(30)\cos 120^\circ = 1600 + 900 + 1200 = 3700$$
$$d = 10\sqrt{37} \approx 60.8 \text{ กิโลเมตร}$$
<b>กับดัก:</b> คิดมุมเป็น $60^\circ$ จะได้ $10\sqrt{13}$

ตอบ ข้อ 3""",
    ),
    dict(
        level=5,
        topic=r"สมการตรีโกณมิติ (แยกตัวประกอบ)",
        q=r"""สมการ $\sin x + \cos x = 1 + \sin x\cos x$ มีคำตอบในช่วง $[0, 2\pi]$ ทั้งหมดกี่คำตอบ""",
        choices=[r"$1$", r"$2$", r"$5$", r"$3$", r"$4$"],
        answer=4,
        sol=r"""ย้ายข้างแล้วจัดกลุ่ม
$$1 + \sin x\cos x - \sin x - \cos x = 0 \Rightarrow (1 - \sin x) - \cos x(1 - \sin x) = 0$$
$$(1 - \sin x)(1 - \cos x) = 0$$
• $\sin x = 1$: $x = \frac{\pi}{2}$
• $\cos x = 1$: $x = 0, 2\pi$ (ช่วงปิด)
รวม $3$ คำตอบ
<b>กับดัก:</b> แทน $t = \sin x + \cos x$ ได้ $t^{2} - 2t + 1 = 0$ คือ $t = 1$ ก็ได้ผลเดียวกัน แต่ถ้าลืมปลายช่วง $2\pi$ จะตอบ $2$

ตอบ ข้อ 4""",
    ),
    dict(
        level=4,
        topic=r"ผลคูณ (1 + tan) ของมุมประกอบ 45°",
        q=r"""ถ้า $(1 + \tan 1^\circ)(1 + \tan 2^\circ)(1 + \tan 3^\circ)\cdots(1 + \tan 44^\circ) = 2^{n}$ จงหาค่าของ $n$""",
        answer=22,
        sol=r"""<b>สมบัติ:</b> ถ้า $A + B = 45^\circ$ แล้ว $\tan(A + B) = 1$ จึงได้ $\tan A + \tan B = 1 - \tan A\tan B$
$$(1 + \tan A)(1 + \tan B) = 1 + \tan A + \tan B + \tan A\tan B = 1 + 1 = 2$$
จับคู่ $(1^\circ, 44^\circ), (2^\circ, 43^\circ), \ldots, (22^\circ, 23^\circ)$ ได้ $22$ คู่ แต่ละคู่คูณกันได้ $2$
ผลคูณทั้งหมด $= 2^{22}$ ดังนั้น $n = 22$

ตอบ 22""",
    ),
    dict(
        level=4,
        topic=r"รัศมีวงกลมล้อมรอบ",
        q=r"""รูปสามเหลี่ยมมีด้านยาว $5, 7$ และ $8$ หน่วย ถ้า $R$ เป็นรัศมีของวงกลมที่ล้อมรอบรูปสามเหลี่ยมนี้ จงหาค่าของ $3R^{2}$""",
        answer=49,
        sol=r"""หามุมตรงข้ามด้าน $7$ (เรียกมุม $\theta$) ด้วยกฎของโคไซน์
$$\cos\theta = \frac{5^{2} + 8^{2} - 7^{2}}{2(5)(8)} = \frac{40}{80} = \frac12 \Rightarrow \theta = 60^\circ$$
กฎของไซน์: $2R = \dfrac{7}{\sin 60^\circ} = \dfrac{14}{\sqrt3} \Rightarrow R = \dfrac{7}{\sqrt3}$
$$3R^{2} = 3\cdot\frac{49}{3} = 49$$

ตอบ 49""",
    ),
    dict(
        level=5,
        topic=r"ผลบวกกำลังสองของโคไซน์",
        q=r"""จงหาค่าของ $\cos^{2}10^\circ + \cos^{2}50^\circ + \cos^{2}70^\circ$""",
        answer=1.5,
        sol=r"""ใช้ $\cos^{2}\theta = \dfrac{1 + \cos 2\theta}{2}$
$$\text{ผลบวก} = \frac32 + \frac12\left(\cos 20^\circ + \cos 100^\circ + \cos 140^\circ\right)$$
ในวงเล็บ: $\cos 100^\circ + \cos 140^\circ = 2\cos 120^\circ\cos 20^\circ = -\cos 20^\circ$ จึงได้ผลรวมในวงเล็บ $= 0$
ดังนั้นค่าที่ต้องการ $= \dfrac32 = 1.5$

ตอบ 1.5""",
    ),
    dict(
        level=5,
        topic=r"การประยุกต์: พื้นที่สูงสุด",
        q=r"""รูปสี่เหลี่ยมผืนผ้าแนบในครึ่งวงกลมรัศมี $10$ หน่วย โดยด้านหนึ่งวางอยู่บนเส้นผ่านศูนย์กลาง และจุดยอดอีกสองจุดอยู่บนส่วนโค้ง จงหาพื้นที่มากที่สุดของรูปสี่เหลี่ยมผืนผ้านี้ (ตารางหน่วย)""",
        answer=100,
        sol=r"""ให้จุดยอดบนส่วนโค้งเป็น $(10\cos\theta, 10\sin\theta)$ เมื่อ $0 \lt \theta \lt \frac{\pi}{2}$ (จุดศูนย์กลางที่จุดกำเนิด)
ความกว้างของฐาน $= 2\cdot 10\cos\theta = 20\cos\theta$ และความสูง $= 10\sin\theta$
$$\text{พื้นที่} = 20\cos\theta\cdot 10\sin\theta = 200\sin\theta\cos\theta = 100\sin 2\theta$$
ค่ามากที่สุดเมื่อ $\sin 2\theta = 1$ คือ $\theta = \frac{\pi}{4}$ ได้พื้นที่ $100$ ตารางหน่วย
(ขนาด $10\sqrt2 \times 5\sqrt2$)

ตอบ 100""",
    ),
    dict(
        level=5,
        topic=r"เส้นรอบรูปสูงสุด (กฎของโคไซน์)",
        q=r"""รูปสามเหลี่ยม $ABC$ มี $a = 5$ และมุม $A = 60^\circ$ จงหาความยาวเส้นรอบรูปที่มากที่สุดที่เป็นไปได้""",
        answer=15,
        sol=r"""กฎของโคไซน์: $25 = b^{2} + c^{2} - 2bc\cos 60^\circ = b^{2} + c^{2} - bc = (b + c)^{2} - 3bc$
จาก AM–GM: $bc \le \dfrac{(b+c)^{2}}{4}$ จึงได้
$$25 = (b + c)^{2} - 3bc \ge (b + c)^{2} - \frac34(b + c)^{2} = \frac{(b + c)^{2}}{4}$$
$$(b + c)^{2} \le 100 \Rightarrow b + c \le 10$$
เท่ากับเมื่อ $b = c = 5$ (สามเหลี่ยมด้านเท่า)
เส้นรอบรูปมากที่สุด $= 5 + 10 = 15$

ตอบ 15""",
    ),
]
