"""مولّد تلقائياً — مكتبة project لـ APL.

مكتبة project للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية project، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROJECT_FUNCS = {
    "بروجيكت_فونكتيون_دوال_رقم": "project.Function.DualNumber",
    "بروجيكت_فونكتيون_ديريفاتيف": "project.Function.derivative",
    "بروجيكت_وبيراتيونس_تان": "project.Operations.tan",
    "بروجيكت_وبيراتيونس_سجل": "project.Operations.log",
    "بروجيكت_وبيراتيونس_سقرت": "project.Operations.sqrt",
    "بروجيكت_وبيراتيونس_سيك": "project.Operations.sec",
    "بروجيكت_وبيراتيونس_سين": "project.Operations.sin",
    "بروجيكت_وبيراتيونس_كسك": "project.Operations.csc",
    "بروجيكت_وبيراتيونس_كوت": "project.Operations.cot",
    "بروجيكت_وبيراتيونس_كوس": "project.Operations.cos",
    "بروجيكت_وبيراتيونس_لن": "project.Operations.ln",
    "بروجيكت_وبيراتيونس_لوجب": "project.Operations.logb",
    "بروجيكت_وبيراتيونس_يكسب": "project.Operations.exp",
}

PROJECT_CONSTS = {
}

IMPORT_MODULES = ['project', 'project.Function', 'project.Operations']
IMPORT_CHECK = r"(?<![\w.])(?:project)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROJECT_HELP = [
    "# project - مكتبة project للغة APL",
]

_PROJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _project_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROJECT_CONSTS:
        return PROJECT_CONSTS[word]
    if word in PROJECT_FUNCS:
        return PROJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROJECT_TOKEN.sub(_project_replace, text)
