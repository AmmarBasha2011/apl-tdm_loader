"""مولّد تلقائياً — مكتبة tdm_loader لـ APL.

مكتبة tdm_loader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tdm_loader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TDM_LOADER_FUNCS = {
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف": "tdm_loader.tdm_loader.OpenFile",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل": "tdm_loader.tdm_loader.OpenFile.channel",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_اسم": "tdm_loader.tdm_loader.OpenFile.channel_name",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_جمّع_اسم": "tdm_loader.tdm_loader.OpenFile.channel_group_name",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_جمّع_سيرتش": "tdm_loader.tdm_loader.OpenFile.channel_group_search",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_جمّع_فهرس": "tdm_loader.tdm_loader.OpenFile.channel_group_index",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_ديسكريبتيون": "tdm_loader.tdm_loader.OpenFile.channel_description",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_سيرتش": "tdm_loader.tdm_loader.OpenFile.channel_search",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_قاموس": "tdm_loader.tdm_loader.OpenFile.channel_dict",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_تشانيل_ونيت": "tdm_loader.tdm_loader.OpenFile.channel_unit",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_نو_تشانيل_جراوبس": "tdm_loader.tdm_loader.OpenFile.no_channel_groups",
    "تي_دي_إم_لودر_تدم_لودير_افتح_ملف_نو_تشانيلس": "tdm_loader.tdm_loader.OpenFile.no_channels",
}

TDM_LOADER_CONSTS = {
    "تي_دي_إم_لودر_تدم_لودير_QNAME": "tdm_loader.tdm_loader.QNAME",
}

IMPORT_MODULES = ['tdm_loader', 'tdm_loader.tdm_loader']
IMPORT_CHECK = r"(?<![\w.])(?:tdm_loader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TDM_LOADER_HELP = [
    "# tdm_loader - مكتبة tdm_loader للغة APL",
]

_TDM_LOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tdm_loader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TDM_LOADER_CONSTS:
        return TDM_LOADER_CONSTS[word]
    if word in TDM_LOADER_FUNCS:
        return TDM_LOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TDM_LOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TDM_LOADER_TOKEN.sub(_tdm_loader_replace, text)
