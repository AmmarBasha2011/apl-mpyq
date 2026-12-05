"""مولّد تلقائياً — مكتبة mpyq لـ APL.

مكتبة mpyq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpyq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPYQ_FUNCS = {
    "مبيق_MPQ_ارتشيف": "mpyq.MPQArchive",
    "مبيق_MPQ_ارتشيف_اقرأ_تابل": "mpyq.MPQArchive.read_table",
    "مبيق_MPQ_ارتشيف_اقرأ_ملف": "mpyq.MPQArchive.read_file",
    "مبيق_MPQ_ارتشيف_اقرأ_هيدير": "mpyq.MPQArchive.read_header",
    "مبيق_MPQ_ارتشيف_برينت_بلوك_تابل": "mpyq.MPQArchive.print_block_table",
    "مبيق_MPQ_ارتشيف_برينت_فيليس": "mpyq.MPQArchive.print_files",
    "مبيق_MPQ_ارتشيف_برينت_هاش_تابل": "mpyq.MPQArchive.print_hash_table",
    "مبيق_MPQ_ارتشيف_برينت_هيديرس": "mpyq.MPQArchive.print_headers",
    "مبيق_MPQ_ارتشيف_جلب_هاش_تابل_ينتري": "mpyq.MPQArchive.get_hash_table_entry",
    "مبيق_MPQ_ارتشيف_يكستراكت": "mpyq.MPQArchive.extract",
    "مبيق_MPQ_ارتشيف_يكستراكت_إلى_ديسك": "mpyq.MPQArchive.extract_to_disk",
    "مبيق_MPQ_ارتشيف_يكستراكت_فيليس": "mpyq.MPQArchive.extract_files",
    "مبيق_MPQ_بلوك_تابل_ينتري": "mpyq.MPQBlockTableEntry",
    "مبيق_MPQ_ملف_هيدير": "mpyq.MPQFileHeader",
    "مبيق_MPQ_ملف_هيدير_يكست": "mpyq.MPQFileHeaderExt",
    "مبيق_MPQ_هاش_تابل_ينتري": "mpyq.MPQHashTableEntry",
    "مبيق_MPQ_وسير_بيانات_هيدير": "mpyq.MPQUserDataHeader",
    "مبيق_مين": "mpyq.main",
}

MPYQ_CONSTS = {
    "مبيق_MPQ_FILE_FIX_KEY": "mpyq.MPQ_FILE_FIX_KEY",
    "مبيق_MPQ_FILE_احذف_ماركير": "mpyq.MPQ_FILE_DELETE_MARKER",
    "مبيق_MPQ_FILE_سيكتور_CRC": "mpyq.MPQ_FILE_SECTOR_CRC",
    "مبيق_MPQ_FILE_سينجل_UNIT": "mpyq.MPQ_FILE_SINGLE_UNIT",
    "مبيق_MPQ_FILE_كومبريس": "mpyq.MPQ_FILE_COMPRESS",
    "مبيق_MPQ_FILE_يكسيستس": "mpyq.MPQ_FILE_EXISTS",
    "مبيق_MPQ_FILE_يمبلود": "mpyq.MPQ_FILE_IMPLODE",
    "مبيق_MPQ_FILE_ينكريبتيد": "mpyq.MPQ_FILE_ENCRYPTED",
}

IMPORT_MODULES = ['mpyq']
IMPORT_CHECK = r"(?<![\w.])(?:mpyq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPYQ_HELP = [
    "# mpyq - مكتبة mpyq للغة APL",
]

_MPYQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpyq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPYQ_CONSTS:
        return MPYQ_CONSTS[word]
    if word in MPYQ_FUNCS:
        return MPYQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPYQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPYQ_TOKEN.sub(_mpyq_replace, text)
