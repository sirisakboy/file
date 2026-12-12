# XDF content classification and working sets

ตรวจไฟล์ `.xdf` ทั้งหมด **116** จากเนื้อหาจริง ไม่ได้ตัดสินจากนามสกุลอย่างเดียว:

- XML ที่ parse ได้ (root `XDFFORMAT`): **22** → [`XDF-XML-READY-WORKING-COPY.zip`](XDF-XML-READY-WORKING-COPY.zip)
- Binary ที่ไม่ใช่ XML และมี signature `05 22 97 00`: **94** → [`XDF-BINARY-TO-CONVERT-WORKING-COPY.zip`](XDF-BINARY-TO-CONVERT-WORKING-COPY.zip)
- ชนิดอื่น/ยังจัดประเภทไม่ได้: **0**

## ขั้นตอนสำหรับชุด binary

ตาม workflow ที่ผู้ใช้ระบุ: เปิดไฟล์จาก working copy ใน TunerPro RT แล้วเลือก `File → Save As → XML`. เก็บ XML ที่ export เป็นไฟล์ใหม่และตรวจเทียบก่อนแทนหรือปรับ XDF ใด ๆ.

การ parse ไม่สำเร็จเพราะ 94 ไฟล์เป็น binary format ตาม signature ที่พบ ไม่ใช่ข้อสรุปว่า Python parser เสีย. ไม่ได้พยายาม decode/แปลง binary ด้วย Python.

## การรักษาต้นฉบับ

ZIP ทั้งสองเป็น **working copies** ที่สร้างเพื่อให้หยิบไปแก้/แปลงได้สะดวก; ไฟล์ต้นฉบับในโฟลเดอร์เดิมไม่ได้ถูกย้ายหรือเขียนทับ. ใช้ `XDF-CLASSIFICATION.csv` เทียบ source path, SHA-256 และตำแหน่งใน ZIP.

XML ที่ parse ได้หมายถึงอ่านเป็น XML ได้ ไม่ได้รับรองว่าแผนที่/definition ถูกต้องหรือเข้ากันได้กับ BIN/ECU ใด. การ Save As XML ก็ไม่ได้ยืนยัน compatibility.

| Class | Count |
|---|---:|
| XML parseable | 22 |
| Binary signature 05 22 97 00 | 94 |
| Unrecognized non-XML | 0 |
