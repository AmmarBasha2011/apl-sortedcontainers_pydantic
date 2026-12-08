"""مولّد تلقائياً — مكتبة sortedcontainers_pydantic لـ APL.

مكتبة sortedcontainers_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sortedcontainers_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SORTEDCONTAINERS_PYDANTIC_FUNCS = {
    "سورتيدكونتينيرس_بيدانتيك_قائمة_مرتبة": "sortedcontainers_pydantic.SortedList",
    "سورتيدكونتينيرس_بيدانتيك_قاموس_مرتب": "sortedcontainers_pydantic.SortedDict",
    "سورتيدكونتينيرس_بيدانتيك_مجموعة_مرتبة": "sortedcontainers_pydantic.SortedSet",
    "سورتيدكونتينيرس_بيدانتيك_مرتب_ضبط_بيدانتيك_انوتاتيون": "sortedcontainers_pydantic.SortedSetPydanticAnnotation",
    "سورتيدكونتينيرس_بيدانتيك_مرتب_قائمة_بيدانتيك_انوتاتيون": "sortedcontainers_pydantic.SortedListPydanticAnnotation",
    "سورتيدكونتينيرس_بيدانتيك_مرتب_قاموس_بيدانتيك_انوتاتيون": "sortedcontainers_pydantic.SortedDictPydanticAnnotation",
    "سورتيدكونتينيرس_بيدانتيك_مرتب_مفتاح_قائمة": "sortedcontainers_pydantic.SortedKeyList",
    "سورتيدكونتينيرس_بيدانتيك_مفتاح": "sortedcontainers_pydantic.Key",
    "سورتيدكونتينيرس_بيدانتيك_ونسوبورتيد_ساورك_نوع_خطأ": "sortedcontainers_pydantic.UnsupportedSourceTypeError",
}

SORTEDCONTAINERS_PYDANTIC_CONSTS = {
    "سورتيدكونتينيرس_بيدانتيك_TYPE_تشيكينج": "sortedcontainers_pydantic.TYPE_CHECKING",
}

IMPORT_MODULES = ['sortedcontainers_pydantic']
IMPORT_CHECK = r"(?<![\w.])(?:sortedcontainers_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SORTEDCONTAINERS_PYDANTIC_HELP = [
    "# sortedcontainers_pydantic - مكتبة sortedcontainers_pydantic للغة APL",
]

_SORTEDCONTAINERS_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sortedcontainers_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SORTEDCONTAINERS_PYDANTIC_CONSTS:
        return SORTEDCONTAINERS_PYDANTIC_CONSTS[word]
    if word in SORTEDCONTAINERS_PYDANTIC_FUNCS:
        return SORTEDCONTAINERS_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SORTEDCONTAINERS_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SORTEDCONTAINERS_PYDANTIC_TOKEN.sub(_sortedcontainers_pydantic_replace, text)
