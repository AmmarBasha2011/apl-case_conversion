"""مولّد تلقائياً — مكتبة case_conversion لـ APL.

مكتبة case_conversion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية case_conversion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASE_CONVERSION_FUNCS = {
    "كاس_كونفيرسيون_اكرونيم_ادفانسيد_اكرونيم_ديتيكتيون": "case_conversion.acronym.advanced_acronym_detection",
    "كاس_كونفيرسيون_اكرونيم_جد_سوبسترينج_رانجيس": "case_conversion.acronym.find_substring_ranges",
    "كاس_كونفيرسيون_اكرونيم_سيمبل_اكرونيم_ديتيكتيون": "case_conversion.acronym.simple_acronym_detection",
    "كاس_كونفيرسيون_اكرونيم_نورماليز_اكرونيمس": "case_conversion.acronym.normalize_acronyms",
    "كاس_كونفيرسيون_اكرونيم_هل_فاليد_اكرونيم": "case_conversion.acronym.is_valid_acronym",
    "كاس_كونفيرسيون_اكرونيم_هل_نص_قائمة": "case_conversion.acronym.is_str_list",
    "كاس_كونفيرسيون_اكرونيم_ينفاليد_اكرونيم_خطأ": "case_conversion.acronym.InvalidAcronymError",
    "كاس_كونفيرسيون_الياس_الياس": "case_conversion.alias.alias",
    "كاس_كونفيرسيون_الياس_الياسيد": "case_conversion.alias.aliased",
    "كاس_كونفيرسيون_بارسير_بارس_ينتو_كلمات": "case_conversion.parser.parse_into_words",
    "كاس_كونفيرسيون_بارسير_بارسيد_كلمة": "case_conversion.parser.ParsedWord",
    "كاس_كونفيرسيون_بارسير_سيجمينت_نص": "case_conversion.parser.segment_string",
    "كاس_كونفيرسيون_كونفيرتير_ادا": "case_conversion.converter.ada",
    "كاس_كونفيرسيون_كونفيرتير_باسكال": "case_conversion.converter.pascal",
    "كاس_كونفيرسيون_كونفيرتير_باكسلاش": "case_conversion.converter.backslash",
    "كاس_كونفيرسيون_كونفيرتير_تيتل": "case_conversion.converter.title",
    "كاس_كونفيرسيون_كونفيرتير_داش": "case_conversion.converter.dash",
    "كاس_كونفيرسيون_كونفيرتير_دوت": "case_conversion.converter.dot",
    "كاس_كونفيرسيون_كونفيرتير_سلاش": "case_conversion.converter.slash",
    "كاس_كونفيرسيون_كونفيرتير_سناك": "case_conversion.converter.snake",
    "كاس_كونفيرسيون_كونفيرتير_سيبارات_كلمات": "case_conversion.converter.separate_words",
    "كاس_كونفيرسيون_كونفيرتير_كابيتاليز": "case_conversion.converter.capitalize",
    "كاس_كونفيرسيون_كونفيرتير_كاميل": "case_conversion.converter.camel",
    "كاس_كونفيرسيون_كونفيرتير_كونست": "case_conversion.converter.const",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير": "case_conversion.converter.Converter",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_ادا": "case_conversion.converter.Converter.ada",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_باسكال": "case_conversion.converter.Converter.pascal",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_باكسلاش": "case_conversion.converter.Converter.backslash",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_تيتل": "case_conversion.converter.Converter.title",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_داش": "case_conversion.converter.Converter.dash",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_دوت": "case_conversion.converter.Converter.dot",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سبينال": "case_conversion.converter.Converter.spinal",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سكريمينج_سناك": "case_conversion.converter.Converter.screaming_snake",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سلاش": "case_conversion.converter.Converter.slash",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سلوج": "case_conversion.converter.Converter.slug",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سناك": "case_conversion.converter.Converter.snake",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_سيبارات_كلمات": "case_conversion.converter.Converter.separate_words",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_كابيتاليز": "case_conversion.converter.Converter.capitalize",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_كاميل": "case_conversion.converter.Converter.camel",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_كونست": "case_conversion.converter.Converter.const",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_كيباب": "case_conversion.converter.Converter.kebab",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_لوير": "case_conversion.converter.Converter.lower",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_ميكسيد": "case_conversion.converter.Converter.mixed",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_هتب_هيدير": "case_conversion.converter.Converter.http_header",
    "كاس_كونفيرسيون_كونفيرتير_كونفيرتير_وبير": "case_conversion.converter.Converter.upper",
    "كاس_كونفيرسيون_كونفيرتير_لوير": "case_conversion.converter.lower",
    "كاس_كونفيرسيون_كونفيرتير_هتب_هيدير": "case_conversion.converter.http_header",
    "كاس_كونفيرسيون_كونفيرتير_وبير": "case_conversion.converter.upper",
    "كاس_كونفيرسيون_ونيكود_حرف_هل_ديسيمال_حرف": "case_conversion.unicode_char.is_decimal_char",
    "كاس_كونفيرسيون_ونيكود_حرف_هل_سيباراتور_حرف": "case_conversion.unicode_char.is_separator_char",
    "كاس_كونفيرسيون_ونيكود_حرف_هل_لوير_حرف": "case_conversion.unicode_char.is_lower_char",
    "كاس_كونفيرسيون_ونيكود_حرف_هل_وبير_حرف": "case_conversion.unicode_char.is_upper_char",
}

CASE_CONVERSION_CONSTS = {
}

IMPORT_MODULES = ['case_conversion', 'case_conversion.acronym', 'case_conversion.alias', 'case_conversion.converter', 'case_conversion.parser', 'case_conversion.unicode_char']
IMPORT_CHECK = r"(?<![\w.])(?:case_conversion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASE_CONVERSION_HELP = [
    "# case_conversion - مكتبة case_conversion للغة APL",
]

_CASE_CONVERSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _case_conversion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASE_CONVERSION_CONSTS:
        return CASE_CONVERSION_CONSTS[word]
    if word in CASE_CONVERSION_FUNCS:
        return CASE_CONVERSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASE_CONVERSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASE_CONVERSION_TOKEN.sub(_case_conversion_replace, text)
