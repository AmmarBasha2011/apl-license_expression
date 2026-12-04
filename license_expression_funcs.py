"""مولّد تلقائياً — مكتبة license_expression لـ APL.

مكتبة license_expression للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية license_expression، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LICENSE_EXPRESSION_FUNCS = {
    "ليسينس_يكسبريسيون_AND": "license_expression.AND",
    "ليسينس_يكسبريسيون_OR": "license_expression.OR",
    "ليسينس_يكسبريسيون_أساس_سيمبول": "license_expression.BaseSymbol",
    "ليسينس_يكسبريسيون_أساس_سيمبول_ديكومبوس": "license_expression.BaseSymbol.decompose",
    "ليسينس_يكسبريسيون_اس_سيمبولس": "license_expression.as_symbols",
    "ليسينس_يكسبريسيون_بويلد_توكين_جراوبس_فور_ويث_سوبيكسبريسيون": "license_expression.build_token_groups_for_with_subexpression",
    "ليسينس_يكسبريسيون_بويلد_سبدكس_ليسينسينج": "license_expression.build_spdx_licensing",
    "ليسينس_يكسبريسيون_بويلد_سيمبولس_فروم_ونكنون_توكينس": "license_expression.build_symbols_from_unknown_tokens",
    "ليسينس_يكسبريسيون_بويلد_ليسينسينج": "license_expression.build_licensing",
    "ليسينس_يكسبريسيون_جلب_سبدكس_ليسينسينج": "license_expression.get_spdx_licensing",
    "ليسينس_يكسبريسيون_جلب_سكانكود_ليسينسينج": "license_expression.get_scancode_licensing",
    "ليسينس_يكسبريسيون_جلب_ليسينس_فهرس": "license_expression.get_license_index",
    "ليسينس_يكسبريسيون_حمّل_ليسينسينج_فروم_ليسينس_فهرس": "license_expression.load_licensing_from_license_index",
    "ليسينس_يكسبريسيون_ريبلاك_ويث_سوبيكسبريسيون_حسب_ليسينس_سيمبول": "license_expression.replace_with_subexpression_by_license_symbol",
    "ليسينس_يكسبريسيون_رينديرابل": "license_expression.Renderable",
    "ليسينس_يكسبريسيون_رينديرابل_ريندير": "license_expression.Renderable.render",
    "ليسينس_يكسبريسيون_رينديرابل_ريندير_اس_ريدابل": "license_expression.Renderable.render_as_readable",
    "ليسينس_يكسبريسيون_رينديرابل_فونكتيون": "license_expression.RenderableFunction",
    "ليسينس_يكسبريسيون_رينديرابل_فونكتيون_ريندير": "license_expression.RenderableFunction.render",
    "ليسينس_يكسبريسيون_فاليدات_سيمبولس": "license_expression.validate_symbols",
    "ليسينس_يكسبريسيون_كومبين_يكسبريسيونس": "license_expression.combine_expressions",
    "ليسينس_يكسبريسيون_كيورد": "license_expression.Keyword",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول": "license_expression.LicenseSymbol",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول_ديكومبوس": "license_expression.LicenseSymbol.decompose",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول_ريندير": "license_expression.LicenseSymbol.render",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول_سيمبول_ليك": "license_expression.LicenseSymbol.symbol_like",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول_ليك": "license_expression.LicenseSymbolLike",
    "ليسينس_يكسبريسيون_ليسينس_سيمبول_ليك_ريندير": "license_expression.LicenseSymbolLike.render",
    "ليسينس_يكسبريسيون_ليسينس_ويث_استثناء_سيمبول": "license_expression.LicenseWithExceptionSymbol",
    "ليسينس_يكسبريسيون_ليسينس_ويث_استثناء_سيمبول_ديكومبوس": "license_expression.LicenseWithExceptionSymbol.decompose",
    "ليسينس_يكسبريسيون_ليسينس_ويث_استثناء_سيمبول_ريندير": "license_expression.LicenseWithExceptionSymbol.render",
    "ليسينس_يكسبريسيون_ليسينسينج": "license_expression.Licensing",
    "ليسينس_يكسبريسيون_ليسينسينج_ادفانسيد_توكينيزير": "license_expression.Licensing.advanced_tokenizer",
    "ليسينس_يكسبريسيون_ليسينسينج_بارس": "license_expression.Licensing.parse",
    "ليسينس_يكسبريسيون_ليسينسينج_بريماري_ليسينس_سيمبول": "license_expression.Licensing.primary_license_symbol",
    "ليسينس_يكسبريسيون_ليسينسينج_بريماري_ليسينس_مفتاح": "license_expression.Licensing.primary_license_key",
    "ليسينس_يكسبريسيون_ليسينسينج_توكينيز": "license_expression.Licensing.tokenize",
    "ليسينس_يكسبريسيون_ليسينسينج_جلب_ادفانسيد_توكينيزير": "license_expression.Licensing.get_advanced_tokenizer",
    "ليسينس_يكسبريسيون_ليسينسينج_ديدوب": "license_expression.Licensing.dedup",
    "ليسينس_يكسبريسيون_ليسينسينج_سيمبل_توكينيزير": "license_expression.Licensing.simple_tokenizer",
    "ليسينس_يكسبريسيون_ليسينسينج_فاليدات": "license_expression.Licensing.validate",
    "ليسينس_يكسبريسيون_ليسينسينج_فاليدات_ليسينس_مفاتيح": "license_expression.Licensing.validate_license_keys",
    "ليسينس_يكسبريسيون_ليسينسينج_ليسينس_سيمبولس": "license_expression.Licensing.license_symbols",
    "ليسينس_يكسبريسيون_ليسينسينج_ليسينس_مفاتيح": "license_expression.Licensing.license_keys",
    "ليسينس_يكسبريسيون_ليسينسينج_هل_يكويفالينت": "license_expression.Licensing.is_equivalent",
    "ليسينس_يكسبريسيون_ليسينسينج_ونكنون_ليسينس_سيمبولس": "license_expression.Licensing.unknown_license_symbols",
    "ليسينس_يكسبريسيون_ليسينسينج_ونكنون_ليسينس_مفاتيح": "license_expression.Licensing.unknown_license_keys",
    "ليسينس_يكسبريسيون_ليسينسينج_يحتوي": "license_expression.Licensing.contains",
    "ليسينس_يكسبريسيون_هل_ويث_سوبيكسبريسيون": "license_expression.is_with_subexpression",
    "ليسينس_يكسبريسيون_ورديريد_فريد": "license_expression.ordered_unique",
    "ليسينس_يكسبريسيون_يكسبريسيون_بارس_خطأ": "license_expression.ExpressionParseError",
    "ليسينس_يكسبريسيون_يكسبريسيون_خطأ": "license_expression.ExpressionError",
    "ليسينس_يكسبريسيون_يكسبريسيون_معلومات": "license_expression.ExpressionInfo",
}

LICENSE_EXPRESSION_CONSTS = {
    "ليسينس_يكسبريسيون_PARSE_ونبالانسيد_كلوسينج_بارينس": "license_expression.PARSE_UNBALANCED_CLOSING_PARENS",
    "ليسينس_يكسبريسيون_PARSE_ونكنون_TOKEN": "license_expression.PARSE_UNKNOWN_TOKEN",
    "ليسينس_يكسبريسيون_PARSE_يكسبريسيون_NOT_ونيكود": "license_expression.PARSE_EXPRESSION_NOT_UNICODE",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_استثناء": "license_expression.PARSE_INVALID_EXCEPTION",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_سيمبول": "license_expression.PARSE_INVALID_SYMBOL",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_سيمبول_AS_استثناء": "license_expression.PARSE_INVALID_SYMBOL_AS_EXCEPTION",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_سيمبول_تسلسل": "license_expression.PARSE_INVALID_SYMBOL_SEQUENCE",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_نيستينج": "license_expression.PARSE_INVALID_NESTING",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_وبيراتور_تسلسل": "license_expression.PARSE_INVALID_OPERATOR_SEQUENCE",
    "ليسينس_يكسبريسيون_PARSE_ينفاليد_يكسبريسيون": "license_expression.PARSE_INVALID_EXPRESSION",
    "ليسينس_يكسبريسيون_TOKEN_AND": "license_expression.TOKEN_AND",
    "ليسينس_يكسبريسيون_TOKEN_LPAR": "license_expression.TOKEN_LPAR",
    "ليسينس_يكسبريسيون_TOKEN_OR": "license_expression.TOKEN_OR",
    "ليسينس_يكسبريسيون_TOKEN_RPAR": "license_expression.TOKEN_RPAR",
    "ليسينس_يكسبريسيون_TOKEN_WITH": "license_expression.TOKEN_WITH",
    "ليسينس_يكسبريسيون_TOKEN_سيمبول": "license_expression.TOKEN_SYMBOL",
}

IMPORT_MODULES = ['license_expression']
IMPORT_CHECK = r"(?<![\w.])(?:license_expression)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LICENSE_EXPRESSION_HELP = [
    "# license_expression - مكتبة license_expression للغة APL",
]

_LICENSE_EXPRESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _license_expression_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LICENSE_EXPRESSION_CONSTS:
        return LICENSE_EXPRESSION_CONSTS[word]
    if word in LICENSE_EXPRESSION_FUNCS:
        return LICENSE_EXPRESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LICENSE_EXPRESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LICENSE_EXPRESSION_TOKEN.sub(_license_expression_replace, text)
