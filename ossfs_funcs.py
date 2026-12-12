"""مولّد تلقائياً — مكتبة ossfs لـ APL.

مكتبة ossfs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ossfs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSSFS_FUNCS = {
    "وسفس_أساس_أساس_OSS_ملف_سيستيم": "ossfs.base.BaseOSSFileSystem",
    "وسفس_أساس_أساس_OSS_ملف_سيستيم_تاوتش": "ossfs.base.BaseOSSFileSystem.touch",
    "وسفس_أساس_أساس_OSS_ملف_سيستيم_ضبط_يندبوينت": "ossfs.base.BaseOSSFileSystem.set_endpoint",
    "وسفس_أساس_أساس_OSS_ملف_سيستيم_قسّم_مسار": "ossfs.base.BaseOSSFileSystem.split_path",
    "وسفس_أساس_أساس_OSS_ملف_سيستيم_ينفاليدات_ذاكرة_مؤقتة": "ossfs.base.BaseOSSFileSystem.invalidate_cache",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم": "ossfs.async_oss.AioOSSFileSystem",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_أغلق_سيسيون": "ossfs.async_oss.AioOSSFileSystem.close_session",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_ألحق_وبجيكت": "ossfs.async_oss.AioOSSFileSystem.append_object",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_تشيكسوم": "ossfs.async_oss.AioOSSFileSystem.checksum",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_جلب_وبجيكت": "ossfs.async_oss.AioOSSFileSystem.get_object",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_ضبط_سيسيون": "ossfs.async_oss.AioOSSFileSystem.set_session",
    "وسفس_اسينك_وس_يو_OSS_ملف_سيستيم_موديفيد": "ossfs.async_oss.AioOSSFileSystem.modified",
    "وسفس_كور_OSS_ملف_سيستيم": "ossfs.core.OSSFileSystem",
    "وسفس_كور_OSS_ملف_سيستيم_ألحق_وبجيكت": "ossfs.core.OSSFileSystem.append_object",
    "وسفس_كور_OSS_ملف_سيستيم_بوت_ملف": "ossfs.core.OSSFileSystem.put_file",
    "وسفس_كور_OSS_ملف_سيستيم_بيب_ملف": "ossfs.core.OSSFileSystem.pipe_file",
    "وسفس_كور_OSS_ملف_سيستيم_تشيكسوم": "ossfs.core.OSSFileSystem.checksum",
    "وسفس_كور_OSS_ملف_سيستيم_جد": "ossfs.core.OSSFileSystem.find",
    "وسفس_كور_OSS_ملف_سيستيم_جلب_مسار": "ossfs.core.OSSFileSystem.get_path",
    "وسفس_كور_OSS_ملف_سيستيم_جلب_ملف": "ossfs.core.OSSFileSystem.get_file",
    "وسفس_كور_OSS_ملف_سيستيم_جلب_وبجيكت": "ossfs.core.OSSFileSystem.get_object",
    "وسفس_كور_OSS_ملف_سيستيم_رم": "ossfs.core.OSSFileSystem.rm",
    "وسفس_كور_OSS_ملف_سيستيم_سيجن": "ossfs.core.OSSFileSystem.sign",
    "وسفس_كور_OSS_ملف_سيستيم_كات_ملف": "ossfs.core.OSSFileSystem.cat_file",
    "وسفس_كور_OSS_ملف_سيستيم_كب_ملف": "ossfs.core.OSSFileSystem.cp_file",
    "وسفس_كور_OSS_ملف_سيستيم_كريتيد": "ossfs.core.OSSFileSystem.created",
    "وسفس_كور_OSS_ملف_سيستيم_لس": "ossfs.core.OSSFileSystem.ls",
    "وسفس_كور_OSS_ملف_سيستيم_معلومات": "ossfs.core.OSSFileSystem.info",
    "وسفس_كور_OSS_ملف_سيستيم_موديفيد": "ossfs.core.OSSFileSystem.modified",
    "وسفس_كور_OSS_ملف_سيستيم_وكي": "ossfs.core.OSSFileSystem.ukey",
    "وسفس_كور_OSS_ملف_سيستيم_يكسيستس": "ossfs.core.OSSFileSystem.exists",
    "وسفس_ملف_OSS_ملف": "ossfs.file.OSSFile",
    "وسفس_وتيلس_اس_بروجريس_هاندلير": "ossfs.utils.as_progress_handler",
    "وسفس_وتيلس_اسينك_بريتيفي_معلومات_نتيجة": "ossfs.utils.async_prettify_info_result",
    "وسفس_وتيلس_بريتيفي_معلومات_نتيجة": "ossfs.utils.prettify_info_result",
    "وسفس_يكسيبتيونس_ترانسلات_وس_خطأ": "ossfs.exceptions.translate_oss_error",
}

OSSFS_CONSTS = {
    "وسفس_أساس_TYPE_تشيكينج": "ossfs.base.TYPE_CHECKING",
    "وسفس_أساس_افتراضي_BLOCK_SIZE": "ossfs.base.DEFAULT_BLOCK_SIZE",
    "وسفس_أساس_افتراضي_POOL_SIZE": "ossfs.base.DEFAULT_POOL_SIZE",
    "وسفس_أساس_سيمبل_ترانسفير_ثريشولد": "ossfs.base.SIMPLE_TRANSFER_THRESHOLD",
    "وسفس_اسينك_وس_TYPE_تشيكينج": "ossfs.async_oss.TYPE_CHECKING",
    "وسفس_اسينك_وس_افتراضي_BLOCK_SIZE": "ossfs.async_oss.DEFAULT_BLOCK_SIZE",
    "وسفس_اسينك_وس_افتراضي_POOL_SIZE": "ossfs.async_oss.DEFAULT_POOL_SIZE",
    "وسفس_اسينك_وس_سيمبل_ترانسفير_ثريشولد": "ossfs.async_oss.SIMPLE_TRANSFER_THRESHOLD",
    "وسفس_كور_TYPE_تشيكينج": "ossfs.core.TYPE_CHECKING",
    "وسفس_كور_افتراضي_BLOCK_SIZE": "ossfs.core.DEFAULT_BLOCK_SIZE",
    "وسفس_كور_سيمبل_ترانسفير_ثريشولد": "ossfs.core.SIMPLE_TRANSFER_THRESHOLD",
    "وسفس_ملف_TYPE_تشيكينج": "ossfs.file.TYPE_CHECKING",
}

IMPORT_MODULES = ['ossfs', 'ossfs.async_oss', 'ossfs.base', 'ossfs.core', 'ossfs.exceptions', 'ossfs.file', 'ossfs.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ossfs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSSFS_HELP = [
    "# ossfs - مكتبة ossfs للغة APL",
]

_OSSFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ossfs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSSFS_CONSTS:
        return OSSFS_CONSTS[word]
    if word in OSSFS_FUNCS:
        return OSSFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSSFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSSFS_TOKEN.sub(_ossfs_replace, text)
