"""مولّد تلقائياً — مكتبة python_natlparks لـ APL.

مكتبة natlparks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية natlparks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_NATLPARKS_FUNCS = {
    "ناتلباركس_ناتلباركس_HTTP_خطأ": "natlparks.natlparks.HTTPError",
    "ناتلباركس_ناتلباركس_أساس_API": "natlparks.natlparks.BaseAPI",
    "ناتلباركس_ناتلباركس_أساس_API_جلب_جسون": "natlparks.natlparks.BaseAPI.get_json",
    "ناتلباركس_ناتلباركس_ابي_ميثود": "natlparks.natlparks.api_method",
    "ناتلباركس_ناتلباركس_ارتيكليس": "natlparks.natlparks.Articles",
    "ناتلباركس_ناتلباركس_اكتيفيتيس": "natlparks.natlparks.Activities",
    "ناتلباركس_ناتلباركس_اكتيفيتيس_باركس": "natlparks.natlparks.Activities.parks",
    "ناتلباركس_ناتلباركس_اليرتس": "natlparks.natlparks.Alerts",
    "ناتلباركس_ناتلباركس_امينيتيس": "natlparks.natlparks.Amenities",
    "ناتلباركس_ناتلباركس_امينيتيس_باركسبلاسيس": "natlparks.natlparks.Amenities.parksplaces",
    "ناتلباركس_ناتلباركس_امينيتيس_باركسفيسيتورسينتيرس": "natlparks.natlparks.Amenities.parksvisitorcenters",
    "ناتلباركس_ناتلباركس_باركس": "natlparks.natlparks.Parks",
    "ناتلباركس_ناتلباركس_بلاسيس": "natlparks.natlparks.Places",
    "ناتلباركس_ناتلباركس_بيوبل": "natlparks.natlparks.People",
    "ناتلباركس_ناتلباركس_توبيكس": "natlparks.natlparks.Topics",
    "ناتلباركس_ناتلباركس_توبيكس_باركس": "natlparks.natlparks.Topics.parks",
    "ناتلباركس_ناتلباركس_فيسيتور_سينتيرس": "natlparks.natlparks.VisitorCenters",
    "ناتلباركس_ناتلباركس_كامبجراوندس": "natlparks.natlparks.Campgrounds",
    "ناتلباركس_ناتلباركس_ليسون_بلانس": "natlparks.natlparks.LessonPlans",
    "ناتلباركس_ناتلباركس_ناتل_باركس": "natlparks.natlparks.NatlParks",
    "ناتلباركس_ناتلباركس_نيوس_ريليسيس": "natlparks.natlparks.NewsReleases",
    "ناتلباركس_ناتلباركس_يفينتس": "natlparks.natlparks.Events",
}

PYTHON_NATLPARKS_CONSTS = {
}

IMPORT_MODULES = ['natlparks', 'natlparks.natlparks']
IMPORT_CHECK = r"(?<![\w.])(?:natlparks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_NATLPARKS_HELP = [
    "# python_natlparks - مكتبة natlparks للغة APL",
]

_PYTHON_NATLPARKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_natlparks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_NATLPARKS_CONSTS:
        return PYTHON_NATLPARKS_CONSTS[word]
    if word in PYTHON_NATLPARKS_FUNCS:
        return PYTHON_NATLPARKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_NATLPARKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_NATLPARKS_TOKEN.sub(_python_natlparks_replace, text)
