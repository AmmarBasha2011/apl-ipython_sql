"""مولّد تلقائياً — مكتبة ipython_sql لـ APL.

مكتبة sql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYTHON_SQL_FUNCS = {
    "سقل_بارس_بارس": "sql.parse.parse",
    "سقل_بارس_كونيكتيون_فروم_دسن_سيكتيون": "sql.parse.connection_from_dsn_section",
    "سقل_بارس_ويثاوت_سقل_كومينت": "sql.parse.without_sql_comment",
    "سقل_شغّل_بريتي_تابل": "sql.run.PrettyTable",
    "سقل_شغّل_بريتي_تابل_أضف_روس": "sql.run.PrettyTable.add_rows",
    "سقل_شغّل_شغّل": "sql.run.run",
    "سقل_شغّل_فاك_نتيجة_بروكسي": "sql.run.FakeResultProxy",
    "سقل_شغّل_فاك_نتيجة_بروكسي_فروم_قائمة": "sql.run.FakeResultProxy.from_list",
    "سقل_شغّل_كسف_نتيجة_ديسكريبتور": "sql.run.CsvResultDescriptor",
    "سقل_شغّل_نتيجة_ضبط": "sql.run.ResultSet",
    "سقل_شغّل_نتيجة_ضبط_بار": "sql.run.ResultSet.bar",
    "سقل_شغّل_نتيجة_ضبط_بلوت": "sql.run.ResultSet.plot",
    "سقل_شغّل_نتيجة_ضبط_بي": "sql.run.ResultSet.pie",
    "سقل_شغّل_نتيجة_ضبط_بيانات_فرام": "sql.run.ResultSet.DataFrame",
    "سقل_شغّل_نتيجة_ضبط_ديكتس": "sql.run.ResultSet.dicts",
    "سقل_شغّل_نتيجة_ضبط_قاموس": "sql.run.ResultSet.dict",
    "سقل_شغّل_نتيجة_ضبط_كسف": "sql.run.ResultSet.csv",
    "سقل_شغّل_وندوبليكات_فيلد_ناميس": "sql.run.unduplicate_field_names",
    "سقل_شغّل_ونيكود_وريتير": "sql.run.UnicodeWriter",
    "سقل_شغّل_ونيكود_وريتير_وريتيرو": "sql.run.UnicodeWriter.writerow",
    "سقل_شغّل_ونيكود_وريتير_وريتيروس": "sql.run.UnicodeWriter.writerows",
    "سقل_شغّل_ينتيربريت_روكاونت": "sql.run.interpret_rowcount",
    "سقل_كولومن_جويسير_كولومن": "sql.column_guesser.Column",
    "سقل_كولومن_جويسير_كولومن_جويسير_ميكسين": "sql.column_guesser.ColumnGuesserMixin",
    "سقل_كولومن_جويسير_كولومن_جويسير_ميكسين_جويس_بلوت_كولومنس": "sql.column_guesser.ColumnGuesserMixin.guess_plot_columns",
    "سقل_كولومن_جويسير_كولومن_جويسير_ميكسين_جويس_بي_كولومنس": "sql.column_guesser.ColumnGuesserMixin.guess_pie_columns",
    "سقل_كولومن_جويسير_هل_كوانتيتي": "sql.column_guesser.is_quantity",
    "سقل_كونيكتيون_راوغ_قاموس_جلب": "sql.connection.rough_dict_get",
    "سقل_كونيكتيون_كونيكتيون": "sql.connection.Connection",
    "سقل_كونيكتيون_كونيكتيون_أغلق": "sql.connection.Connection.close",
    "سقل_كونيكتيون_كونيكتيون_اسيجن_اسم": "sql.connection.Connection.assign_name",
    "سقل_كونيكتيون_كونيكتيون_تيل_فورمات": "sql.connection.Connection.tell_format",
    "سقل_كونيكتيون_كونيكتيون_خطأ": "sql.connection.ConnectionError",
    "سقل_كونيكتيون_كونيكتيون_ضبط": "sql.connection.Connection.set",
    "سقل_كونيكتيون_كونيكتيون_كونيكتيون_قائمة": "sql.connection.Connection.connection_list",
    "سقل_ماجيك_حمّل_يبيثون_يكستينسيون": "sql.magic.load_ipython_extension",
    "سقل_ماجيك_سقل_ماجيك": "sql.magic.SqlMagic",
    "سقل_ماجيك_سقل_ماجيك_يكسيكوت": "sql.magic.SqlMagic.execute",
}

IPYTHON_SQL_CONSTS = {
}

IMPORT_MODULES = ['sql', 'sql.column_guesser', 'sql.connection', 'sql.magic', 'sql.parse', 'sql.run']
IMPORT_CHECK = r"(?<![\w.])(?:sql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYTHON_SQL_HELP = [
    "# ipython_sql - مكتبة sql للغة APL",
]

_IPYTHON_SQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipython_sql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYTHON_SQL_CONSTS:
        return IPYTHON_SQL_CONSTS[word]
    if word in IPYTHON_SQL_FUNCS:
        return IPYTHON_SQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYTHON_SQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYTHON_SQL_TOKEN.sub(_ipython_sql_replace, text)
