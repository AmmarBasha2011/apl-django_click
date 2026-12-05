"""مولّد تلقائياً — مكتبة django_click لـ APL.

مكتبة djclick للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية djclick، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CLICK_FUNCS = {
    "دجكليك_ادابتير_أساس_ريجيستراتور": "djclick.adapter.BaseRegistrator",
    "دجكليك_ادابتير_أساس_ريجيستراتور_جلب_بارامس": "djclick.adapter.BaseRegistrator.get_params",
    "دجكليك_ادابتير_ارجومينت_بارسير_ادابتير": "djclick.adapter.ArgumentParserAdapter",
    "دجكليك_ادابتير_ارجومينت_بارسير_ادابتير_بارس_ارجس": "djclick.adapter.ArgumentParserAdapter.parse_args",
    "دجكليك_ادابتير_ارجومينت_بارسير_ديفاولتس": "djclick.adapter.ArgumentParserDefaults",
    "دجكليك_ادابتير_باس_فيربوسيتي": "djclick.adapter.pass_verbosity",
    "دجكليك_ادابتير_جمّع_ادابتير": "djclick.adapter.GroupAdapter",
    "دجكليك_ادابتير_جمّع_ريجيستراتور": "djclick.adapter.GroupRegistrator",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين": "djclick.adapter.DjangoCommandMixin",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_إنشاء_بارسير": "djclick.adapter.DjangoCommandMixin.create_parser",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_برينت_هيلب": "djclick.adapter.DjangoCommandMixin.print_help",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_شغّل_فروم_ارجف": "djclick.adapter.DjangoCommandMixin.run_from_argv",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_طبّق_ناميس": "djclick.adapter.DjangoCommandMixin.map_names",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_يكسيكوت": "djclick.adapter.DjangoCommandMixin.execute",
    "دجكليك_ادابتير_دجانجو_كوماند_ميكسين_ينفوك": "djclick.adapter.DjangoCommandMixin.invoke",
    "دجكليك_ادابتير_ريجيستير_عند_كونتيكست": "djclick.adapter.register_on_context",
    "دجكليك_ادابتير_سوبريس_كولورس": "djclick.adapter.suppress_colors",
    "دجكليك_ادابتير_كوماند_ادابتير": "djclick.adapter.CommandAdapter",
    "دجكليك_ادابتير_كوماند_ريجيستراتور": "djclick.adapter.CommandRegistrator",
    "دجكليك_بارامس_موديل_ينستانك": "djclick.params.ModelInstance",
    "دجكليك_بارامس_موديل_ينستانك_كونفيرت": "djclick.params.ModelInstance.convert",
}

DJANGO_CLICK_CONSTS = {
}

IMPORT_MODULES = ['djclick', 'djclick.adapter', 'djclick.params']
IMPORT_CHECK = r"(?<![\w.])(?:djclick)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CLICK_HELP = [
    "# django_click - مكتبة djclick للغة APL",
]

_DJANGO_CLICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_click_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CLICK_CONSTS:
        return DJANGO_CLICK_CONSTS[word]
    if word in DJANGO_CLICK_FUNCS:
        return DJANGO_CLICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CLICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CLICK_TOKEN.sub(_django_click_replace, text)
