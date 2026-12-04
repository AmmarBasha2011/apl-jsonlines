"""مولّد تلقائياً — مكتبة jsonlines لـ APL.

مكتبة jsonlines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonlines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONLINES_FUNCS = {
    "جسونلينيس_جسونلينيس_افتح": "jsonlines.jsonlines.open",
    "جسونلينيس_جسونلينيس_افتراضي_دومبس": "jsonlines.jsonlines.default_dumps",
    "جسونلينيس_جسونلينيس_خطأ": "jsonlines.jsonlines.Error",
    "جسونلينيس_جسونلينيس_دومبس_نتيجة_كونفيرسيون": "jsonlines.jsonlines.DumpsResultConversion",
    "جسونلينيس_جسونلينيس_ريبر_فور_فب": "jsonlines.jsonlines.repr_for_fp",
    "جسونلينيس_جسونلينيس_ريدير": "jsonlines.jsonlines.Reader",
    "جسونلينيس_جسونلينيس_ريدير_اقرأ": "jsonlines.jsonlines.Reader.read",
    "جسونلينيس_جسونلينيس_ريدير_تكرار": "jsonlines.jsonlines.Reader.iter",
    "جسونلينيس_جسونلينيس_ريدير_وريتير_أساس": "jsonlines.jsonlines.ReaderWriterBase",
    "جسونلينيس_جسونلينيس_ريدير_وريتير_أساس_أغلق": "jsonlines.jsonlines.ReaderWriterBase.close",
    "جسونلينيس_جسونلينيس_وريتير": "jsonlines.jsonlines.Writer",
    "جسونلينيس_جسونلينيس_وريتير_اكتب": "jsonlines.jsonlines.Writer.write",
    "جسونلينيس_جسونلينيس_وريتير_اكتب_كل": "jsonlines.jsonlines.Writer.write_all",
    "جسونلينيس_جسونلينيس_ينفاليد_سطر_خطأ": "jsonlines.jsonlines.InvalidLineError",
}

JSONLINES_CONSTS = {
}

IMPORT_MODULES = ['jsonlines', 'jsonlines.jsonlines']
IMPORT_CHECK = r"(?<![\w.])(?:jsonlines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONLINES_HELP = [
    "# jsonlines - مكتبة jsonlines للغة APL",
]

_JSONLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonlines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONLINES_CONSTS:
        return JSONLINES_CONSTS[word]
    if word in JSONLINES_FUNCS:
        return JSONLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONLINES_TOKEN.sub(_jsonlines_replace, text)
