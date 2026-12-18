"""مولّد تلقائياً — مكتبة hivejdbc لـ APL.

مكتبة hivejdbc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hivejdbc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIVEJDBC_FUNCS = {
    "هايف_جي_دي_بي_سي_أنواع_هيف_نوع_كونفيرسيون": "hivejdbc.types.HiveTypeConversion",
    "هايف_جي_دي_بي_سي_أنواع_هيف_نوع_كونفيرسيون_ARRAY": "hivejdbc.types.HiveTypeConversion.ARRAY",
    "هايف_جي_دي_بي_سي_أنواع_هيف_نوع_كونفيرسيون_MAP": "hivejdbc.types.HiveTypeConversion.MAP",
    "هايف_جي_دي_بي_سي_أنواع_هيف_نوع_كونفيرسيون_جسون_نص": "hivejdbc.types.HiveTypeConversion.json_str",
    "هايف_جي_دي_بي_سي_أنواع_هيف_نوع_كونفيرسيون_ستروكت": "hivejdbc.types.HiveTypeConversion.STRUCT",
    "هايف_جي_دي_بي_سي_تشيك_سيرفير": "hivejdbc.check_server",
    "هايف_جي_دي_بي_سي_قاموس_كورسور": "hivejdbc.DictCursor",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير": "hivejdbc.HiveArgParser",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_برينسيبال": "hivejdbc.HiveArgParser.principal",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_تروست_ستور": "hivejdbc.HiveArgParser.trust_store",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_كدك": "hivejdbc.HiveArgParser.kdc",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_كرب_5_كونف": "hivejdbc.HiveArgParser.krb5_conf",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_هيف_فار_قائمة": "hivejdbc.HiveArgParser.hive_var_list",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_هيف_كونف_قائمة": "hivejdbc.HiveArgParser.hive_conf_list",
    "هايف_جي_دي_بي_سي_هيف_ارج_بارسير_وسير_كيتاب": "hivejdbc.HiveArgParser.user_keytab",
    "هايف_جي_دي_بي_سي_هيف_كونيكت": "hivejdbc.HiveConnect",
    "هايف_جي_دي_بي_سي_هيف_كونيكت_جلب_كونيكتيون": "hivejdbc.HiveConnect.get_connection",
    "هايف_جي_دي_بي_سي_هيف_كونيكت_هاندل_ارجس": "hivejdbc.HiveConnect.handle_args",
    "هايف_جي_دي_بي_سي_هيف_كونيكت_هاندل_استثناء": "hivejdbc.HiveConnect.handle_exception",
    "هايف_جي_دي_بي_سي_هيف_كونيكت_هاندل_ميسينج_كيربيروس_تيكيت": "hivejdbc.HiveConnect.handle_missing_kerberos_ticket",
}

HIVEJDBC_CONSTS = {
    "هايف_جي_دي_بي_سي_دريفير_CLASS": "hivejdbc.DRIVER_CLASS",
}

IMPORT_MODULES = ['hivejdbc', 'hivejdbc.types']
IMPORT_CHECK = r"(?<![\w.])(?:hivejdbc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIVEJDBC_HELP = [
    "# hivejdbc - مكتبة hivejdbc للغة APL",
]

_HIVEJDBC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hivejdbc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIVEJDBC_CONSTS:
        return HIVEJDBC_CONSTS[word]
    if word in HIVEJDBC_FUNCS:
        return HIVEJDBC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIVEJDBC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIVEJDBC_TOKEN.sub(_hivejdbc_replace, text)
