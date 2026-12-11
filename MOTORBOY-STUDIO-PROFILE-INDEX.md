# MotorBoy Studio — ECU catalog candidate sub-index

**สถานะ: ดัชนีอ้างอิงฉบับร่างสำหรับคลัง ECU จาก repository `sirisakboy/file` ไม่ใช่ไฟล์ native ECU compatibility profile สำหรับ import เข้า MotorBoy Studio**. MotorBoy Studio มี Git-backed ECU file catalog สำหรับ metadata/hash/provenance แต่จาก source repo ที่ตรวจ ยังไม่พบ schema ที่รับรอง ROM-ID-to-ECU compatibility profile โดยเฉพาะ

เอกสารภาพรวมแพลตฟอร์มและโมดูล AI อยู่ที่ [`MOTORBOY-STUDIO-PLATFORM-PROFILE.md`](MOTORBOY-STUDIO-PLATFORM-PROFILE.md). ดัชนีย่อยนี้รวมหลักฐานจาก ROM-ID, ECU-reference/exact-match, AlexMapX profile, pinout, DTC และ catalog โดยเก็บสถานะต้นทางแยกกัน และไม่อนุมานความเข้ากันได้จากชื่อไฟล์/part number/ขนาด ROM

## ภาพรวมจากดัชนีทั้งหมด

- BIN ในคลัง: **233**; มี candidate ID **205 ไฟล์ / 18 กลุ่ม ID**; ไม่มี candidate ID จาก offset ที่สแกน **28 ไฟล์**.
- Exact text match ของ Calibration ID ในเอกสารผู้ใช้อัปโหลดกับ candidate ROM ID: **48 แถวจาก 13 กลุ่ม ID**; นี่เป็นเพียงความตรงกันของข้อความ ไม่ใช่ ECU/BIN compatibility.
- 5 candidate ID groups ไม่มี Calibration ID ที่ตรงกันในเอกสารที่ถอด; ไม่มีการเติมข้อมูลจากรุ่นรถหรือชื่อไฟล์.
- AlexMapX PRO MAX excerpt: 34 แถวจาก 23 หัวข้อรุ่น; ID ECM เป็นอีกฟิลด์/namespace และไม่มี exact match กับ ROM-ID labels ในดัชนี. ไม่ได้เชื่อมข้ามดัชนี.
- PINOUT-INDEX: 6 pinout groups จาก screenshot, ยัง unverified; ไม่ได้ผูกกับ profile แถวใด.
- Honda DTC reference: 18 แถวจากเอกสารผู้ใช้ที่ไม่ยืนยันรุ่น; ไม่ได้ผูกกับ profile แถวใด.
- XDF inventory: 116 ไฟล์; ยังไม่มี mapping ที่ยืนยันระหว่าง profile candidate, BIN และ XDF.

## วิธีอ่าน profile CSV

- หนึ่งแถวต่อ candidate ROM ID; แถว `MBS-UNRESOLVED-BIN-POOL` เก็บ BIN ที่ยังไม่มี candidate ID.
- `source_model_part_year_claims` แสดงเฉพาะแถวจากเอกสารผู้ใช้อัปโหลดที่ Calibration ID ตรงกับ candidate ID แบบ exact text; claim เหล่านั้นยังไม่ยืนยัน.
- จำนวน BIN ใน candidate group ไม่ได้หมายความว่าไฟล์เหมือนกันหรือใช้แทนกันได้; ตรวจ SHA-256 รายไฟล์และยืนยัน ECU จริงก่อน.
- profile ทุกแถวยังต้องมีหลักฐาน MotorBoy Studio รองรับ, ECU part label, รุ่น/ปี/ตลาด, checksum/ROM validation และ XDF association ก่อนจัดเป็น profile ใช้งานจริง.
- pinout, DTC และ AlexMapX data เป็นข้อมูลอ้างอิงแยกส่วน ไม่ใช่ configuration fields ที่ตรวจแล้วของ MotorBoy Studio.

## Candidate profiles

| Profile draft | Candidate ROM ID | BINs | Sizes (bytes) | Exact-match ref rows | Status |
|---|---|---:|---|---:|---|
| `MBS-DRAFT-K03S10A` | `K03S10A` | 40 | 65536 | 9 | draft / unverified |
| `MBS-DRAFT-K03S203` | `K03S203` | 57 | 65536 | 4 | draft / unverified |
| `MBS-DRAFT-K03S301` | `K03S301` | 13 | 65536 | 6 | draft / unverified |
| `MBS-DRAFT-K0FA103` | `K0FA103` | 2 | 98304 | 1 | draft / unverified |
| `MBS-DRAFT-K15M101` | `K15M101` | 1 | 65536 | 4 | draft / unverified |
| `MBS-DRAFT-K1MA101` | `K1MA101` | 2 | 65536 | 0 | draft / unverified |
| `MBS-DRAFT-K26P102` | `K26P102` | 1 | 98304 | 0 | draft / unverified |
| `MBS-DRAFT-K28J103` | `K28J103` | 2 | 65536 | 1 | draft / unverified |
| `MBS-DRAFT-K2EA103` | `K2EA103` | 1 | 98304 | 0 | draft / unverified |
| `MBS-DRAFT-K45N101` | `K45N101` | 3 | 65536 | 2 | draft / unverified |
| `MBS-DRAFT-K58M101` | `K58M101` | 7 | 65536 | 1 | draft / unverified |
| `MBS-DRAFT-K73K101` | `K73K101` | 3 | 65536 | 1 | draft / unverified |
| `MBS-DRAFT-K76L102` | `K76L102` | 3 | 65536 | 1 | draft / unverified |
| `MBS-DRAFT-K94A102` | `K94A102` | 1 | 98304 | 0 | draft / unverified |
| `MBS-DRAFT-KWWM30B` | `KWWM30B` | 2 | 49152 | 1 | draft / unverified |
| `MBS-DRAFT-KWWM30D` | `KWWM30D` | 26 | 49152 | 6 | draft / unverified |
| `MBS-DRAFT-KWWM404` | `KWWM404` | 39 | 49152 | 11 | draft / unverified |
| `MBS-DRAFT-X58M101` | `X58M101` | 2 | 65536 | 0 | draft / unverified |
| `MBS-UNRESOLVED-BIN-POOL` | — | 28 | 262144 | 49152 | 57344 | 65536 | 0 | unresolved / no candidate ID |

สร้างใหม่หลังอัปเดต source indexes ด้วย `python3 scripts/build_motorboy_studio_profiles.py`.
