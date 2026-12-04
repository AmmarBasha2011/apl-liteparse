"""مولّد تلقائياً — مكتبة liteparse لـ APL.

مكتبة liteparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية liteparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LITEPARSE_FUNCS = {
    "ليتيبارس_أنواع_انوتاتيون_ريكت": "liteparse.types.AnnotationRect",
    "ليتيبارس_أنواع_باج_خطأ": "liteparse.types.PageError",
    "ليتيبارس_أنواع_باج_كومبليكسيتي_إحصاءات": "liteparse.types.PageComplexityStats",
    "ليتيبارس_أنواع_بارس_باتش": "liteparse.types.ParseBatch",
    "ليتيبارس_أنواع_بارس_خطأ": "liteparse.types.ParseError",
    "ليتيبارس_أنواع_بارس_مهلة_خطأ": "liteparse.types.ParseTimeoutError",
    "ليتيبارس_أنواع_بارس_نتيجة": "liteparse.types.ParseResult",
    "ليتيبارس_أنواع_بارس_نتيجة_جلب_باج": "liteparse.types.ParseResult.get_page",
    "ليتيبارس_أنواع_بارسيد_باج": "liteparse.types.ParsedPage",
    "ليتيبارس_أنواع_دوكومينت_انوتاتيون": "liteparse.types.DocumentAnnotation",
    "ليتيبارس_أنواع_دوكومينت_ميتاداتا": "liteparse.types.DocumentMetadata",
    "ليتيبارس_أنواع_ستروكتور_تري": "liteparse.types.StructureTree",
    "ليتيبارس_أنواع_ستروكتور_تري_يليمينت": "liteparse.types.StructureTreeElement",
    "ليتيبارس_أنواع_سكرينشوت_ريكت": "liteparse.types.ScreenshotRect",
    "ليتيبارس_أنواع_سكرينشوت_نتيجة": "liteparse.types.ScreenshotResult",
    "ليتيبارس_أنواع_فورم_فيلد": "liteparse.types.FormField",
    "ليتيبارس_أنواع_فيكتور_جرافيكس": "liteparse.types.VectorGraphics",
    "ليتيبارس_أنواع_فيكتور_سطر": "liteparse.types.VectorLine",
    "ليتيبارس_أنواع_فيكتور_شاب": "liteparse.types.VectorShape",
    "ليتيبارس_أنواع_كسفا_باكيت": "liteparse.types.XfaPacket",
    "ليتيبارس_أنواع_كلمة_بوكس": "liteparse.types.WordBox",
    "ليتيبارس_أنواع_لياوت_بلوك": "liteparse.types.LayoutBlock",
    "ليتيبارس_أنواع_لياوت_سيل": "liteparse.types.LayoutCell",
    "ليتيبارس_أنواع_لياوت_كومبليكسيتي_إحصاءات": "liteparse.types.LayoutComplexityStats",
    "ليتيبارس_أنواع_ليت_بارس_إعداد": "liteparse.types.LiteParseConfig",
    "ليتيبارس_أنواع_نص_عنصر": "liteparse.types.TextItem",
    "ليتيبارس_أنواع_يكستراكتيد_يماج": "liteparse.types.ExtractedImage",
    "ليتيبارس_أنواع_يماج_ريكت": "liteparse.types.ImageRect",
    "ليتيبارس_بارسير_سيرتش_عناصر": "liteparse.parser.search_items",
    "ليتيبارس_بارسير_ليت_بارس": "liteparse.parser.LiteParse",
    "ليتيبارس_بارسير_ليت_بارس_أغلق": "liteparse.parser.LiteParse.close",
    "ليتيبارس_بارسير_ليت_بارس_ابارس": "liteparse.parser.LiteParse.aparse",
    "ليتيبارس_بارسير_ليت_بارس_بارس": "liteparse.parser.LiteParse.parse",
    "ليتيبارس_بارسير_ليت_بارس_بارس_باتشيس": "liteparse.parser.LiteParse.parse_batches",
    "ليتيبارس_بارسير_ليت_بارس_جلب_إعداد": "liteparse.parser.LiteParse.get_config",
    "ليتيبارس_بارسير_ليت_بارس_سكرينشوت": "liteparse.parser.LiteParse.screenshot",
    "ليتيبارس_بارسير_ليت_بارس_هل_كومبليكس": "liteparse.parser.LiteParse.is_complex",
    "ليتيبارس_بارسير_ليت_بارس_وارم_وب": "liteparse.parser.LiteParse.warm_up",
    "ليتيبارس_كلي_مين": "liteparse.cli.main",
    "ليتيبارس_موديلس_بول": "liteparse.models.pull",
    "ليتيبارس_موديلس_رم": "liteparse.models.rm",
    "ليتيبارس_موديلس_قائمة": "liteparse.models.list",
    "ليتيبارس_موديلس_ينستاليد_موديل": "liteparse.models.InstalledModel",
}

LITEPARSE_CONSTS = {
    "ليتيبارس_بارسير_TYPE_تشيكينج": "liteparse.parser.TYPE_CHECKING",
}

IMPORT_MODULES = ['liteparse', 'liteparse.cli', 'liteparse.models', 'liteparse.parser', 'liteparse.types']
IMPORT_CHECK = r"(?<![\w.])(?:liteparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LITEPARSE_HELP = [
    "# liteparse - مكتبة liteparse للغة APL",
]

_LITEPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _liteparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LITEPARSE_CONSTS:
        return LITEPARSE_CONSTS[word]
    if word in LITEPARSE_FUNCS:
        return LITEPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LITEPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LITEPARSE_TOKEN.sub(_liteparse_replace, text)
