"""مولّد تلقائياً — مكتبة executing لـ APL.

مكتبة executing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية executing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXECUTING_FUNCS = {
    "يكسيكوتينج_يكسيكوتينج_اسيرت_لينينوس": "executing.executing.assert_linenos",
    "يكسيكوتينج_يكسيكوتينج_تشيك_دوبليكاتيس": "executing.executing.check_duplicates",
    "يكسيكوتينج_يكسيكوتينج_جد_جديد_ماتشينج": "executing.executing.find_new_matching",
    "يكسيكوتينج_يكسيكوتينج_جد_نود_يبيثون": "executing.executing.find_node_ipython",
    "يكسيكوتينج_يكسيكوتينج_جلب_سيتير": "executing.executing.get_setter",
    "يكسيكوتينج_يكسيكوتينج_ساورك": "executing.executing.Source",
    "يكسيكوتينج_يكسيكوتينج_ساورك_استوكينس": "executing.executing.Source.asttokens",
    "يكسيكوتينج_يكسيكوتينج_ساورك_استيكست": "executing.executing.Source.asttext",
    "يكسيكوتينج_يكسيكوتينج_ساورك_ديتيكت_ينكودينج": "executing.executing.Source.detect_encoding",
    "يكسيكوتينج_يكسيكوتينج_ساورك_ديكود_ساورك": "executing.executing.Source.decode_source",
    "يكسيكوتينج_يكسيكوتينج_ساورك_ستاتيمينتس_عند_سطر": "executing.executing.Source.statements_at_line",
    "يكسيكوتينج_يكسيكوتينج_ساورك_فور_فرام": "executing.executing.Source.for_frame",
    "يكسيكوتينج_يكسيكوتينج_ساورك_فور_فيلينام": "executing.executing.Source.for_filename",
    "يكسيكوتينج_يكسيكوتينج_ساورك_كود_كوالنام": "executing.executing.Source.code_qualname",
    "يكسيكوتينج_يكسيكوتينج_ساورك_لازيكاتش": "executing.executing.Source.lazycache",
    "يكسيكوتينج_يكسيكوتينج_ساورك_يكسيكوتينج": "executing.executing.Source.executing",
    "يكسيكوتينج_يكسيكوتينج_سيكتيونس_طابق": "executing.executing.sections_match",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير": "executing.executing.SentinelNodeFinder",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_جد_كوديس": "executing.executing.SentinelNodeFinder.find_codes",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_جد_مزخرف": "executing.executing.SentinelNodeFinder.find_decorator",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_جلب_اكتوال_كورينت_ينستروكتيون": "executing.executing.SentinelNodeFinder.get_actual_current_instruction",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_جلب_وريجينال_كلين_ينستروكتيونس": "executing.executing.SentinelNodeFinder.get_original_clean_instructions",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_كلين_ينستروكتيونس": "executing.executing.SentinelNodeFinder.clean_instructions",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_كومبيل_ينستروكتيونس": "executing.executing.SentinelNodeFinder.compile_instructions",
    "يكسيكوتينج_يكسيكوتينج_سينتينيل_نود_فيندير_ماتشينج_نوديس": "executing.executing.SentinelNodeFinder.matching_nodes",
    "يكسيكوتينج_يكسيكوتينج_فقط": "executing.executing.only",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور": "executing.executing.QualnameVisitor",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور_أضف_كوالنام": "executing.executing.QualnameVisitor.add_qualname",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "executing.executing.QualnameVisitor.visit_AsyncFunctionDef",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور_فيسيت_فونكتيون_ديف": "executing.executing.QualnameVisitor.visit_FunctionDef",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور_فيسيت_كلاس_ديف": "executing.executing.QualnameVisitor.visit_ClassDef",
    "يكسيكوتينج_يكسيكوتينج_كوالنام_فيسيتور_فيسيت_لامبدا": "executing.executing.QualnameVisitor.visit_Lambda",
    "يكسيكوتينج_يكسيكوتينج_كومبيل_سيميلار_إلى": "executing.executing.compile_similar_to",
    "يكسيكوتينج_يكسيكوتينج_نوت_واحد_قيمة_فاوند": "executing.executing.NotOneValueFound",
    "يكسيكوتينج_يكسيكوتينج_نود_لينينوس": "executing.executing.node_linenos",
    "يكسيكوتينج_يكسيكوتينج_نون_سينتينيل_ينستروكتيونس": "executing.executing.non_sentinel_instructions",
    "يكسيكوتينج_يكسيكوتينج_هاندل_جومب": "executing.executing.handle_jump",
    "يكسيكوتينج_يكسيكوتينج_هاندل_جومبس": "executing.executing.handle_jumps",
    "يكسيكوتينج_يكسيكوتينج_هل_ريوريتين_حسب_بيتيست": "executing.executing.is_rewritten_by_pytest",
    "يكسيكوتينج_يكسيكوتينج_هل_يبيثون_سيل_فيلينام": "executing.executing.is_ipython_cell_filename",
    "يكسيكوتينج_يكسيكوتينج_هل_يبيثون_سيل_كود": "executing.executing.is_ipython_cell_code",
    "يكسيكوتينج_يكسيكوتينج_هل_يبيثون_سيل_كود_اسم": "executing.executing.is_ipython_cell_code_name",
    "يكسيكوتينج_يكسيكوتينج_والك_بوث_ينستروكتيونس": "executing.executing.walk_both_instructions",
    "يكسيكوتينج_يكسيكوتينج_وبناميس_طابق": "executing.executing.opnames_match",
    "يكسيكوتينج_يكسيكوتينج_يكسيكوتينج": "executing.executing.Executing",
    "يكسيكوتينج_يكسيكوتينج_يكسيكوتينج_كود_كوالنام": "executing.executing.Executing.code_qualname",
    "يكسيكوتينج_يكسيكوتينج_يكسيكوتينج_نص": "executing.executing.Executing.text",
    "يكسيكوتينج_يكسيكوتينج_يكسيكوتينج_نص_مدى": "executing.executing.Executing.text_range",
}

EXECUTING_CONSTS = {
    "يكسيكوتينج_يكسيكوتينج_TYPE_تشيكينج": "executing.executing.TYPE_CHECKING",
    "يكسيكوتينج_يكسيكوتينج_تيستينج": "executing.executing.TESTING",
}

IMPORT_MODULES = ['executing', 'executing.executing']
IMPORT_CHECK = r"(?<![\w.])(?:executing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXECUTING_HELP = [
    "# executing - مكتبة executing للغة APL",
]

_EXECUTING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _executing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXECUTING_CONSTS:
        return EXECUTING_CONSTS[word]
    if word in EXECUTING_FUNCS:
        return EXECUTING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXECUTING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXECUTING_TOKEN.sub(_executing_replace, text)
