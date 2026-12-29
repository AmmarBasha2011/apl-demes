Last updated: 2026-12-14

# مكتبة demes للغة APL

مكتبة demes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `demes`.

## التثبيت

```
عمار مكتبة تحميل demes
```

أو من داخل مشروعك:

```apl
استورد demes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `demes`، فلازم تكون متسطبة:

```
pip install demes
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 90، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديميس_حمّل_فرّغ_حمّل` | `demes.load_dump.load` | دالة |
| `ديميس_حمّل_فرّغ_حمّل_اسديكت` | `demes.load_dump.load_asdict` | دالة |
| `ديميس_حمّل_فرّغ_حمّل_كل` | `demes.load_dump.load_all` | دالة |
| `ديميس_حمّل_فرّغ_دومبس` | `demes.load_dump.dumps` | دالة |
| `ديميس_حمّل_فرّغ_فرّغ` | `demes.load_dump.dump` | دالة |
| `ديميس_حمّل_فرّغ_فرّغ_كل` | `demes.load_dump.dump_all` | دالة |
| `ديميس_حمّل_فرّغ_لودس` | `demes.load_dump.loads` | دالة |
| `ديميس_حمّل_فرّغ_لودس_اسديكت` | `demes.load_dump.loads_asdict` | دالة |
| `ديميس_ديميس_أدرج_ديفاولتس` | `demes.demes.insert_defaults` | دالة |
| `ديميس_ديميس_ادميكس` | `demes.demes.Admix` | دالة |
| `ديميس_ديميس_ادميكس_اسيرت_أغلق` | `demes.demes.Admix.assert_close` | دالة |
| `ديميس_ديميس_ادميكس_يسكلوس` | `demes.demes.Admix.isclose` | دالة |
| `ديميس_ديميس_اسحب_عنصر` | `demes.demes.pop_item` | دالة |
| `ديميس_ديميس_اسحب_قائمة` | `demes.demes.pop_list` | دالة |
| `ديميس_ديميس_اسحب_وبجيكت` | `demes.demes.pop_object` | دالة |
| `ديميس_ديميس_اسيميتريك_ميجراتيون` | `demes.demes.AsymmetricMigration` | دالة |
| `ديميس_ديميس_اسيميتريك_ميجراتيون_اسيرت_أغلق` | `demes.demes.AsymmetricMigration.assert_close` | دالة |
| `ديميس_ديميس_اسيميتريك_ميجراتيون_يسكلوس` | `demes.demes.AsymmetricMigration.isclose` | دالة |
| `ديميس_ديميس_برانتش` | `demes.demes.Branch` | دالة |
| `ديميس_ديميس_برانتش_اسيرت_أغلق` | `demes.demes.Branch.assert_close` | دالة |
| `ديميس_ديميس_برانتش_يسكلوس` | `demes.demes.Branch.isclose` | دالة |
| `ديميس_ديميس_بوسيتيف` | `demes.demes.positive` | دالة |
| `ديميس_ديميس_بولس` | `demes.demes.Pulse` | دالة |
| `ديميس_ديميس_بولس_اسيرت_أغلق` | `demes.demes.Pulse.assert_close` | دالة |
| `ديميس_ديميس_بولس_يسكلوس` | `demes.demes.Pulse.isclose` | دالة |
| `ديميس_ديميس_بويلدير` | `demes.demes.Builder` | دالة |
| `ديميس_ديميس_بويلدير_أضف_بولس` | `demes.demes.Builder.add_pulse` | دالة |
| `ديميس_ديميس_بويلدير_أضف_ديم` | `demes.demes.Builder.add_deme` | دالة |
| `ديميس_ديميس_بويلدير_أضف_ميجراتيون` | `demes.demes.Builder.add_migration` | دالة |
| `ديميس_ديميس_بويلدير_ريسولف` | `demes.demes.Builder.resolve` | دالة |
| `ديميس_ديميس_بويلدير_فرومديكت` | `demes.demes.Builder.fromdict` | دالة |
| `ديميس_ديميس_تشيك_الويد` | `demes.demes.check_allowed` | دالة |
| `ديميس_ديميس_تشيك_ديفاولتس` | `demes.demes.check_defaults` | دالة |
| `ديميس_ديميس_جراف` | `demes.demes.Graph` | دالة |
| `ديميس_ديميس_جراف_اسديكت` | `demes.demes.Graph.asdict` | دالة |
| `ديميس_ديميس_جراف_اسديكت_سيمبليفيد` | `demes.demes.Graph.asdict_simplified` | دالة |
| `ديميس_ديميس_جراف_اسيرت_أغلق` | `demes.demes.Graph.assert_close` | دالة |
| `ديميس_ديميس_جراف_بريديسيسورس` | `demes.demes.Graph.predecessors` | دالة |
| `ديميس_ديميس_جراف_ديسكريت_ديموجرافيك_يفينتس` | `demes.demes.Graph.discrete_demographic_events` | دالة |
| `ديميس_ديميس_جراف_رينام_ديميس` | `demes.demes.Graph.rename_demes` | دالة |
| `ديميس_ديميس_جراف_سوكسيسورس` | `demes.demes.Graph.successors` | دالة |
| `ديميس_ديميس_جراف_فرومديكت` | `demes.demes.Graph.fromdict` | دالة |
| `ديميس_ديميس_جراف_ميجراتيون_ماتريسيس` | `demes.demes.Graph.migration_matrices` | دالة |
| `ديميس_ديميس_جراف_يسكلوس` | `demes.demes.Graph.isclose` | دالة |
| `ديميس_ديميس_جراف_ين_جينيراتيونس` | `demes.demes.Graph.in_generations` | دالة |
| `ديميس_ديميس_ديم` | `demes.demes.Deme` | دالة |
| `ديميس_ديميس_ديم_اسيرت_أغلق` | `demes.demes.Deme.assert_close` | دالة |
| `ديميس_ديميس_ديم_حجم_عند` | `demes.demes.Deme.size_at` | دالة |
| `ديميس_ديميس_ديم_يسكلوس` | `demes.demes.Deme.isclose` | دالة |
| `ديميس_ديميس_صحيح_ور_عشري` | `demes.demes.int_or_float` | دالة |
| `ديميس_ديميس_فاليد_ديم_اسم` | `demes.demes.valid_deme_name` | دالة |
| `ديميس_ديميس_فاليدات_عنصر` | `demes.demes.validate_item` | دالة |
| `ديميس_ديميس_فينيت` | `demes.demes.finite` | دالة |
| `ديميس_ديميس_قسّم` | `demes.demes.Split` | دالة |
| `ديميس_ديميس_قسّم_اسيرت_أغلق` | `demes.demes.Split.assert_close` | دالة |
| `ديميس_ديميس_قسّم_يسكلوس` | `demes.demes.Split.isclose` | دالة |
| `ديميس_ديميس_مجموع_ليس_ثان_واحد` | `demes.demes.sum_less_than_one` | دالة |
| `ديميس_ديميس_ميرج` | `demes.demes.Merge` | دالة |
| `ديميس_ديميس_ميرج_اسيرت_أغلق` | `demes.demes.Merge.assert_close` | دالة |
| `ديميس_ديميس_ميرج_يسكلوس` | `demes.demes.Merge.isclose` | دالة |
| `ديميس_ديميس_نون_نيجاتيف` | `demes.demes.non_negative` | دالة |
| `ديميس_ديميس_نونزيرو_طول` | `demes.demes.nonzero_len` | دالة |
| `ديميس_ديميس_ونيت_ينتيرفال` | `demes.demes.unit_interval` | دالة |
| `ديميس_ديميس_يبوتش` | `demes.demes.Epoch` | دالة |
| `ديميس_ديميس_يبوتش_اسيرت_أغلق` | `demes.demes.Epoch.assert_close` | دالة |
| `ديميس_ديميس_يبوتش_يسكلوس` | `demes.demes.Epoch.isclose` | دالة |
| `ديميس_ديميس_يسكلوس_ديم_بروبورتيونس` | `demes.demes.isclose_deme_proportions` | دالة |
| `ديميس_مس_إلى_مس` | `demes.ms.to_ms` | دالة |
| `ديميس_مس_اربط` | `demes.ms.Join` | دالة |
| `ديميس_مس_بوبولاتيون_جروث_معدل_تشانج` | `demes.ms.PopulationGrowthRateChange` | دالة |
| `ديميس_مس_بوبولاتيون_حجم_تشانج` | `demes.ms.PopulationSizeChange` | دالة |
| `ديميس_مس_بويلد_بارسير` | `demes.ms.build_parser` | دالة |
| `ديميس_مس_بويلد_جراف` | `demes.ms.build_graph` | دالة |
| `ديميس_مس_جروث_معدل_تشانج` | `demes.ms.GrowthRateChange` | دالة |
| `ديميس_مس_حجم_تشانج` | `demes.ms.SizeChange` | دالة |
| `ديميس_مس_خيار` | `demes.ms.Option` | دالة |
| `ديميس_مس_ريماب_ديم_ناميس` | `demes.ms.remap_deme_names` | دالة |
| `ديميس_مس_ستروكتور` | `demes.ms.Structure` | دالة |
| `ديميس_مس_ستروكتور_فروم_نارجس` | `demes.ms.Structure.from_nargs` | دالة |
| `ديميس_مس_عشري_نص` | `demes.ms.float_str` | دالة |
| `ديميس_مس_فروم_مس` | `demes.ms.from_ms` | دالة |
| `ديميس_مس_قسّم` | `demes.ms.Split` | دالة |
| `ديميس_مس_قيمة_خطأ_ارجومينت_بارسير` | `demes.ms.ValueErrorArgumentParser` | دالة |
| `ديميس_مس_قيمة_خطأ_ارجومينت_بارسير_خطأ` | `demes.ms.ValueErrorArgumentParser.error` | دالة |
| `ديميس_مس_كويرك_نارجس` | `demes.ms.coerce_nargs` | دالة |
| `ديميس_مس_ميجراتيون_ماتريكس_تشانج` | `demes.ms.MigrationMatrixChange` | دالة |
| `ديميس_مس_ميجراتيون_ماتريكس_تشانج_فروم_نارجس` | `demes.ms.MigrationMatrixChange.from_nargs` | دالة |
| `ديميس_مس_ميجراتيون_ماتريكس_ينتري_تشانج` | `demes.ms.MigrationMatrixEntryChange` | دالة |
| `ديميس_مس_ميجراتيون_معدل_تشانج` | `demes.ms.MigrationRateChange` | دالة |
| `ديميس_مس_يفينت` | `demes.ms.Event` | دالة |
