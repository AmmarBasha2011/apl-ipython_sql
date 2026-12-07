# مكتبة ipython_sql للغة APL

مكتبة sql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sql`.

## التثبيت

```
عمار مكتبة تحميل ipython_sql
```

أو من داخل مشروعك:

```apl
استورد sql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sql`، فلازم تكون متسطبة:

```
pip install ipython-sql
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقل_بارس_بارس` | `sql.parse.parse` | دالة |
| `سقل_بارس_كونيكتيون_فروم_دسن_سيكتيون` | `sql.parse.connection_from_dsn_section` | دالة |
| `سقل_بارس_ويثاوت_سقل_كومينت` | `sql.parse.without_sql_comment` | دالة |
| `سقل_شغّل_بريتي_تابل` | `sql.run.PrettyTable` | دالة |
| `سقل_شغّل_بريتي_تابل_أضف_روس` | `sql.run.PrettyTable.add_rows` | دالة |
| `سقل_شغّل_شغّل` | `sql.run.run` | دالة |
| `سقل_شغّل_فاك_نتيجة_بروكسي` | `sql.run.FakeResultProxy` | دالة |
| `سقل_شغّل_فاك_نتيجة_بروكسي_فروم_قائمة` | `sql.run.FakeResultProxy.from_list` | دالة |
| `سقل_شغّل_كسف_نتيجة_ديسكريبتور` | `sql.run.CsvResultDescriptor` | دالة |
| `سقل_شغّل_نتيجة_ضبط` | `sql.run.ResultSet` | دالة |
| `سقل_شغّل_نتيجة_ضبط_بار` | `sql.run.ResultSet.bar` | دالة |
| `سقل_شغّل_نتيجة_ضبط_بلوت` | `sql.run.ResultSet.plot` | دالة |
| `سقل_شغّل_نتيجة_ضبط_بي` | `sql.run.ResultSet.pie` | دالة |
| `سقل_شغّل_نتيجة_ضبط_بيانات_فرام` | `sql.run.ResultSet.DataFrame` | دالة |
| `سقل_شغّل_نتيجة_ضبط_ديكتس` | `sql.run.ResultSet.dicts` | دالة |
| `سقل_شغّل_نتيجة_ضبط_قاموس` | `sql.run.ResultSet.dict` | دالة |
| `سقل_شغّل_نتيجة_ضبط_كسف` | `sql.run.ResultSet.csv` | دالة |
| `سقل_شغّل_وندوبليكات_فيلد_ناميس` | `sql.run.unduplicate_field_names` | دالة |
| `سقل_شغّل_ونيكود_وريتير` | `sql.run.UnicodeWriter` | دالة |
| `سقل_شغّل_ونيكود_وريتير_وريتيرو` | `sql.run.UnicodeWriter.writerow` | دالة |
| `سقل_شغّل_ونيكود_وريتير_وريتيروس` | `sql.run.UnicodeWriter.writerows` | دالة |
| `سقل_شغّل_ينتيربريت_روكاونت` | `sql.run.interpret_rowcount` | دالة |
| `سقل_كولومن_جويسير_كولومن` | `sql.column_guesser.Column` | دالة |
| `سقل_كولومن_جويسير_كولومن_جويسير_ميكسين` | `sql.column_guesser.ColumnGuesserMixin` | دالة |
| `سقل_كولومن_جويسير_كولومن_جويسير_ميكسين_جويس_بلوت_كولومنس` | `sql.column_guesser.ColumnGuesserMixin.guess_plot_columns` | دالة |
| `سقل_كولومن_جويسير_كولومن_جويسير_ميكسين_جويس_بي_كولومنس` | `sql.column_guesser.ColumnGuesserMixin.guess_pie_columns` | دالة |
| `سقل_كولومن_جويسير_هل_كوانتيتي` | `sql.column_guesser.is_quantity` | دالة |
| `سقل_كونيكتيون_راوغ_قاموس_جلب` | `sql.connection.rough_dict_get` | دالة |
| `سقل_كونيكتيون_كونيكتيون` | `sql.connection.Connection` | دالة |
| `سقل_كونيكتيون_كونيكتيون_أغلق` | `sql.connection.Connection.close` | دالة |
| `سقل_كونيكتيون_كونيكتيون_اسيجن_اسم` | `sql.connection.Connection.assign_name` | دالة |
| `سقل_كونيكتيون_كونيكتيون_تيل_فورمات` | `sql.connection.Connection.tell_format` | دالة |
| `سقل_كونيكتيون_كونيكتيون_خطأ` | `sql.connection.ConnectionError` | دالة |
| `سقل_كونيكتيون_كونيكتيون_ضبط` | `sql.connection.Connection.set` | دالة |
| `سقل_كونيكتيون_كونيكتيون_كونيكتيون_قائمة` | `sql.connection.Connection.connection_list` | دالة |
| `سقل_ماجيك_حمّل_يبيثون_يكستينسيون` | `sql.magic.load_ipython_extension` | دالة |
| `سقل_ماجيك_سقل_ماجيك` | `sql.magic.SqlMagic` | دالة |
| `سقل_ماجيك_سقل_ماجيك_يكسيكوت` | `sql.magic.SqlMagic.execute` | دالة |
