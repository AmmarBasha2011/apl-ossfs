Last updated: 2026-12-12

# مكتبة ossfs للغة APL

مكتبة ossfs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ossfs`.

## التثبيت

```
عمار مكتبة تحميل ossfs
```

أو من داخل مشروعك:

```apl
استورد ossfs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ossfs`، فلازم تكون متسطبة:

```
pip install ossfs
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 36، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسفس_أساس_أساس_OSS_ملف_سيستيم` | `ossfs.base.BaseOSSFileSystem` | دالة |
| `وسفس_أساس_أساس_OSS_ملف_سيستيم_تاوتش` | `ossfs.base.BaseOSSFileSystem.touch` | دالة |
| `وسفس_أساس_أساس_OSS_ملف_سيستيم_ضبط_يندبوينت` | `ossfs.base.BaseOSSFileSystem.set_endpoint` | دالة |
| `وسفس_أساس_أساس_OSS_ملف_سيستيم_قسّم_مسار` | `ossfs.base.BaseOSSFileSystem.split_path` | دالة |
| `وسفس_أساس_أساس_OSS_ملف_سيستيم_ينفاليدات_ذاكرة_مؤقتة` | `ossfs.base.BaseOSSFileSystem.invalidate_cache` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم` | `ossfs.async_oss.AioOSSFileSystem` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_أغلق_سيسيون` | `ossfs.async_oss.AioOSSFileSystem.close_session` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_ألحق_وبجيكت` | `ossfs.async_oss.AioOSSFileSystem.append_object` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_تشيكسوم` | `ossfs.async_oss.AioOSSFileSystem.checksum` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_جلب_وبجيكت` | `ossfs.async_oss.AioOSSFileSystem.get_object` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_ضبط_سيسيون` | `ossfs.async_oss.AioOSSFileSystem.set_session` | دالة |
| `وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_موديفيد` | `ossfs.async_oss.AioOSSFileSystem.modified` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم` | `ossfs.core.OSSFileSystem` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_ألحق_وبجيكت` | `ossfs.core.OSSFileSystem.append_object` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_بوت_ملف` | `ossfs.core.OSSFileSystem.put_file` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_بيب_ملف` | `ossfs.core.OSSFileSystem.pipe_file` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_تشيكسوم` | `ossfs.core.OSSFileSystem.checksum` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_جد` | `ossfs.core.OSSFileSystem.find` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_جلب_مسار` | `ossfs.core.OSSFileSystem.get_path` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_جلب_ملف` | `ossfs.core.OSSFileSystem.get_file` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_جلب_وبجيكت` | `ossfs.core.OSSFileSystem.get_object` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_رم` | `ossfs.core.OSSFileSystem.rm` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_سيجن` | `ossfs.core.OSSFileSystem.sign` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_كات_ملف` | `ossfs.core.OSSFileSystem.cat_file` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_كب_ملف` | `ossfs.core.OSSFileSystem.cp_file` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_كريتيد` | `ossfs.core.OSSFileSystem.created` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_لس` | `ossfs.core.OSSFileSystem.ls` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_معلومات` | `ossfs.core.OSSFileSystem.info` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_موديفيد` | `ossfs.core.OSSFileSystem.modified` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_وكي` | `ossfs.core.OSSFileSystem.ukey` | دالة |
| `وسفس_كور_OSS_ملف_سيستيم_يكسيستس` | `ossfs.core.OSSFileSystem.exists` | دالة |
| `وسفس_ملف_OSS_ملف` | `ossfs.file.OSSFile` | دالة |
| `وسفس_وتيلس_اس_بروجريس_هاندلير` | `ossfs.utils.as_progress_handler` | دالة |
| `وسفس_وتيلس_اسينك_بريتيفي_معلومات_نتيجة` | `ossfs.utils.async_prettify_info_result` | دالة |
| `وسفس_وتيلس_بريتيفي_معلومات_نتيجة` | `ossfs.utils.prettify_info_result` | دالة |
| `وسفس_يكسيبتيونس_ترانسلات_وس_خطأ` | `ossfs.exceptions.translate_oss_error` | دالة |
| `وسفس_أساس_TYPE_تشيكينج` | `ossfs.base.TYPE_CHECKING` | ثابت |
| `وسفس_أساس_افتراضي_BLOCK_SIZE` | `ossfs.base.DEFAULT_BLOCK_SIZE` | ثابت |
| `وسفس_أساس_افتراضي_POOL_SIZE` | `ossfs.base.DEFAULT_POOL_SIZE` | ثابت |
| `وسفس_أساس_سيمبل_ترانسفير_ثريشولد` | `ossfs.base.SIMPLE_TRANSFER_THRESHOLD` | ثابت |
| `وسفس_اسينك_وس_TYPE_تشيكينج` | `ossfs.async_oss.TYPE_CHECKING` | ثابت |
| `وسفس_اسينك_وس_افتراضي_BLOCK_SIZE` | `ossfs.async_oss.DEFAULT_BLOCK_SIZE` | ثابت |
| `وسفس_اسينك_وس_افتراضي_POOL_SIZE` | `ossfs.async_oss.DEFAULT_POOL_SIZE` | ثابت |
| `وسفس_اسينك_وس_سيمبل_ترانسفير_ثريشولد` | `ossfs.async_oss.SIMPLE_TRANSFER_THRESHOLD` | ثابت |
| `وسفس_كور_TYPE_تشيكينج` | `ossfs.core.TYPE_CHECKING` | ثابت |
| `وسفس_كور_افتراضي_BLOCK_SIZE` | `ossfs.core.DEFAULT_BLOCK_SIZE` | ثابت |
| `وسفس_كور_سيمبل_ترانسفير_ثريشولد` | `ossfs.core.SIMPLE_TRANSFER_THRESHOLD` | ثابت |
| `وسفس_ملف_TYPE_تشيكينج` | `ossfs.file.TYPE_CHECKING` | ثابت |
