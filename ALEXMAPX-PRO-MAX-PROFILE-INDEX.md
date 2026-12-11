# ALEXMAPX PRO MAX — ECU profile index (excerpt)

ดัชนีนี้ถอดจากข้อความที่ผู้ใช้วางในแชต โดยไม่ตรวจสอบกับหน้าเว็บ/แพ็กเกจ ALEXMAPX หรือ ECU จริง

## ตัวเลขสรุปตามข้อความต้นทาง

- กล่อง ECU ทั้งหมด: **110**
- รุ่นรถ: **41**
- KEIHIN: **80**
- SHINDENGEN: **30**

## ส่วนที่ถอดได้จากข้อความที่ได้รับ: 34 แถว / 23 หัวข้อรุ่น

- KEIHIN ใน excerpt นี้: 23 แถว; SHINDENGEN: 11 แถว.
- แถวสุดท้าย `Honda CT125 / K2E-T02` ถูกตัดหลังปี `2020-2022`; สถานะและสัญญาณไม่ได้รับมา จึงเว้นว่างและติดป้าย incomplete.
- ตัวเลขรวมด้านบนเป็นตัวเลขที่ข้อความระบุ ไม่ได้ใช้อนุมาน/เติมรายการที่ไม่ได้ส่งมา; excerpt ปัจจุบันยังไม่ครบรายการ 110 กล่อง.

## ขอบเขตและข้อควรระวัง

- ทุกค่ามีสถานะ `user_provided_unverified_incomplete_excerpt`; รหัส ECM, ขนาด, ปี, ประเภทกล่อง, สถานะ และสัญญาณเป็นการถอดตามข้อความเท่านั้น.
- `Part Code` ไม่ใช่ full ECU part number. ห้ามใช้ดัชนีนี้เพียงอย่างเดียวสรุปความเข้ากันได้กับ BIN/XDF, รถจริง หรือ pinout.
- `K-LINE` เป็นสัญญาณที่ข้อความระบุ ไม่ใช่หมายเลขขาหรือคำแนะนำการต่อสาย.
- รูปแบบชื่อรุ่นที่สะกด/เว้นวรรคต่างกันคงแยกตามหัวข้อเดิม ไม่ได้รวมเป็นรุ่นเดียว.
- สร้างไฟล์ CSV/Markdown ใหม่จากรายการที่ฝังในสคริปต์ได้ด้วย `python3 scripts/build_alexmapx_profile_index.py`.

## รายการที่ถอดได้

| Model heading | # | Part Code | ID ECM | Type | Size | Years | Status | Signal |
|---|---:|---|---|---|---:|---|---|---|
| Honda ADV 150 | 1 | K0WF-T01 | 01037C0D01 | SHINDENGEN | 384 KB | 2019-2020 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda ADV 150 | 2 | K0WL-T01 | 01048D0D01 | SHINDENGEN | 384 KB | 2019-2021 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda ADV 160 | 1 | K0WM-TA1 | 01048E0D01 | SHINDENGEN | 384 KB | 2022-2024 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CB150R | 1 | K94-T02 | 0102A00D01 | KEIHIN | 96 KB | 2018-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR 150R | 1 | K45-NA1 | 0103420D01 | KEIHIN | 64 KB | 2018-2020 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR 150R | 2 | K45-TA1 | 0103250D01 | KEIHIN | 64 KB | 2019+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR 250 R | 1 | KYJ-901 | 0100B80D01 | KEIHIN | 56 KB | 2011-2014 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR150R | 1 | KPP-602 | 0145F60D02 | KEIHIN | 56 KB | 2010-2012 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR150R | 2 | KPP-T03 | 0100C50D02 | KEIHIN | 56 KB | 2011-2017 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR300F & R | 1 | K33-951 | 01019E0D01 | KEIHIN | 128 KB | 2014-2016 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR300R | 1 | K33-N02 | 0102620D01 | KEIHIN | 64 KB | 2014-2016 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CBR300R & CB300F | 1 | K33-T53 | 0101740D02 | KEIHIN | 128 KB | 2014-2016 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 110i | 1 | KVB-S53 | 0100DF0D02 | KEIHIN | 48 KB | 2010-2012 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 125 | 1 | K60F-T01 | 0101D00D01 | SHINDENGEN | 384 KB | 2017-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 125 | 2 | K60S-T71 | 01030A0D01 | SHINDENGEN | 384 KB | 2017-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 125 | 3 | KZR-701 | 0100FD0D01 | SHINDENGEN | 384 KB | 2012+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 125 | 4 | KZR-702 | 0100FE0D02 | SHINDENGEN | 384 KB | 2012+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 125i | 1 | K2VH-T11 | 0104DC0D01 | SHINDENGEN | 256 KB | 2023-2025 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 150 | 1 | K59K-T11 | 0103070D01 | SHINDENGEN | 384 KB | 2018-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 160i | 1 | K2SF-T01 | 01046D0D01 | SHINDENGEN | 256 KB | 2022+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda Click 160i | 2 | K2SN-T51 | 01065F0D11 | SHINDENGEN | 256 KB | 2026+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF 250 Rally | 1 | KZZJ-L41 | 0102360F11 | KEIHIN | 96 KB | 2017-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF110F | 1 | KYK-D12 | 0102D10D01 | KEIHIN | 64 KB | 2019+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF250L | 1 | KZZ-903 | 01011A0D02 | KEIHIN | 128 KB | 2017-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF250L & LD & Rally | 1 | KZZJ-J01 | 0102360F11 | KEIHIN | 96 KB | 2017-2020 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF250L & M | 1 | KZZ-902 | 01011A0D01 | KEIHIN | 128 KB | 2012-2013 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF250L & Rally | 1 | KZZ-J01 | 0102360D01 | KEIHIN | 96 KB | 2017-2019 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF250M | 1 | KZZ-A22 | 01015B0D01 | KEIHIN | 128 KB | 2013-2016 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF300L & Rally | 1 | K1T-T01 | 0104070D01 | KEIHIN | 96 KB | 2021-2022 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CRF300L & Rally | 2 | K1T-TA1 | 0104C60D01 | KEIHIN | 96 KB | 2023-2024 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CT125 | 1 | K2E-T11 | 01047E0D01 | KEIHIN | 64 KB | 2023+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CT125 | 2 | K2E-T31 | 0105EB0D01 | KEIHIN | 64 KB | 2025+ | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CT125 | 3 | K2E-T01 | 0103B00D01 | KEIHIN | 96 KB | 2020-2023 | ทำไฟล์เสร็จแล้ว | K-LINE |
| Honda CT125 | 4 | K2E-T02 | 0103F90D01 | KEIHIN | 96 KB | 2020-2022 | [ไม่ปรากฏ—ข้อความถูกตัด] | [ไม่ปรากฏ—ข้อความถูกตัด] |
