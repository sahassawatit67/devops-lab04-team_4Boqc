# Lab 04 คำตอบกลุ่ม (ทีม 4Boqc )
## Q0 ตารางบทบาท
1. นาย สหัสวัตร แก้วเมือง 065 IT432 ( Maintainer )
2. นาย ธนกฤต บุษปภาชน์ 072 IT432 ( Scribe )
3. นาย ธีรภัทร มีชนะ 081 IT432  ( Tester )
4. นาย จักรพงศ์ ถนอมเมือง 082 IT432 ( Reviewer lead )

## Q1.1 ... Q6.2
Q1.1 การเพิ่มเพื่อนเป็น Collaborator ต่างจากการให้เพื่อน Fork repository อย่างไร แบบใดเหมาะกับทีมภายในองค์กร
ตอบ : การเพิ่มเป็น Collaborator คือการให้สิทธิ์แก้ไขโปรเจกต์ต้นฉบับโดยตรง 
ส่วน การ Fork คือการคัดลอกโปรเจกต์ไปไว้ในบัญชีส่วนตัวเพื่อแก้ไขแยกต่างหาก และรูปแบบที่เหมาะกับทีมภายในองค์กรคือ การเพิ่มเป็น Collaborator 

Q2.1 วางข้อความ error ที่ได้ และอธิบายว่าทำไมทีม DevOps จึงห้าม push ตรงเข้า main แม้ผู้ push จะเป็นเจ้าของ
repository
ตอบ : remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
To https://github.com
! [remote rejected] main -> main (protected branch hook declined)
error: failed to push some refs to 'https://github.com
และอธิบายว่าทำไมทีม DevOps จึงห้าม push ตรงเข้า main แม้ผู้ push จะเป็นเจ้าของ
1.บังคับให้มีการตรวจสอบโค้ด (Code Review): การสร้าง Pull Request บังคับให้มีคนอื่นในทีมช่วยตรวจดูโค้ดก่อนรวม (Merge) ช่วยดักจับบั๊ก ช่องโหว่ความปลอดภัย หรือตรรกะที่ผิดพลาด ซึ่งเจ้าของโค้ดเองอาจมองข้ามไป 
2.รันระบบทดสอบอัตโนมัติ (CI/CD Checks): กฎของ Branch Protection มักผูกไว้กับระบบ CI/CD เช่น ต้องรัน Unit Test, Linter หรือ Build ให้ผ่านทั้งหมดก่อนปุ่ม Merge จะกดได้ หาก push ตรงเข้าไป โค้ดที่พังอาจหลุดขึ้นระบบจริง (Production) ทันที 


Q3.1 Pull Request ต่างจากการสั่ง git merge ในเครื่องตัวเองอย่างไร ระบุสิ่งที่ PR ให้ทีมแต่ git merge ไม่ให้ อย่างน้อย 2 ข้อ
ตอบ : การสั่ง git merge ในเครื่องตัวเองคือการรวมโค้ดแบบทันทีในเครื่อง local ของเราเอง ส่วน Pull Request (PR) บนแพลตฟอร์มอย่าง GitHub คือการเปิดคำขอให้ทีมช่วยตรวจสอบและอนุมัติบน remote ก่อนรวมเข้า branch หลัก 

1.พื้นที่ Code Review และถกเถียงโค้ดแบบเป็นจุด — ทีมสามารถคอมเมนต์บรรทัดโค้ด ชี้จุดบั๊ก เสนอวิธีแก้ และคุยรายละเอียดการเปลี่ยนแปลงได้ก่อนโค้ดเข้า branch หลัก ในขณะที่ git merge ในเครื่องทำรวมโค้ดเลยโดยไม่มีวงตรวจทานร่วมกัน 
2.ด่านตรวจอัตโนมัติและการควบคุมสิทธิ์ก่อนรวม — PR เชื่อมกับระบบตรวจเช็กอัตโนมัติ (เช่น รันเทสต์หรือเช็กคุณภาพโค้ด) และกติกาการอนุมัติของทีมก่อนกด merge ส่วน git merge ในเครื่องทำได้ทันทีตามสิทธิ์เครื่องของเราเอง 

Q4.1 คัดลอก comment ที่กลุ่มเขียนใน review มา 2 ตัวอย่าง และบอกว่าผู้เขียนแก้อะไรตาม comment นั้น
ตอบ : 
ตัวอย่างที่ 1 : ใน test_percent มีเฉพาะเทสต์กรณีปกติ percent(25, 200) แต่ยังขาดเทสต์กรณี whole เป็น 0 ที่ควร raise ValueError
เพื่อยืนยันว่าโค้ดยังดักการหารด้วยศูนย์ได้ตามเงื่อนไขหากมีการแก้ไขฟังก์ชันในอนาคต
ช่วยเพิ่ม with self.assertRaises(ValueError): percent(25, 0) ด้วยครับ

ผู้เขียนต้องแก้ตาม ผู้รีวิว โดยการเพิ่ม เพิ่ม with self.assertRaises(ValueError): percent(25, 0) 

ตัวอย่างที่ 2 : ใน test_modulo มีเฉพาะเทสต์กรณีปกติ modulo(7, 3) แต่ยังขาดเทสต์กรณีตัวหาร b เป็น 0 ที่ควร raise ValueError
เพื่อให้แน่ใจว่าเคสหารเอาเศษเมื่อหารด้วยศูนย์ถูกตรวจสอบครบทั้งกรณีปกติและกรณีผิดพลาด
ช่วยเพิ่ม with self.assertRaises(ValueError): modulo(7, 0) ด้วยครับ

ผู้เขียนต้องแก้ตาม ผู้รีวิว โดยการเพิ่ม with self.assertRaises(ValueError): modulo(7, 0)


Q4.2 ผู้เขียน PR กด Approve PR ของตัวเองได้หรือไม่ ทำไม GitHub จึงออกแบบ แบบนั้น 
ตอบ : ไม่ได้ 

ลดอคติและเพิ่มความเที่ยงตรง (Code Review): การให้คนอื่นช่วยตรวจโค้ดช่วยให้มองเห็นจุดบกพร่อง (Bug) หรือมุมมองที่ผู้เขียนอาจมองข้ามไป
ป้องกันการเผลอทำหรือฝืนนำโค้ดเข้าสาขาหลัก: ลดความเสี่ยงที่โค้ดผิดพลาดหรือยังไม่พร้อมจะถูก merge เข้าสาขาสำคัญ เช่น main หรือ develop


Q5.1 ทำไมจึงเกิด conflict ทั้งที่แต่ละคนเขียนฟังก์ชันคนละตัว ระบุบรรทัดที่ชนกัน
ตอบ : เกิด conflict ได้เพราะ Git มองการเปลี่ยนแปลงเป็น "ช่วงบรรทัด (Hunk)" ไม่ได้มองโครงสร้างของฟังก์ชัน แม้จะเขียนคนละฟังก์ชัน แต่ถ้าตำแหน่งของโค้ดอยู่ติดกันหรือทับซ้อนกันในไฟล์เดียวกัน Git จะตัดสินใจไม่ได้ว่าควรเอาโค้ดของใครไว้ก่อนหรือหลัง 

Q5.3 เสนอวิธีทำงานที่ช่วยลด conflict อย่างน้อย 2 วิธี (เชื่อมกับ Trunk-based Development ในสไลด์)
ตอบ : 1.ซอยงานย่อยและ Merge เข้า Branch หลักบ่อยๆ: แบ่งฟีเจอร์ใหญ่เป็นชิ้นเล็กๆ ที่ทำเสร็จใน 1–2 วัน แล้วรีบ merge กลับเข้ากิ่งหลัก (main / trunk) ทำให้โค้ดไม่ค้างแยกกันนานจนบรรทัดโค้ดคลาดเคลื่อนกันมาก 
2.ใช้ Feature Flags (Feature Toggle) ซ่อนงานที่ยังไม่เสร็จ: ผสานโค้ดฟีเจอร์ใหม่เข้ากิ่งหลักได้ทันทีโดยปิดสวิตช์ไว้ก่อน ไม่ต้องรอให้ฟีเจอร์เสร็จสมบูรณ์หรือรอวันปล่อยเวอร์ชัน จึงไม่ต้องเก็บ branch ไว้ยาวๆ และลดโอกาส conflict ตอนรวมโค้ดก้อนใหญ่ 

Q6.1 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง merge PR ทั้งหมดและออก Release แล้ว
ตอบ : 
$ git log --oneline --graph --all
*   ab285eb (HEAD -> main, tag: v2.0.0, origin/main, origin/HEAD) Merge pull request #4 from jakkapongtha/feature/maximum
|\
| * 8e0ab6f test: เพิ่มเทสต์ maximum กรณี list ว่าง
| * 73491ad feat: เพิ่มฟังก์ชัน maximum พร้อมเทสต์
|/
*   42a44f8 Merge pull request #3 from teeraphatmee-hash/feature/percent
|\
| * b8950ae test: เพิ่มเทสต์ percent กรณี whole เป็น 0
| * 8761b38 feat: เพิ่มฟังก์ชัน percent พร้อมเทสต์
|/
*   ce85a4e Merge pull request #2 from thanakritb-byte/feature/average
|\
| * dba9bbe test: เพิ่มเทสต์ average กรณี list ว่าง
| * 165337e feat: เพิ่มฟังก์ชัน average พร้อมเทสต์
|/
*   99a4b6b Merge pull request #1 from sahassawatit67/feature/modulo
|\
| * 828177f (feature/modulo) test: เพิ่มเทสต์ modulo กรณีหารด้วยศูนย์
| * c716a55 feat: เพิ่มฟังก์ชัน modulo พร้อมเทสต์
|/
* fdc5718 chore: เริ่มโปรเจกต์จากโค้ด Lab 03

$ git shortlog -sn HEAD
     3  sahassawat keawmung
     2  jakkapong thanommueang
     2  teeraphat meechana
     2  thanakrit busaspath
     1  SAHASSAWAT_
     1  jakkapongtha
     1  teeraphatmee-hash
     1  thanakritb-byte


Q6.2 ในสัปดาห์ที่ 5 จะเพิ่ม GitHub Actions รันเทสต์ทุก PR และตั้ง Ruleset ข้อ "Require status checks to pass"
ขั้นตอนใดในแล็บนี้ที่ CI จะทำแทนคนได้ และขั้นตอนใดที่ยังต้องใช้คน review
ตอบ : ขั้นตอนที่ CI ทำแทนคนได้  
1.รันเทสต์อัตโนมัติทุก PR: สั่งรัน unit test, integration test หรือชุดทดสอบที่ตั้งไว้ทันทีเมื่อเปิดหรืออัปเดต Pull Request 
2.ตรวจคุณภาพโค้ดและบิลด์: รัน lint, type-check หรือ build เพื่อเช็กว่าโค้ดไม่พังและประกอบร่างได้จริง 
3.รายงานสถานะและล็อก: แสดงผลเขียว/แดง/เหลืองและรายละเอียด log ในแท็บ Checks และหน้า PR ให้เห็นชัดว่าจุดไหนพัง 
