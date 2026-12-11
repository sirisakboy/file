# ROM ID index — candidate IDs from local BIN files

Scanned **233 `.bin` files**. This index groups files by candidate ID while preserving every original path; it does not move, rename, delete, or copy source files.

## How to interpret this index

- Candidate IDs are read as ASCII at preliminary file offsets `0x0001, 0x7601`. The offsets are byte positions in the file, not verified ECU memory addresses.
- `candidate` means the bytes look like an ID at one of those observed positions; it does **not** prove ECU part number, vehicle compatibility, stock status, or XDF compatibility.
- `UNKNOWN / NO CANDIDATE ID` means this simple scan did not find a candidate at those positions, not that the file has no ID anywhere.
- Same ROM ID is not the same as identical file content. Compare SHA-256. `identical_content_count` counts byte-for-byte identical `.bin` files across the repository.
- To see the full machine-readable table, open [`ROM-ID-INDEX.csv`](ROM-ID-INDEX.csv). Rebuild with `python3 scripts/build_rom_id_index.py`.

## Groups

### K03S10A — 40 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `Honda ออโต้/Scoopy i K16 - B61 64 KB  RemapKorat/38770-K16-B61.bin` | `0x0001` | 65536 | 1 | `1d3a8113686c857087f203f89c9e7abfa544e70179180205d3cbabf6071cb4b7` |
| `Honda ออโต้/Zoomer x K20 - T01 64 KB    RemapKorat/64K-Zoomer x K20-T01.bin` | `0x0001` | 65536 | 1 | `cb1a9282282d99aebbdc8e05a81c51b666301b550eb90c4073c1b821eb8cd9f6` |
| `ไฟล์ โม/38770-K03-A61  11500RPM.bin` | `0x0001` | 65536 | 1 | `9cef7362cf492b9b08176afbafb4eff407fa0606d03ef3a99d131c07096fb5cb` |
| `ไฟล์ โม/38770-K03-A61  13000RPM.bin` | `0x0001` | 65536 | 1 | `0ef78d39226b08504765edd3266d1026611eca2d41192d96941bd70577aad8fc` |
| `ไฟล์ โม/38770-K03-H01  m.bin` | `0x0001` | 65536 | 1 | `da07c4fea6ccedf24653715b20d666eaaf1f59e70cd80351d9c9e729bc54c68c` |
| `ไฟล์ โม/38770-K03-H01  m14.bin` | `0x0001` | 65536 | 1 | `8b0070a18e79c7edb81c4fb1220d5a4d6a6052a760980de2d35095586d032599` |
| `ไฟล์ โม/38770-K03-H01  m14tps อันใหม่.bin` | `0x0001` | 65536 | 1 | `1e016cdab7174161ad13e43f485849ab9d5b046de39678473c3afbf3bd7f945f` |
| `ไฟล์ โม/38770-K03-H01  m14tps.bin` | `0x0001` | 65536 | 1 | `b51a9d100c993ab867eeebb81b72e6ef662b4327f2d01bdba7f31d481d9751cd` |
| `ไฟล์ โม/38770-K03-H01  mr.bin` | `0x0001` | 65536 | 1 | `2e273daa0246fc7c57dfbb6dfc868669b67cabb6c306a61e1d476c86c841fe1b` |
| `ไฟล์ โม/38770-K03-H01 53 หอบ เทส.bin` | `0x0001` | 65536 | 1 | `c26ee0f1aae945288bb50cdc4761332722c93fe1b1e4f4c6f7f8aac120739ec2` |
| `ไฟล์ โม/38770-K03-H01 53 หอบ.bin` | `0x0001` | 65536 | 1 | `09eb694f8c2d3caa83a41e5fed8440c951e0cf6fdc12ef8ce1a806877ab46928` |
| `ไฟล์ โม/38770-K03-H01 53.bin` | `0x0001` | 65536 | 1 | `8179231f12a0da619df387ccdac9ecf844b4f0326205b22f34799072cbd3de49` |
| `ไฟล์ โม/38770-K03-H01 Grap Food.bin` | `0x0001` | 65536 | 1 | `e180f3a6f83bf394649c2c4ad3b272bcd759ea898833534461d1fe9dffe0e595` |
| `ไฟล์ โม/38770-K03-H01 mm.bin` | `0x0001` | 65536 | 1 | `8943b37f7edefdbc0e52a74c1528e5eea603fe714027415f3a91591c620d4b55` |
| `ไฟล์ โม/38770-K03-H01 mm2.bin` | `0x0001` | 65536 | 1 | `d98790cb367616b6bf83e1b0249d6444c877ebbd39e2a0120849b68d0a583905` |
| `ไฟล์ โม/38770-K03-H01 mmm.bin` | `0x0001` | 65536 | 1 | `3300482a5dc1287ec0e602baa4eb8234ae0fa7b1e1a62d7abdb2189d3cd9d2ec` |
| `ไฟล์ โม/38770-K03-H01 MRC เปิดรอบ 11,000 กราฟไฟ110เก่า+หอบ.bin` | `0x0001` | 65536 | 1 | `275e793abc3a003c192b22cf9aec9359910dd4eb5ae308547ed9ec57b00f65ff` |
| `ไฟล์ โม/38770-K03-H01 MRC เปิดรอบ 11,000 กราฟไฟ110เก่า.bin` | `0x0001` | 65536 | 1 | `52509819a6682c424a1f836e84dfe0032cec68c0420cd9fb256a3b5152ed0dcc` |
| `ไฟล์ โม/38770-K03-H01 MRC เปิดรอบ 11,500 แก้+หอบ.bin` | `0x0001` | 65536 | 1 | `23a0ecddbd7b7688a0f2ec4e309e709f3cc10f5c70cfb30ddcdf74d2390d8d37` |
| `ไฟล์ โม/38770-K03-H01 MRC เปิดรอบ 11,500 แก้.bin` | `0x0001` | 65536 | 1 | `1ed09130ed93fc5d08c88e9e17b17d3dfe15a515b45c9eae3e6a119efd0ce83e` |
| `ไฟล์ โม/38770-K03-H01 std  เดินหอบ .bin 8000 17FFF  kangjuner.bin` | `0x0001` | 65536 | 1 | `048e993e31bba39a8d7b2a26cb80b9e8ffb4ca7ea4033ae43ddc05e04915084e` |
| `ไฟล์ โม/38770-K03-H01 ลูกเดิมเปิดรอบ10500+หอบ.bin` | `0x0001` | 65536 | 1 | `17c0e107e1ff6d525df5ef184d677916ea95d31988779a4c1e6a1f36daf84f28` |
| `ไฟล์ โม/38770-K03-H01 ลูกเดิมเปิดรอบ10500.bin` | `0x0001` | 65536 | 1 | `d4788c77cf61f5a28ec1c4e657b3fbf33a83911ffd447e8e330d12cb0e3f840b` |
| `ไฟล์ โม/38770-K03-H01- แบงค์13.bin` | `0x0001` | 65536 | 1 | `7416ed15547a3aa3ad548a9fd20d49d2bb67be28da219844f13c6ce564ea3f40` |
| `ไฟล์ โม/38770-K03-H01-Original.bin` | `0x0001` | 65536 | 1 | `b4044ab3b120b3cf15bab9f03a668e4d9fd3ac6b19b76fe4b9ea18d1b24fc07e` |
| `ไฟล์ โม/38770-K03-H01_12000RPM.bin` | `0x0001` | 65536 | 1 | `e74369f48ef1f1d1dc10f62da83b4e8de1628f8438ad971b69c54f4addf589ad` |
| `ไฟล์ โม/38770-K76-T62-ลูกเดิมแคมตัวเดียว_E20+หอบ.bin` | `0x0001` | 65536 | 1 | `4916c5ff87817520912b2000d5896085a5d6c5e8f01ddb0f04efbbf72248aa90` |
| `ไฟล์ โม/38770-K76-T62-โมE85.bin` | `0x0001` | 65536 | 1 | `6b8374e6d1381dcf43007b37d6a1a8a3f5174a81a6eaaef5db8d51b178748ad3` |
| `ไฟล์ โม/38770-KYZ-T41_8000-17FFF.bin` | `0x0001` | 65536 | 3 | `c9f05d1f278ebee55b3599b1e1969b4c82d7c4160dcad85f8e12c648296e955d` |
| `ไฟล์ โม/38770-KYZ-T41_ปลาวาฬขาว 500.bin` | `0x0001` | 65536 | 1 | `a96fe5c81a4d863b6b3187ea77dc63ec4defa58f02f43e7dd93e12b8baa9be44` |
| `ไฟล์ โม/38770-KZV-A61_8000-17FFF.bin` | `0x0001` | 65536 | 3 | `4050e2fa2e570e27af333ee93a725e265e5739eec3a2d08791648ab0e40dc7f6` |
| `ไฟล์ โม/ทดสอบจูนยิง.bin` | `0x0001` | 65536 | 1 | `f5141e9a4a43f80b233f5f947504a4d58310d2c057ec8833431490f0d7742de0` |
| `ไฟล์เดิมโรงงาน/38770-KYZ-T41_/38770-KYZ-T41_.bin` | `0x0001` | 65536 | 3 | `c9f05d1f278ebee55b3599b1e1969b4c82d7c4160dcad85f8e12c648296e955d` |
| `ไฟล์เดิมโรงงาน/New-Dream-supercub K76-T62/38770-K76-T62-Original.bin` | `0x0001` | 65536 | 2 | `927016ed9cf42f6737716e7388d377f2cd08c31b21e74f8b56f8d2250b0ccbcc` |
| `ไฟล์เดิมโรงงาน/SUPER CUP-KZV-A61/KZV-A61-64Bit Ori.bin` | `0x0001` | 65536 | 3 | `4050e2fa2e570e27af333ee93a725e265e5739eec3a2d08791648ab0e40dc7f6` |
| `ไฟล์เดิมโรงงาน/SuperCup 38770-K76-T62(2017)/38770-K76-T62-Original.bin` | `0x0001` | 65536 | 2 | `927016ed9cf42f6737716e7388d377f2cd08c31b21e74f8b56f8d2250b0ccbcc` |
| `ไฟล์เดิมโรงงาน/SuperCup 38770-KZV-A61(2016)/38770-KZV-A616 Original.bin` | `0x0001` | 65536 | 3 | `4050e2fa2e570e27af333ee93a725e265e5739eec3a2d08791648ab0e40dc7f6` |
| `ไฟล์เดิมโรงงาน/WAVE110_K03-H01/38770-K03-H01.bin` | `0x0001` | 65536 | 2 | `20df7afdda63bc33424a3c604f3998466a7513686e5ea6fe89b0e298e696b235` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-K03-H01(2016)/38770-K03-H01-Original.bin` | `0x0001` | 65536 | 2 | `20df7afdda63bc33424a3c604f3998466a7513686e5ea6fe89b0e298e696b235` |
| `ไฟล์เดิมโรงงาน/WAVE125_KYZ-T41/38770-KYZ-T41_.bin` | `0x0001` | 65536 | 3 | `c9f05d1f278ebee55b3599b1e1969b4c82d7c4160dcad85f8e12c648296e955d` |

### K03S203 — 57 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/110i 16000RPM.bin` | `0x0001` | 65536 | 1 | `cc524a57dca63b98ddb7fa54bc27ab3f03d281baa4fb396470179ddd5c674f05` |
| `ไฟล์ โม/125i 16000RPM.bin` | `0x0001` | 65536 | 1 | `7c61cad589581c54fecf60c392e85230c38ff66a752610fd722b71a04441c043` |
| `ไฟล์ โม/125i new.bin` | `0x0001` | 65536 | 1 | `1346e5127c1a0d4902b9d5f13e2541d9c12e8c98a47d5f287dddf5ca4d938d50` |
| `ไฟล์ โม/38770-K03-H01 11500RPM.bin` | `0x0001` | 65536 | 1 | `ce35a3be37e49d4a7ac78be3175889a1135047c35fd0107a3f5f4cad8e085a9e` |
| `ไฟล์ โม/38770-K03-H01 13000RPM.bin` | `0x0001` | 65536 | 1 | `ee64573cf94cd9d0c98648512d0d2d1995285698dd81204139a04c2e3152ec63` |
| `ไฟล์ โม/38770-K03-H01 Version 1 10500RPM  HRC.bin` | `0x0001` | 65536 | 1 | `aea97f058b25af0e785d420299a2bf2096973833c0b529d54cc13ba87e9bd14f` |
| `ไฟล์ โม/38770-K03-H01 Version 2 13500 RPM  HRC.bin` | `0x0001` | 65536 | 1 | `663a8c1334c25b8f0925d34272228a355b5c28c50efd432eebf5ee083e82d5d9` |
| `ไฟล์ โม/38770-K03-H01 Version 3 13000RPM HRC.bin` | `0x0001` | 65536 | 1 | `fb5504448bf7e3bcbd24bf020b56de27c2ff90d8a13d0129cd0258ae8933edee` |
| `ไฟล์ โม/38770-K26-B02_64kb-10500 RPM.bin` | `0x0001` | 65536 | 1 | `16a1fa99b5873a381f3bf1f49a3398dcff4e88882e1ec52c0cb60313f055a08f` |
| `ไฟล์ โม/38770-K26-B02_64kb-11500 RPM.bin` | `0x0001` | 65536 | 1 | `33aa55d28f7c54d1c51f6d7d08262b1a12858031d5848ed4446ea4790c2c59e1` |
| `ไฟล์ โม/38770-K26-B02_64kb-13000 RPM.bin` | `0x0001` | 65536 | 1 | `e2a3295e1bc49ed67b4a041bac93a42b7d8cdf08644d38be8f837f5b8e1a5dc4` |
| `ไฟล์ โม/38770-K26-B02_8000-17FFF.bin` | `0x0001` | 65536 | 2 | `9ef359abdfac83d2f2b0bbfe285d745167ffda54c1e4952cf81ab123aaf37b88` |
| `ไฟล์ โม/38770-K26-B13  11500 RPM.bin` | `0x0001` | 65536 | 1 | `b9b47840fa6123fd80dcfa344715227180161d89d541fe9da7b1481771d05d3d` |
| `ไฟล์ โม/38770-K26-B13  13500 RPM.bin` | `0x0001` | 65536 | 1 | `18de79516a8eedfb65d22f3b90c91bbd0a1e214c144e87fbf2648dc611107405` |
| `ไฟล์ โม/38770-K26-B13_8000-17FFF.bin` | `0x0001` | 65536 | 4 | `d69d831fb94abd47cbaa0bbc9697b3cbc1e708b3d5a416fe2d55d52017a676dd` |
| `ไฟล์ โม/38770-K73-T32-ปลาวาฬ 2017  หอบ+รอบ12000  64kb.bin` | `0x0001` | 65536 | 1 | `9642f9d5259a58e15346b255fa1ba94c6dada7d7ae596e002d54340912747cc8` |
| `ไฟล์ โม/38770-K73-T32.bin` | `0x0001` | 65536 | 1 | `77c5b828b42f4a06eda3506e1ea4f859dff6509f00e8eb9fad90cb57387606e4` |
| `ไฟล์ โม/38770-K73-T32_8000-17FFF.bin` | `0x0001` | 65536 | 4 | `89e0eeb8888ddea450b54a6ab4932ce35f2807229e03526b65ff1cd890a90aee` |
| `ไฟล์ โม/38770-K73-T32_flame tps.bin` | `0x0001` | 65536 | 1 | `c4000edb429a21e9218e1f0402df52724cdebca29f72ae0474a02ff659b06293` |
| `ไฟล์ โม/38770-K73-T32_flame tps2.bin` | `0x0001` | 65536 | 1 | `80f5ec66881d8cf71836fd434e73652a8eb17ec3c2483ed2882cf6f5d9af7aa2` |
| `ไฟล์ โม/38770-K73-T32_flame อันใหม่.bin` | `0x0001` | 65536 | 2 | `f3a291c0c528ad360c72ef7d6820613f2a7b41646228cbb3235105ac0b8fab1d` |
| `ไฟล์ โม/38770-K73-T32_flame อันใหม่1.bin` | `0x0001` | 65536 | 2 | `f3a291c0c528ad360c72ef7d6820613f2a7b41646228cbb3235105ac0b8fab1d` |
| `ไฟล์ โม/38770-K73-T32_flame อันใหม่2.bin` | `0x0001` | 65536 | 1 | `b3e3cec17f6a03c761af5e7acad0e81e31d61861090c03ba8a75d4b5ddd1c4fa` |
| `ไฟล์ โม/38770-K73-T32_flame.bin` | `0x0001` | 65536 | 1 | `c7022b9887d7a2d9dc70ea6e23cc9ba9e9c4135fa890d1c8369992e3913a7ecd` |
| `ไฟล์ โม/38770-K73-T32_เฟรม7.bin` | `0x0001` | 65536 | 1 | `c2378462e3361e8cabc2b828ce40af4ab88e4b12945ebd623463aa3a16bf55f4` |
| `ไฟล์ โม/38770-K73-T32_เฟรม78.bin` | `0x0001` | 65536 | 1 | `9e4edf42368e8999c6bda4ea9646eadd5cc42c37760bd8951cbb5d4773f4e5b3` |
| `ไฟล์ โม/38770-K73-T32_เฟรม78y.bin` | `0x0001` | 65536 | 1 | `12e767c5305e522f0e010e62496e9d2fea68ea11a5648c7843a3b2dfc4eb90f4` |
| `ไฟล์ โม/38770-K73-T32_เฟรม78yy.bin` | `0x0001` | 65536 | 1 | `c1d023d7af04104a4dab364e737eb92296a94b37dbde1b06b8c466c06543487f` |
| `ไฟล์ โม/38770-KYZ-T41- 4.bin` | `0x0001` | 65536 | 1 | `f1559d4f32cc5f085accdf69414453b6b7446cca3ea3aed465b7b62bdcafb79f` |
| `ไฟล์ โม/38770-KYZ-T41- 5.bin` | `0x0001` | 65536 | 1 | `a1cd0c3de439a8ed8a2fba300c0b3547e2f7bea50462c77ff8f716b017690f2b` |
| `ไฟล์ โม/64 kb/E85.bin` | `0x0001` | 65536 | 3 | `fba3975f650a34ea7477f7dff6ccd56a8dcfd15dafa0311f32ce86587b9d041d` |
| `ไฟล์ โม/64kb 11500RPM.bin` | `0x0001` | 65536 | 1 | `fc7093250ddae20c14208f06c2565cdd3a7b7be8e2d7f7870560dc674fb48a64` |
| `ไฟล์ โม/64kb 16000RPM.bin` | `0x0001` | 65536 | 2 | `2d26aee13ec305429c5e3dafd5b030f64853c2c23becd02f6c2fd08302e61ca6` |
| `ไฟล์ โม/64kb หอบเปิดรอบ 10500.bin` | `0x0001` | 65536 | 2 | `60912b796f0668b5e799e04cc1465534a34730e3de13d4fadc05373150155030` |
| `ไฟล์ โม/64kb หอบเปิดรอบ 12000.bin` | `0x0001` | 65536 | 1 | `d3cb8f0d9b7efc8a8e21049f9c3603b9f7ea08c1f957b4b3157e37cb9859a294` |
| `ไฟล์ โม/64kb หอบเปิดรอบ 13000 น้ำมันe85.bin` | `0x0001` | 65536 | 1 | `1cf31e5a5ec3e57b8c171930f60d7a91055044d73e7da11fa344d210b0fcd5b1` |
| `ไฟล์ โม/64kb หอบเปิดรอบ 14000.bin` | `0x0001` | 65536 | 1 | `58327bc6b10873f926546ea38fca0fd45436df69af7589b8a74ccc1a1c4ff3dc` |
| `ไฟล์ โม/64kb เปิดรอบ11000.bin` | `0x0001` | 65536 | 2 | `60912b796f0668b5e799e04cc1465534a34730e3de13d4fadc05373150155030` |
| `ไฟล์ โม/64kb เปิดรอบ13000 น้ำมันE85.bin` | `0x0001` | 65536 | 3 | `fba3975f650a34ea7477f7dff6ccd56a8dcfd15dafa0311f32ce86587b9d041d` |
| `ไฟล์ โม/64kb-16000RPM.bin` | `0x0001` | 65536 | 2 | `2d26aee13ec305429c5e3dafd5b030f64853c2c23becd02f6c2fd08302e61ca6` |
| `ไฟล์ โม/64kbเดินหอบ ปลดรอบ13000.bin` | `0x0001` | 65536 | 1 | `5bb3684d6d8042ec66b88a20864bb1e38f22c3a68580705b1a70c5d00fcb8c9e` |
| `ไฟล์ โม/64kbเดินหอบ ปลดรอบ13000] ลดน้ำมัน.bin` | `0x0001` | 65536 | 1 | `8dd22ded43eff832e478d9d5ba03670df3c11412576787baf38ec3afddda1245` |
| `ไฟล์ โม/E85.bin` | `0x0001` | 65536 | 3 | `fba3975f650a34ea7477f7dff6ccd56a8dcfd15dafa0311f32ce86587b9d041d` |
| `ไฟล์ โม/MSX_SF-38770-K26-B02-ลูกเดิมE20+หอบ.bin` | `0x0001` | 65536 | 1 | `41585ffec868783959dcfec46f6fd690bca20b41533d12b32e8f222a06d7a938` |
| `ไฟล์ โม/MSX_SF-38770-K26-B02-ลูกเดิมE20.bin` | `0x0001` | 65536 | 1 | `4a612480b306d6d8195e82fd66c635f8b764f1618c612e32f5a69dbe2b10938f` |
| `ไฟล์ โม/MSX_SF-38770-K26-B02-เดิม รอบ11000.bin` | `0x0001` | 65536 | 1 | `f92d3123c8fa1a4ca5a7b3593d6f190a2f7e678be05939759e526114bfcebaf4` |
| `ไฟล์ โม/ORI-K73-T32 เปิดรอบ11000 น้ำมัน3_ +หอบ.bin` | `0x0001` | 65536 | 1 | `1b5ec8e493fab38b78bd4955c4864c558fec1f5ea24e831ed6c28c5738677427` |
| `ไฟล์ โม/Unlock.bin` | `0x0001` | 65536 | 1 | `57554db67caa6947920d62dc20fbe40f4c1ab92ada2bb4aea4b35ab4996a9ef8` |
| `ไฟล์ โม/เทส รถตัวเอง1.bin` | `0x0001` | 65536 | 1 | `427c876cfc1b090b2eb65db85e73347619e6eb5a1887b236fe926cb8c933c724` |
| `ไฟล์เดิมโรงงาน/125i ปลาวาฬ 2017 ไฟล์64/38770-K73-T32_.bin` | `0x0001` | 65536 | 4 | `89e0eeb8888ddea450b54a6ab4932ce35f2807229e03526b65ff1cd890a90aee` |
| `ไฟล์เดิมโรงงาน/MSX-38770-K26-B02(2017)/MSX_SF-38770-K26-B02-Original.bin` | `0x0001` | 65536 | 2 | `9ef359abdfac83d2f2b0bbfe285d745167ffda54c1e4952cf81ab123aaf37b88` |
| `ไฟล์เดิมโรงงาน/MSX-38770-K26-B02(2017)/MSXSF-38770-K26-B13-Original.bin` | `0x0001` | 65536 | 4 | `d69d831fb94abd47cbaa0bbc9697b3cbc1e708b3d5a416fe2d55d52017a676dd` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2016-2019/38770-K26-B13.bin` | `0x0001` | 65536 | 4 | `d69d831fb94abd47cbaa0bbc9697b3cbc1e708b3d5a416fe2d55d52017a676dd` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2017-2019/38770-K26-B13.bin` | `0x0001` | 65536 | 4 | `d69d831fb94abd47cbaa0bbc9697b3cbc1e708b3d5a416fe2d55d52017a676dd` |
| `ไฟล์เดิมโรงงาน/WAVE125-K73-T32/ORI-K73-T32.bin` | `0x0001` | 65536 | 4 | `89e0eeb8888ddea450b54a6ab4932ce35f2807229e03526b65ff1cd890a90aee` |
| `ไฟล์เดิมโรงงาน/Wave125i 38770-K73-T32(2017)/38770-K73-T32-Original.bin` | `0x0001` | 65536 | 4 | `89e0eeb8888ddea450b54a6ab4932ce35f2807229e03526b65ff1cd890a90aee` |
| `ไฟล์เดิมโรงงาน/Wave125i 38770-KYZ-T41(2014)/38770-KYZ-T41-Original.bin` | `0x0001` | 65536 | 1 | `5d5a6549aeb329f993be74e067e1cdd812277a8d6436c1256c552bee68fef3a2` |

### K03S301 — 13 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/11500-38770-K58-T81.bin` | `0x0001` | 65536 | 1 | `f2bcebc8ae6c3faa8268e0ce7c93e36498060f3ae9fe6a22f61d5a1a70772b78` |
| `ไฟล์ โม/38770-K26-C31  11500RPM.bin` | `0x0001` | 65536 | 1 | `68118213aff81930db4ec7fa9346af7ca5831ec8638c783fdee60e443530daf8` |
| `ไฟล์ โม/38770-K26-C31  13500RPM.bin` | `0x0001` | 65536 | 1 | `24e454ac11a202f92c58b819f9cd96c59ebcc06d52e217c4a5b9a2b46c4b3002` |
| `ไฟล์ โม/38770-K26-C31_8000-17FFF.bin` | `0x0001` | 65536 | 3 | `0cdf761a4cf26ef16050f4650cf668b59b5c826fccc8878ea3287e776310530b` |
| `ไฟล์ โม/38770-K58-T81 11500RPM.bin` | `0x0001` | 65536 | 1 | `4ba974d9b75f3b695c74faf95f56e39fa842c60b454208675c84fe92b5b50ae6` |
| `ไฟล์ โม/38770-K58-T81 13500RPM.bin` | `0x0001` | 65536 | 1 | `7d1dae4f9b48fbcc09ca67679a520d4298edcd219510eb17011a14e3958f8b82` |
| `ไฟล์ โม/38770-K58-T81_8000-17FFF.bin` | `0x0001` | 65536 | 2 | `23ba20913517b2ff39a42eb2f8bcc102529c05c05a3c423a80b69f6c91306669` |
| `ไฟล์ โม/K58-T81 E85+หอบ โด่ง.bin` | `0x0001` | 65536 | 1 | `bf45ef58c2ad7fbc01e8192dd4000f1054c9f5565917454169b99efac4ace72c` |
| `ไฟล์ โม/K58-T81 E85+หอบ+ยิง โด่ง.bin` | `0x0001` | 65536 | 1 | `3c5b5d88e46b1ffb630c100ef0f193bd9ddf7ffe06b9054497d3a41751da541d` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2016-2019/38770-K26-C31.bin` | `0x0001` | 65536 | 3 | `0cdf761a4cf26ef16050f4650cf668b59b5c826fccc8878ea3287e776310530b` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2017-2019/38770-K26-C31.bin` | `0x0001` | 65536 | 3 | `0cdf761a4cf26ef16050f4650cf668b59b5c826fccc8878ea3287e776310530b` |
| `ไฟล์เดิมโรงงาน/WAVE110-K58-T81/38770-K58-T81 WAVE110i .bin` | `0x0001` | 65536 | 2 | `23ba20913517b2ff39a42eb2f8bcc102529c05c05a3c423a80b69f6c91306669` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-K58-T81(2017)/38770-K58-T81-Original.bin` | `0x0001` | 65536 | 1 | `6374b82eb7dbf17ff4c043f7f22470e8f0ebaa85b803f527a196d8ed365760bd` |

### K0FA103 — 2 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `2021 S6/38770-K0F-T01 มั้งกี้/k0F-T01.bin` | `0x0001` | 98304 | 1 | `869da80cd7bcc4baaa3a23b53bdeceda589fc45f803697356d19695d6556bac1` |
| `ไฟล์เดิมโรงงาน/Z125M_K0F_2019/38770-K0F-A01.bin` | `0x0001` | 98304 | 1 | `71f3c6eef4229fe0eed69434dacf8082dacf5865b71249f514c6c01d52941def` |

### K15M101 — 1 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/38770 K15M  888 Cb150 คาเฟ่ ไฟกลม  13000RPM.bin` | `0x0001` | 65536 | 1 | `afc7152eec1f9b7ade937d08855c4c78138f31c09acc1f6767dee509f9faf4d2` |

### K1MA101 — 2 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `2021 S6/38770-K1M-T01 ดรีม/38770-K1M-T01.bin` | `0x0001` | 65536 | 2 | `19b1ec280f24da7264c6a64770e18f42e9c3ed111af027266cf4101f15ea5c3f` |
| `ไฟล์เดิมโรงงาน/38770-K1M-T01 ดรีม 2021/38770-K1M-T01.bin` | `0x0001` | 65536 | 2 | `19b1ec280f24da7264c6a64770e18f42e9c3ed111af027266cf4101f15ea5c3f` |

### K26P102 — 1 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์เดิมโรงงาน/Msx125 2020 gorm 96k/HONDA GROM 125 K26-G01STD.bin` | `0x0001` | 98304 | 1 | `9dcf36f234d507d9cdf6dc3293c3aebbf8ebaccb47aebbb90c3f346a76e765ae` |

### K28J103 — 2 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์เดิมโรงงาน/CRF110F_KYK_2019-/38770-KYK-D12.bin` | `0x0001` | 65536 | 2 | `33a0ab747586c873d4e126bd3491410c4a236da589cdeb4b314e95680f565f58` |
| `ไฟล์เดิมโรงงาน/CRF110F_KYK_2019/38770-KYK-D12.bin` | `0x0001` | 65536 | 2 | `33a0ab747586c873d4e126bd3491410c4a236da589cdeb4b314e95680f565f58` |

### K2EA103 — 1 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `2021 S6/38770-K2E-T02 CT125/38770-K2E-T02.bin` | `0x0001` | 98304 | 1 | `385801f0ee78441d705e726f800b406a1aca8b8832e419c5fc5208f065037976` |

### K45N101 — 3 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `CBR 150 CC/CBR 150 R K45 - TA1/K45-TA1 CBR 150 R.bin` | `0x0001` | 65536 | 1 | `5d2868abc95f1474176c17c088ac8caddb6ecdb117179bd3ba9c2e742f88f554` |
| `ไฟล์ โม/cbr150inew2019.bin` | `0x0001` | 65536 | 2 | `a3c3fb7fe14fabeea21ebf43e2087decf0f1b5cadbfbf7d0adfa08a8dae8f7e0` |
| `ไฟล์เดิมโรงงาน/cbr150inew2019.bin` | `0x0001` | 65536 | 2 | `a3c3fb7fe14fabeea21ebf43e2087decf0f1b5cadbfbf7d0adfa08a8dae8f7e0` |

### K58M101 — 7 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/38770 K58M TC1 New Wave110i  11500RPM.bin` | `0x0001` | 65536 | 1 | `865d13ae1e3e858eec32c8e1623549c8e9ba6edb15968b58072e5dec4875e7dc` |
| `ไฟล์ โม/38770 K58M TC1 New Wave110i  13000RPM.bin` | `0x0001` | 65536 | 1 | `f166275022e45c30b6da384c3bdd71a98b904ee86e7f05abcb064947bd2fbd67` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC1-TH- 110led/ori alonza38770-K58M-TC1-TH-.bin` | `0x0001` | 65536 | 1 | `8eaaef4d4d296f9950dc1b8779f2f37747c63f2949084d8ffb083512a3ba417c` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC2-TH- 110led/38770-K58-TC2.bin` | `0x0001` | 65536 | 1 | `14f2babd7e0f6362301b81b7e8af703144ed95e78d69ab67c6f8dc637dbbd1ee` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC2-TH- 110led/38770-K58-TC2.bin รอบ10500หอบ.bin` | `0x0001` | 65536 | 1 | `a56f14782ffe11a25ee1c8d1f30666bdada649c323aad65e25fb69a1d1494c94` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC2-TH- 110led/38770-K58-TC2.bin รอบ10500หอบ.bin1.bin00.bin` | `0x0001` | 65536 | 1 | `41db0745ea17caac2b76044c52ddd2666142840426836716507ec794d3f1efbd` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC2-TH- 110led/38770-K58-TC2.bin หอบรอบ11000 ช่างพล รถฟลุ๊ค.bin` | `0x0001` | 65536 | 1 | `efb90ccaa7249e1932c7e876659f9c58a9040628729d9269c6f218e389720130` |

### K73K101 — 3 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/38770-K73-M62  New Wave125i ปลาวาฬ 11500RPM.bin` | `0x0001` | 65536 | 1 | `f5f32f82e2bff27ed3b9ad185a48c660e8929c17428d0e728950fe863a333704` |
| `ไฟล์ โม/38770-K73-M62  New Wave125i ปลาวาฬ 13000RPM.bin` | `0x0001` | 65536 | 1 | `159d0f4514777e389c5c08f2cc86e00e9ead73f3f74b2556349a5f41666dd987` |
| `ไฟล์เดิมโรงงาน/125 led/38770-K73-T61.bin` | `0x0001` | 65536 | 1 | `e4dac49467196c7bfd25c87f8e8ff41ca8e3f722220cb97dbf1bc9017b61b911` |

### K76L102 — 3 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/38770 K76 T62 New Dream supercub 11500RPM.bin` | `0x0001` | 65536 | 1 | `38eb026859fe9c1a895395468043f0b9d8dcb1280b18aa66b5ddc0117fcdacdd` |
| `ไฟล์ โม/38770 K76 T62 New Dream supercub 13500RPM.bin` | `0x0001` | 65536 | 1 | `a54d63c797f483ac4554dd324bac0f19d7d7b5bddf1638a9dd6d8451c8edd856` |
| `ไฟล์เดิมโรงงาน/New-Dream-supercub K76-T62/38770-K76-T62-ตลับเกมส์-New-Dream-supercub.bin` | `0x0001` | 65536 | 1 | `e2eb485ae2a790bb72fb123ceda6dfc3a0138eaaf9f744fb93e095b89619d991` |

### K94A102 — 1 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `CBR 150 CC/K94 - T02/K94 - T02new.bin` | `0x0001` | 98304 | 1 | `47ec619dc1fdb8aaf87c47c7c7d992be539d7d69a2ef735df131df50cad9c774` |

### KWWM30B — 2 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `Honda ออโต้/Click 110 KVB - S53  48 KB  RemapKorat/KVB-S53.bin` | `0x7601` | 49152 | 1 | `5025a42570532cbd0f6267e37495a23e114b2d30f19874655888f31c0258516c` |
| `ไฟล์ โม/Wave 110i เก่า Mo1_น้ำมัน5__รอบ12500.bin` | `0x7601` | 49152 | 1 | `99c69cc34784d2c1dd23af1d3929008b933936607d31f27be2fc072511338950` |

### KWWM30D — 26 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `ไฟล์ โม/38770-KWW-643   ลูกเดิม.bin` | `0x7601` | 49152 | 1 | `fa04ca0d2c5f9939580d8b083503af2f4b349cb3dc9ed8c6cc0e854d20ab6dc6` |
| `ไฟล์ โม/38770-KWW-643-ปลดรอบ11500 เพิ่มน้ำมัน10_.bin` | `0x7601` | 49152 | 1 | `a0a0a4db3fa2e9f8f82b3deb742d127304528e3f0b94940b8186ac9fc57eaa8e` |
| `ไฟล์ โม/38770-KWW-643-โมไฟล์64+หออบ.bin` | `0x7601` | 49152 | 1 | `49aa44b6bb54ca8a059cb16afb9ff906f48b6d7240124e831cd4f28d0f539cfb` |
| `ไฟล์ โม/38770-KWW-643-โมไฟล์64.bin` | `0x7601` | 49152 | 1 | `62da7ea15231e73c54172b83f60546b3533cf3c652737615b892b6c02df66ec2` |
| `ไฟล์ โม/38770-KWW-643_ลูกเดิม+แคม.bin` | `0x7601` | 49152 | 1 | `e3612f4c80e91ddb4efdc76f61947cb27e6a8964cd88ab064a1a895f53f61eb6` |
| `ไฟล์ โม/38770-KWW-643_ลูกเดิม+แคมไล่E85.bin` | `0x7601` | 49152 | 1 | `3fe26b0d1d7a8f01b4c83f1a0c3a1068f5673ad04042a994e4290b935983d7e5` |
| `ไฟล์ โม/38770-KYZ-T03_เดิมแคมรอบ11000.bin` | `0x7601` | 49152 | 1 | `fd9ff2c3db8ce84a6ed217941de9dd61ce798b8ac7e408fd41d77fe74b7efe35` |
| `ไฟล์ โม/38770-KZV-T03_ลูกเดิมกราฟไฟ110เก่า.bin` | `0x7601` | 49152 | 1 | `0a6c2de3d764a853d7a7a14ccc1661a7e89a9f0c24ea2da155f0f950b086f217` |
| `ไฟล์ โม/48 kb/38770-K03-T61   48Bit 10500 RPM.bin` | `0x7601` | 49152 | 1 | `468fe4c7a95e41734fca1f66290c5cb8526cad7f31fefd248d399d3aab1d7488` |
| `ไฟล์ โม/48 kb/38770-K03-T61   48Bit 11500 RPM.bin` | `0x7601` | 49152 | 1 | `81b5149ec117a91df84eb2a0e187aa581670fe27666c8ceba60c5fa6343ba23b` |
| `ไฟล์ โม/48 kb/38770-K03-T61   48Bit 13000 RPM.bin` | `0x7601` | 49152 | 1 | `a9c8b58001e974c860867918893728ee923234a3c40d9643d7c29f1b3c4c9caf` |
| `ไฟล์ โม/48 kb/38770-KWW-C52  13000RPM.bin` | `0x7601` | 49152 | 1 | `5a7160b6a59dcd3bab51426f94d671eaf720183113796b660614fd9db86cc2a1` |
| `ไฟล์ โม/48 kb/38770-KYZ-T03  11500RPM.bin` | `0x7601` | 49152 | 1 | `3aa106f22d39150ece70f1dde5fdd43fa92cf1fe926a372a0c7905f8a62c5acb` |
| `ไฟล์ โม/48 kb/38770-KYZ-T03  13000RPM.bin` | `0x7601` | 49152 | 1 | `2249ca313ba38f9541d285027e4c6f9c0540e93395cd68535f243a86dcfc9736` |
| `ไฟล์เดิมโรงงาน/SUPER CUP-KZV-T03/38770-KZV-T03.bin` | `0x7601` | 49152 | 3 | `9c5f630ff628314554647966d04a86cb735d7d155124a34691deb04adbce8ce4` |
| `ไฟล์เดิมโรงงาน/SuperCup 38770-KZV-T01-T03(2011)/38770-KZV-T03-Original.bin` | `0x7601` | 49152 | 2 | `698aa0d92d0f12583db6cd9b8297a909ade64e01e8e8b14bfc5a28f470b690af` |
| `ไฟล์เดิมโรงงาน/SuperCup 38770-KZV-T01-T03(2011)/38770-KZV-T03_Original.bin` | `0x7601` | 49152 | 2 | `698aa0d92d0f12583db6cd9b8297a909ade64e01e8e8b14bfc5a28f470b690af` |
| `ไฟล์เดิมโรงงาน/WAVE110_KWW-643/38770-KWW-643.bin` | `0x7601` | 49152 | 1 | `67324d40a2a7bf38051ea1c5024ca222a40fb6a94f8533246f1c29b88e72561b` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-K03-T61(2013)/38770-K03-T61-Original.bin` | `0x7601` | 49152 | 3 | `9c5f630ff628314554647966d04a86cb735d7d155124a34691deb04adbce8ce4` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-K03-T61(2013)/38770-K03-T61_Original.bin` | `0x7601` | 49152 | 3 | `9c5f630ff628314554647966d04a86cb735d7d155124a34691deb04adbce8ce4` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-KWW-642_643(2011-2012)/38770-KWW-643-Original.bin` | `0x7601` | 49152 | 2 | `85ea6e34a06f9d6f7bb65c05ada695bc0f94f44e343ce2833f765714cdd65133` |
| `ไฟล์เดิมโรงงาน/Wave110i 38770-KWW-642_643(2011-2012)/38770-KWW-643_Original.bin` | `0x7601` | 49152 | 2 | `85ea6e34a06f9d6f7bb65c05ada695bc0f94f44e343ce2833f765714cdd65133` |
| `ไฟล์เดิมโรงงาน/WAVE125_KYZ-T03/38770-KYZ-T03.bin` | `0x7601` | 49152 | 1 | `f72a672e37ab7755197311b41b2af3be33531554c32770d88b01340f6f4e6484` |
| `ไฟล์เดิมโรงงาน/Wave125i 38770-KYZ-T03(2012)/38770-KYZ-T03_4000-FFFF.bin` | `0x7601` | 49152 | 2 | `78aa2272448caca4dd9245e32e747f342f16a048b8a3a172e000ec0104db9055` |
| `ไฟล์เดิมโรงงาน/Wave125i 38770-KYZ-T03(2012)/38770-KYZ-T03_Original.bin` | `0x7601` | 49152 | 2 | `78aa2272448caca4dd9245e32e747f342f16a048b8a3a172e000ec0104db9055` |
| `ไฟล์เดิมโรงงาน/เวฟ110 i สเต็ป4รุ่นแรกท่อรอด 48k/38770-KWW-643-642_4000-FFFF.bin` | `0x7601` | 49152 | 1 | `8f70a416f86cc90ea675d50bcee8b84c3e70a8b177790aa5abe876f4e8cfce91` |

### KWWM404 — 39 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `Honda ออโต้/Scoopy i  K16 - 901  48 KB   RemapKorat/k16-901 ori.bin` | `0x7601` | 49152 | 1 | `b97ce839788e262385c708719e22878713a331691850ddb654e0e0d7c01f76fb` |
| `Honda ออโต้/Scoopy i  K16 - H01  48 KB  RemapKorat/K16-H01   scoppy  48kb.bin` | `0x7601` | 49152 | 2 | `8dab65b12834ef2d9f9a2270a272629f1465ffb2c4e0893abeffd61b1b7175de` |
| `Honda ออโต้/Spacy i  KZL - C03  48 KB  RemapKorat/Spacy-i  - KZL - C03  48KB.bin` | `0x7601` | 49152 | 1 | `d7d31f6c005225f03ba466290e3b24f3081cba2631c6df17cdea8335cb1f808d` |
| `ไฟล์ โม/48 kb/38770-k16-b01.bin 11500 RPM  7066.bin` | `0x7601` | 49152 | 1 | `6b491178a64378bd3e9fe32d8beddc93e24abc4532ede04e4fc7a58870ad6fdf` |
| `ไฟล์ โม/48 kb/38770-K25-901 11500RPM.bin` | `0x7601` | 49152 | 1 | `ac6912b3afb98a676a84c6cf2f41ef9b09acc2997c0ad875d35bb261787fa597` |
| `ไฟล์ โม/48 kb/38770-K25A-901  11500RPM.bin` | `0x7601` | 49152 | 1 | `d0ce27caeeb81498b0a4becc35b1feb5c7e4288582b5573044be091660e0a9d6` |
| `ไฟล์ โม/48 kb/38770-K25A-901  13000RPM.bin` | `0x7601` | 49152 | 1 | `6308fa03da8bce039e4160f0db26f7156d6112ef50888f9976ba68b735e19544` |
| `ไฟล์ โม/48 kb/38770-K26-901   14000.bin` | `0x7601` | 49152 | 2 | `08585977b8a30969f510f171150f1e9e421a3dd2d54de9ff4f432a102348a78d` |
| `ไฟล์ โม/48 kb/38770-K26-901 mo 14000.bin` | `0x7601` | 49152 | 2 | `08585977b8a30969f510f171150f1e9e421a3dd2d54de9ff4f432a102348a78d` |
| `ไฟล์ โม/48 kb/38770-K26-911  10500RPM.bin` | `0x7601` | 49152 | 1 | `6146eaff943f567ad6a7bf1659ba3c4db00ce9e96e1df98a0e2efb26fb8cb33f` |
| `ไฟล์ โม/48 kb/38770-K26-911  11500RPM.bin` | `0x7601` | 49152 | 1 | `311a003d6048eeed86fc5fc49b31e101ab0496d0a212972b8088153cd576e212` |
| `ไฟล์ โม/48 kb/38770-K26-911  13000RPM.bin` | `0x7601` | 49152 | 1 | `8109dd2103ee4f8ef3593e2344722fe1788692fb9d3980992867600debd39479` |
| `ไฟล์ โม/48 kb/38770-K26-911-mod03  12500  เบิ้ลตัดเปิดรอบ non.bin` | `0x7601` | 49152 | 1 | `8186a33c0124293f50e3791cf920872317226535f9b9d0878932caa894737965` |
| `ไฟล์ โม/48 kb/38770-K26-921   11500RPM.bin` | `0x7601` | 49152 | 1 | `b1392ae09d12c2ef080a1557e6821a5d1e3587ad10ce4b38587b986ccbef2a64` |
| `ไฟล์ โม/48 kb/38770-K26-921   13000RPM.bin` | `0x7601` | 49152 | 1 | `b3db4bd666b6829f2a9063c689bb80f54651ea98dd49c4a183147a1d806ebc30` |
| `ไฟล์ โม/48 kb/38770-K26-931 11500RPM.bin` | `0x7601` | 49152 | 1 | `419ca9fb96a73942d63ca505e37b989287f8f5c67ac419fc07e0ce501e60d7d1` |
| `ไฟล์ โม/48 kb/38770-K26-931 13000RPM.bin` | `0x7601` | 49152 | 1 | `ac05e9c038087bc183be15b7800a2f8384f7e7c539db79bc94b24860ee596045` |
| `ไฟล์ โม/48 kb/38770-KWW-642 10500 RPM.bin` | `0x7601` | 49152 | 1 | `dfabe223c9b76566a276d486f3750a6018c7070f2cfbc9d8fee2de8abd169b41` |
| `ไฟล์ โม/48 kb/38770-KWW-642 11500 RPM.bin` | `0x7601` | 49152 | 1 | `3d0dc34c11759f8c220726ec75c7158140bbe0dc9806ba093a54546e32350150` |
| `ไฟล์ โม/48 kb/38770-KWW-642 13000 RPM.bin` | `0x7601` | 49152 | 1 | `3825441bd5a4ea4e20d5f005d70755a69a8d5d94ada428d3a2fff4a55016931d` |
| `ไฟล์ โม/48 kb/38770-KWW-642 18000 RPM.bin` | `0x7601` | 49152 | 1 | `d32952238897784db79445bdc079f1d10f70e30856ea6ed602bc05130352612b` |
| `ไฟล์ โม/48 kb/48kb ปลดรอบ NEWเพิ่มน้ำมัน.bin` | `0x7601` | 49152 | 1 | `ce82784c4b8e9058fea3d95bf35faade6e65c1bbcbb38df79d7b0dcdd68ef55f` |
| `ไฟล์ โม/48 kb/48kb ปลดรอบ.bin` | `0x7601` | 49152 | 1 | `7e5649f1272a1170499ce3bf3bab7db858c267e2bf4f91ec234076cb8e87e9c4` |
| `ไฟล์ โม/48 kb/48kbเดินหอบปลดรอบ13000.bin` | `0x7601` | 49152 | 1 | `286e7e6a395aa23d0e7b3a6394ae153e6727dc8973f16b3cb393111c9fda5148` |
| `ไฟล์ โม/48 kb/48kbเปิดรอบ16000.bin` | `0x7601` | 49152 | 2 | `c814590edae0d468a05c19f78ccf7ab73c29ad8704446825c34fc569e8d2e65c` |
| `ไฟล์ โม/48 kb/HRC 13500 RPM.bin 48kb LTFT.bin` | `0x7601` | 49152 | 1 | `c5ec0e57da52ff260dcefaf78b4365849a3213f0668c83d07f23d80f6a992410` |
| `ไฟล์ โม/48 kb/Standalone.bin` | `0x7601` | 49152 | 2 | `caa7045084774b498af4be01767ef50d3a4c237e5f49f7dbea99685fb56f6730` |
| `ไฟล์ โม/48kbเปิดรอบ16000.bin` | `0x7601` | 49152 | 2 | `c814590edae0d468a05c19f78ccf7ab73c29ad8704446825c34fc569e8d2e65c` |
| `ไฟล์ โม/MSX 38770-K26-901-ลูก55หัวฉีดJรอบ11000+หอบ.bin` | `0x7601` | 49152 | 1 | `2ffe10e12b399e48c0d4aef693a2cd72164d20bd59ef412933a24cdb46973bb9` |
| `ไฟล์ โม/MSX 38770-K26-901-ลูก55หัวฉีดJรอบ11000.bin` | `0x7601` | 49152 | 1 | `81ba304c799832fa820ebed3772a88c63471636536d477dbd48843cc9202bb7a` |
| `ไฟล์ โม/MSX 38770-K26-901-ลูก56ชัก3+หอบ.bin` | `0x7601` | 49152 | 1 | `2e42f9001c0e0140d2e3456d242e438d13569ce0ff1379952806594335683383` |
| `ไฟล์ โม/MSX 38770-K26-901-ลูกเดิม+แคมเปิดรอบ11000.bin` | `0x7601` | 49152 | 1 | `cc575b2cecda6a59d1f9e421a4ce985a87b3bb39c028cae6e785a63edebe2901` |
| `ไฟล์ โม/MSX-2015เดิม+แคมเปิดรอบ11000+หอบ.bin` | `0x7601` | 49152 | 1 | `f1680d913dbdcd42a78f81561a3e380db03955f7813c75ddfecc4d7081ea1aea` |
| `ไฟล์ โม/Standalone.bin` | `0x7601` | 49152 | 2 | `caa7045084774b498af4be01767ef50d3a4c237e5f49f7dbea99685fb56f6730` |
| `ไฟล์เดิมโรงงาน/MSX 38770-K26-901(2015)/MSX 38770-K26-901-Original.bin` | `0x7601` | 49152 | 1 | `1cb9aec7a1a733fb991c5d630acf5f5eb5fbae0613285a26325bff3f0f2ce880` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2013-2015/38770-K26-911.bin` | `0x7601` | 49152 | 2 | `0f63297e3dce62ae9ce8aaec0652a03c0df77963d71720db5f573ea185329fa3` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2013-2015/38770-K26-931.bin` | `0x7601` | 49152 | 1 | `1389e3c467bd2c0644d2a39f56198b3a4f3c155a04e202a1f4f08b9895e27f09` |
| `ไฟล์เดิมโรงงาน/MSX125_K26_2014-2016/38770-K26-911.bin` | `0x7601` | 49152 | 2 | `0f63297e3dce62ae9ce8aaec0652a03c0df77963d71720db5f573ea185329fa3` |
| `ไฟล์เดิมโรงงาน/สกูปปี้/38700-K16-B01-ออริ.bin` | `0x7601` | 49152 | 2 | `8dab65b12834ef2d9f9a2270a272629f1465ffb2c4e0893abeffd61b1b7175de` |

### X58M101 — 2 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `2021 S6/38770-k2J-T01 110i 2021/38770-K2J-T01.bin` | `0x0001` | 65536 | 2 | `7a573cd0a9debe50066348b429666db25672667c6c1026e6d136987eebde0655` |
| `ไฟล์เดิมโรงงาน/38770-k2J-T01 110i 2021/38770-K2J-T01.bin` | `0x0001` | 65536 | 2 | `7a573cd0a9debe50066348b429666db25672667c6c1026e6d136987eebde0655` |

### UNKNOWN / NO CANDIDATE ID — 28 file record(s)

| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |
|---|---:|---:|---:|---|
| `2021 S6/38770-k2J-T01 110i 2021/38770-K2J-T01-003.bin` | — | 65536 | 2 | `ea4815f95d340c1da874f230e471f0c658ebb6d4c5f9d9decfeaba7e7329166d` |
| `CBR 150 CC/KPP - T03/KPP-T03-DFEF.bin` | — | 57344 | 1 | `b5629a26870fd7f29084fff7cd6140e1cb31016adeeed8339367fa83c157a284` |
| `ไฟล์ โม/38770-K0F-A01 11500RPM.bin` | — | 65536 | 1 | `98bcfc8511969013491298e4870a6d4d02217af6c907f4167d7be0da82ad4fd8` |
| `ไฟล์ โม/38770-K58-TC2  ลูกค้า.bin` | — | 65536 | 2 | `a57991c05d3df0bde2794dd66fcdfe5f653b1169c8dfe52874e242645aec5d70` |
| `ไฟล์ โม/38770-K58-TC2  ลูกค้า2.bin` | — | 65536 | 2 | `a57991c05d3df0bde2794dd66fcdfe5f653b1169c8dfe52874e242645aec5d70` |
| `ไฟล์ โม/38770-K58-TC2 พี่หนึ่ง ลูกค้า.bin` | — | 65536 | 1 | `d6efdb818e29faa0f51caaa23f4bba4d0e3199e83639308acdea4172f09174a5` |
| `ไฟล์ โม/38770-K58-TC2 พี่หนึ่ง ลูกค้า2.bin` | — | 65536 | 1 | `e2fe12cbfd8e69bcdf3e143dd0a3cca6a5fda2c219250a6b6c7cbc4baff8e2c0` |
| `ไฟล์ โม/38770-K58-TC2 พี่หนึ่ง ลูกค้า3.bin` | — | 65536 | 1 | `6e012661fc8721f6b09e9e52d0ab38a586e79057f515dcd060f3080cb108e7ad` |
| `ไฟล์ โม/38770-K58-TC2 พี่หนึ่ง ลูกค้า4.bin` | — | 65536 | 1 | `e4a9400f6cead70b14f69286c25a1f3acbb6c4e24e8aa4fb558023052e108702` |
| `ไฟล์ โม/38770-K58-TC2 พี่หนึ่ง ลูกค้า5.bin` | — | 65536 | 1 | `072964a13ab1272990fed3e9bf615248a7cf41fddabe5d7ed6452caf7d2e19a1` |
| `ไฟล์ โม/48 kb/48kb  MOD  4 12500RPM.bin` | — | 49152 | 1 | `96089960dfd5f9d265527feeeef74d50761992c85462e69d824d08c639f05042` |
| `ไฟล์ โม/48 kb/WinOLS 11943.ols MOD  4 Pxxx 0000.bin` | — | 49152 | 1 | `0f0d3c8f157eb079752dcf4cffef3ecd1073cf89727f6009913515a6cdc19543` |
| `ไฟล์ โม/56kb/38770-KWW-601 13000RPM.bin` | — | 57344 | 1 | `4f1686e55294003cf40b77233f97cedca9b8105930f7adbacf1b004b4b916e1b` |
| `ไฟล์ โม/56kb/38770-KWW-601 Mo.bin` | — | 57344 | 1 | `7534fb7615519e0c3d81a7ea24019cca97b3195a85c96f439c8bad881ba938e5` |
| `ไฟล์ โม/56kb/38770-KYL-T01  11000RPM.bin` | — | 57344 | 1 | `cf7801846fa2b125b6f75ac8bd1a39d0ca6ccad9487d6de1753d7a31324f1a46` |
| `ไฟล์ โม/56kb/38770-KYL-T01  13000RPM.bin` | — | 57344 | 1 | `93d2256bbe6c80bf637c6dd477542e0162d4c59ece72ea10df7446749da2dd0d` |
| `ไฟล์ โม/56kb/38770-KYL-T01 18000RPM.bin` | — | 57344 | 1 | `bc5a36c2c4f2dae8db1b16f543d3eecf8ef98118aeada6ca3ce98dae4a771cdd` |
| `ไฟล์ โม/56kb/56kb เปิดรอบ 11500RPM.bin` | — | 57344 | 1 | `38eb2ffcf4ef125b3e074a2f2f793fc1ea0a62ffeba05204d2ea667875ed138f` |
| `ไฟล์ โม/56kb/56kb เปิดรอบ.bin` | — | 57344 | 1 | `937c208e27f93d7ea33f4848653cb22abc165b32d96e412b9a5c6ebd57061665` |
| `ไฟล์ โม/ปลาวาล-ทุกปี-mod-new.bin` | — | 65536 | 1 | `0a2d00cc853656168e9a12c0da6d91fa0604af09f0ed45c498d4d5e6094e2142` |
| `ไฟล์เดิมโรงงาน/110 s3/38770-KWW-601.bin` | — | 57344 | 1 | `4fdd8c34ccd9ebef73f38228f56c3dd9886635f4b6963bd908b53906cf090d50` |
| `ไฟล์เดิมโรงงาน/38770-k2J-T01 110i 2021/38770-K2J-T01-003.bin` | — | 65536 | 2 | `ea4815f95d340c1da874f230e471f0c658ebb6d4c5f9d9decfeaba7e7329166d` |
| `ไฟล์เดิมโรงงาน/38770-K58M-TC2-TH- 110led/38770-K58-TC2.bin ppppp.bin` | — | 65536 | 1 | `0c0e8badcdb9231573e38098e81ef81d12df0c4d6ad2576095446b881dbe9f40` |
| `ไฟล์เดิมโรงงาน/CHF50_KYT_2013-2015/38770-KYT-901.bin` | — | 57344 | 1 | `f1b5a06431ec6b3b68f1443e6c27a25ba5fbd82af08a1a8bbecc79e59af25812` |
| `ไฟล์เดิมโรงงาน/CRF450R-HRC_EKCJ_2009-2012/38770-EKCJ-J000.bin` | — | 262144 | 1 | `800c7118294db762638171859af02a638d7330d441969f6d0f04d0f03a1e00db` |
| `ไฟล์เดิมโรงงาน/CRF450R_MEN_2009-2012/38770-MEN-E21.bin` | — | 262144 | 1 | `f100797699934904c48f3d86a5e7e67826be6ae7998729bc1797decae2030694` |
| `ไฟล์เดิมโรงงาน/ไฟเลี้ยวบังลม/125-wave-บังรม-38770-KYL-T01(1).bin` | — | 57344 | 2 | `6fd4a88678f38348d7494be04ab3ae122b3ae4df2e6fb65c5fde4a1ec79a384f` |
| `ไฟล์เดิมโรงงาน/ไฟเลี้ยวบังลม/125-wave-บังรม-38770-KYL-T01.bin` | — | 57344 | 2 | `6fd4a88678f38348d7494be04ab3ae122b3ae4df2e6fb65c5fde4a1ec79a384f` |
