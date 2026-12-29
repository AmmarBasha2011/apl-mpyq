Last updated: 2026-12-05

# مكتبة mpyq للغة APL

مكتبة mpyq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mpyq`.

## التثبيت

```
عمار مكتبة تحميل mpyq
```

أو من داخل مشروعك:

```apl
استورد mpyq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mpyq`، فلازم تكون متسطبة:

```
pip install mpyq
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 18، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مبيق_MPQ_ارتشيف` | `mpyq.MPQArchive` | دالة |
| `مبيق_MPQ_ارتشيف_اقرأ_تابل` | `mpyq.MPQArchive.read_table` | دالة |
| `مبيق_MPQ_ارتشيف_اقرأ_ملف` | `mpyq.MPQArchive.read_file` | دالة |
| `مبيق_MPQ_ارتشيف_اقرأ_هيدير` | `mpyq.MPQArchive.read_header` | دالة |
| `مبيق_MPQ_ارتشيف_برينت_بلوك_تابل` | `mpyq.MPQArchive.print_block_table` | دالة |
| `مبيق_MPQ_ارتشيف_برينت_فيليس` | `mpyq.MPQArchive.print_files` | دالة |
| `مبيق_MPQ_ارتشيف_برينت_هاش_تابل` | `mpyq.MPQArchive.print_hash_table` | دالة |
| `مبيق_MPQ_ارتشيف_برينت_هيديرس` | `mpyq.MPQArchive.print_headers` | دالة |
| `مبيق_MPQ_ارتشيف_جلب_هاش_تابل_ينتري` | `mpyq.MPQArchive.get_hash_table_entry` | دالة |
| `مبيق_MPQ_ارتشيف_يكستراكت` | `mpyq.MPQArchive.extract` | دالة |
| `مبيق_MPQ_ارتشيف_يكستراكت_إلى_ديسك` | `mpyq.MPQArchive.extract_to_disk` | دالة |
| `مبيق_MPQ_ارتشيف_يكستراكت_فيليس` | `mpyq.MPQArchive.extract_files` | دالة |
| `مبيق_MPQ_بلوك_تابل_ينتري` | `mpyq.MPQBlockTableEntry` | دالة |
| `مبيق_MPQ_ملف_هيدير` | `mpyq.MPQFileHeader` | دالة |
| `مبيق_MPQ_ملف_هيدير_يكست` | `mpyq.MPQFileHeaderExt` | دالة |
| `مبيق_MPQ_هاش_تابل_ينتري` | `mpyq.MPQHashTableEntry` | دالة |
| `مبيق_MPQ_وسير_بيانات_هيدير` | `mpyq.MPQUserDataHeader` | دالة |
| `مبيق_مين` | `mpyq.main` | دالة |
| `مبيق_MPQ_FILE_FIX_KEY` | `mpyq.MPQ_FILE_FIX_KEY` | ثابت |
| `مبيق_MPQ_FILE_احذف_ماركير` | `mpyq.MPQ_FILE_DELETE_MARKER` | ثابت |
| `مبيق_MPQ_FILE_سيكتور_CRC` | `mpyq.MPQ_FILE_SECTOR_CRC` | ثابت |
| `مبيق_MPQ_FILE_سينجل_UNIT` | `mpyq.MPQ_FILE_SINGLE_UNIT` | ثابت |
| `مبيق_MPQ_FILE_كومبريس` | `mpyq.MPQ_FILE_COMPRESS` | ثابت |
| `مبيق_MPQ_FILE_يكسيستس` | `mpyq.MPQ_FILE_EXISTS` | ثابت |
| `مبيق_MPQ_FILE_يمبلود` | `mpyq.MPQ_FILE_IMPLODE` | ثابت |
| `مبيق_MPQ_FILE_ينكريبتيد` | `mpyq.MPQ_FILE_ENCRYPTED` | ثابت |
