"""مولّد تلقائياً — مكتبة coollog لـ APL.

مكتبة coollog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coollog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COOLLOG_FUNCS = {
    "كولوج_كولوج_كول_سجل": "coollog.coollog.CoolLog",
    "كولوج_كولوج_كول_سجل_اوتو_سجل": "coollog.coollog.CoolLog.auto_log",
    "كولوج_كولوج_كول_سجل_خطأ": "coollog.coollog.CoolLog.error",
    "كولوج_كولوج_كول_سجل_ديبوج": "coollog.coollog.CoolLog.debug",
    "كولوج_كولوج_كول_سجل_سوكسيس": "coollog.coollog.CoolLog.success",
    "كولوج_كولوج_كول_سجل_كريتيكال": "coollog.coollog.CoolLog.critical",
    "كولوج_كولوج_كول_سجل_معلومات": "coollog.coollog.CoolLog.info",
    "كولوج_كولوج_كول_سجل_وارنينج": "coollog.coollog.CoolLog.warning",
}

COOLLOG_CONSTS = {
}

IMPORT_MODULES = ['coollog', 'coollog.coollog']
IMPORT_CHECK = r"(?<![\w.])(?:coollog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COOLLOG_HELP = [
    "# coollog - مكتبة coollog للغة APL",
]

_COOLLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coollog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COOLLOG_CONSTS:
        return COOLLOG_CONSTS[word]
    if word in COOLLOG_FUNCS:
        return COOLLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COOLLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COOLLOG_TOKEN.sub(_coollog_replace, text)
