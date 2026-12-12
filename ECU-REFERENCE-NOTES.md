# User-uploaded Honda ECU reference PDFs

แหล่งข้อมูลใน `references/user-supplied/` ถูกเพิ่มตามไฟล์ที่ผู้ใช้อัปโหลด โดยตรวจลายเซ็นไฟล์แล้วว่าเป็น PDF จริง (`%PDF-`) และเก็บไฟล์ต้นฉบับไว้โดยไม่แก้ไข ข้อมูลเอกสารยัง **ไม่มีหลักฐานผู้จัดพิมพ์/OEM หรือคู่มือ Honda ที่ยืนยันที่มา** จึงจัดสถานะทุกระเบียนเป็น `user_uploaded_unverified` ไม่ใช่ข้อมูลยืนยันจากผู้ผลิต

## ไฟล์ผลลัพธ์

- [`ECU-REFERENCE.csv`](ECU-REFERENCE.csv) — ถอดระเบียนรุ่น/ปี/ECU part number/Calibration ID/ผู้ผลิต จากตารางต้นเอกสาร 342 แถว โดยคงรายการซ้ำจากเอกสารสองฉบับไว้คนละแถว และบันทึก `raw_row`, ชื่อไฟล์ และเลขหน้าเพื่อย้อนตรวจ
- [`ROM-CALIBRATION-EXACT-MATCH.csv`](ROM-CALIBRATION-EXACT-MATCH.csv) — เปรียบเทียบข้อความ Calibration ID กับ `rom_id` ที่เป็น candidate ใน `ROM-ID-INDEX.csv` ด้วยการเทียบสตริงตรงตัว (case-sensitive); พบ 48 แถวใน 13 Calibration ID ที่ตรงกับ candidate อย่างน้อยหนึ่งรายการ
- [`HONDA-DTC-REFERENCE.csv`](HONDA-DTC-REFERENCE.csv) — ถอด 18 แถวจากตาราง DTC หน้าเดียว; เก็บถ้อยคำต้นฉบับ/คำสะกดที่ดูผิดปกติไว้ ไม่ปรับความหมายหรือขยายรุ่นรถที่รองรับ

สร้างไฟล์ใหม่ได้ด้วย:

```bash
python3 -m pip install pypdf
python3 scripts/build_uploaded_pdf_indexes.py
```

## ข้อจำกัดสำคัญ

- รายการใน ECU reference เป็น **การถอดจากเอกสารผู้ใช้อัปโหลด** ไม่ใช่การยืนยันว่า part number หรือ Calibration ID ถูกต้องกับรถ/กล่องจริง; ช่องว่างหรือ `-` ยังคงเป็นช่องว่างหรือเครื่องหมายตามต้นฉบับ
- exact match หมายถึงเพียงข้อความ Calibration ID ใน PDF เท่ากับ candidate ROM ID ที่สแกนพบในไฟล์ BIN เท่านั้น ไม่ยืนยันว่า BIN นั้นมาจากรุ่นรถ/part number ดังกล่าว, เป็นไฟล์เดิม, ใช้ XDF ร่วมกันได้ หรือเขียนลงกล่องได้ จำนวน path ในคอลัมน์ match เป็นจำนวน candidate BIN ที่มี ID เท่ากันใน index ปัจจุบัน
- `Pinout`/`Binfile` ที่ปรากฏเป็นหัวคอลัมน์ในหน้าท้ายของ PDF ฐานข้อมูล ไม่ใช่ภาพขั้วต่อหรือรายการหมายเลขขา +12V/GND/K-Line; ไม่ได้นำมาใช้ยืนยัน `PINOUT-INDEX` และไม่ได้จับคู่กับแถว ECU เนื่องจากเอกสารไม่แสดงการเชื่อมโยงที่ยืนยันได้
- ตาราง DTC เป็นเอกสารผู้ใช้อัปโหลดที่ไม่ระบุรุ่น/ปี/ตลาดที่ใช้ได้ชัดเจน จึงไม่ควรใช้เป็นขั้นตอนวินิจฉัยเฉพาะรุ่นโดยลำพัง
- การมี Calibration ID, part number, DTC หรือชื่อ MCU ร่วมกันไม่ใช่หลักฐานความเข้ากันได้; ยืนยันกับ service manual/แหล่ง OEM และฉลาก/กล่อง/รถจริงก่อนใช้งาน

## แหล่งที่เก็บ

- `references/user-supplied/data-base-ecu-honda_compress.pdf`
- `references/user-supplied/data-sepeda-honda_compress.pdf`
- `references/user-supplied/honda-dlc-codes-2_compress.pdf`
