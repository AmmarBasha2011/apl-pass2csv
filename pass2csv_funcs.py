"""مولّد تلقائياً — مكتبة pass2csv لـ APL.

مكتبة pass2csv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pass2csv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PASS2CSV_FUNCS = {
    "باس_2_كسف_اكتب": "pass2csv.write",
    "باس_2_كسف_بارس_ارجس": "pass2csv.parse_args",
    "باس_2_كسف_ستدير": "pass2csv.stderr",
    "باس_2_كسف_ضبط_بيانات": "pass2csv.set_data",
    "باس_2_كسف_ضبط_ميتا": "pass2csv.set_meta",
    "باس_2_كسف_كلي": "pass2csv.cli",
    "باس_2_كسف_كومبيل_ريجيكسب": "pass2csv.compile_regexp",
    "باس_2_كسف_مين": "pass2csv.main",
}

PASS2CSV_CONSTS = {
}

IMPORT_MODULES = ['pass2csv']
IMPORT_CHECK = r"(?<![\w.])(?:pass2csv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PASS2CSV_HELP = [
    "# pass2csv - مكتبة pass2csv للغة APL",
]

_PASS2CSV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pass2csv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PASS2CSV_CONSTS:
        return PASS2CSV_CONSTS[word]
    if word in PASS2CSV_FUNCS:
        return PASS2CSV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PASS2CSV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PASS2CSV_TOKEN.sub(_pass2csv_replace, text)
