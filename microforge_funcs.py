"""مولّد تلقائياً — مكتبة microforge لـ APL.

مكتبة microforge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية microforge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICROFORGE_FUNCS = {
    "مكتبة_جينيراتور_بروجيكت_جينيراتور": "microforge.generator.ProjectGenerator",
    "مكتبة_جينيراتور_بروجيكت_جينيراتور_جلب_كونتيكست": "microforge.generator.ProjectGenerator.get_context",
    "مكتبة_جينيراتور_بروجيكت_جينيراتور_جينيرات": "microforge.generator.ProjectGenerator.generate",
    "مكتبة_كلي_إنشاء_بروجيكت": "microforge.cli.create_project",
    "مكتبة_كلي_شو_فيرسيون": "microforge.cli.show_version",
    "مكتبة_كلي_مين": "microforge.cli.main",
}

MICROFORGE_CONSTS = {
    "مكتبة_إعداد_تيمبلات_إعداد": "microforge.config.TEMPLATE_CONFIG",
}

IMPORT_MODULES = ['microforge', 'microforge.cli', 'microforge.generator']
IMPORT_CHECK = r"(?<![\w.])(?:microforge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICROFORGE_HELP = [
    "# microforge - مكتبة microforge للغة APL",
]

_MICROFORGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _microforge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICROFORGE_CONSTS:
        return MICROFORGE_CONSTS[word]
    if word in MICROFORGE_FUNCS:
        return MICROFORGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICROFORGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICROFORGE_TOKEN.sub(_microforge_replace, text)
