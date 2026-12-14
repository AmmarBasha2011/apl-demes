"""مولّد تلقائياً — مكتبة demes لـ APL.

مكتبة demes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية demes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEMES_FUNCS = {
    "ديميس_حمّل_فرّغ_حمّل": "demes.load_dump.load",
    "ديميس_حمّل_فرّغ_حمّل_اسديكت": "demes.load_dump.load_asdict",
    "ديميس_حمّل_فرّغ_حمّل_كل": "demes.load_dump.load_all",
    "ديميس_حمّل_فرّغ_دومبس": "demes.load_dump.dumps",
    "ديميس_حمّل_فرّغ_فرّغ": "demes.load_dump.dump",
    "ديميس_حمّل_فرّغ_فرّغ_كل": "demes.load_dump.dump_all",
    "ديميس_حمّل_فرّغ_لودس": "demes.load_dump.loads",
    "ديميس_حمّل_فرّغ_لودس_اسديكت": "demes.load_dump.loads_asdict",
    "ديميس_ديميس_أدرج_ديفاولتس": "demes.demes.insert_defaults",
    "ديميس_ديميس_ادميكس": "demes.demes.Admix",
    "ديميس_ديميس_ادميكس_اسيرت_أغلق": "demes.demes.Admix.assert_close",
    "ديميس_ديميس_ادميكس_يسكلوس": "demes.demes.Admix.isclose",
    "ديميس_ديميس_اسحب_عنصر": "demes.demes.pop_item",
    "ديميس_ديميس_اسحب_قائمة": "demes.demes.pop_list",
    "ديميس_ديميس_اسحب_وبجيكت": "demes.demes.pop_object",
    "ديميس_ديميس_اسيميتريك_ميجراتيون": "demes.demes.AsymmetricMigration",
    "ديميس_ديميس_اسيميتريك_ميجراتيون_اسيرت_أغلق": "demes.demes.AsymmetricMigration.assert_close",
    "ديميس_ديميس_اسيميتريك_ميجراتيون_يسكلوس": "demes.demes.AsymmetricMigration.isclose",
    "ديميس_ديميس_برانتش": "demes.demes.Branch",
    "ديميس_ديميس_برانتش_اسيرت_أغلق": "demes.demes.Branch.assert_close",
    "ديميس_ديميس_برانتش_يسكلوس": "demes.demes.Branch.isclose",
    "ديميس_ديميس_بوسيتيف": "demes.demes.positive",
    "ديميس_ديميس_بولس": "demes.demes.Pulse",
    "ديميس_ديميس_بولس_اسيرت_أغلق": "demes.demes.Pulse.assert_close",
    "ديميس_ديميس_بولس_يسكلوس": "demes.demes.Pulse.isclose",
    "ديميس_ديميس_بويلدير": "demes.demes.Builder",
    "ديميس_ديميس_بويلدير_أضف_بولس": "demes.demes.Builder.add_pulse",
    "ديميس_ديميس_بويلدير_أضف_ديم": "demes.demes.Builder.add_deme",
    "ديميس_ديميس_بويلدير_أضف_ميجراتيون": "demes.demes.Builder.add_migration",
    "ديميس_ديميس_بويلدير_ريسولف": "demes.demes.Builder.resolve",
    "ديميس_ديميس_بويلدير_فرومديكت": "demes.demes.Builder.fromdict",
    "ديميس_ديميس_تشيك_الويد": "demes.demes.check_allowed",
    "ديميس_ديميس_تشيك_ديفاولتس": "demes.demes.check_defaults",
    "ديميس_ديميس_جراف": "demes.demes.Graph",
    "ديميس_ديميس_جراف_اسديكت": "demes.demes.Graph.asdict",
    "ديميس_ديميس_جراف_اسديكت_سيمبليفيد": "demes.demes.Graph.asdict_simplified",
    "ديميس_ديميس_جراف_اسيرت_أغلق": "demes.demes.Graph.assert_close",
    "ديميس_ديميس_جراف_بريديسيسورس": "demes.demes.Graph.predecessors",
    "ديميس_ديميس_جراف_ديسكريت_ديموجرافيك_يفينتس": "demes.demes.Graph.discrete_demographic_events",
    "ديميس_ديميس_جراف_رينام_ديميس": "demes.demes.Graph.rename_demes",
    "ديميس_ديميس_جراف_سوكسيسورس": "demes.demes.Graph.successors",
    "ديميس_ديميس_جراف_فرومديكت": "demes.demes.Graph.fromdict",
    "ديميس_ديميس_جراف_ميجراتيون_ماتريسيس": "demes.demes.Graph.migration_matrices",
    "ديميس_ديميس_جراف_يسكلوس": "demes.demes.Graph.isclose",
    "ديميس_ديميس_جراف_ين_جينيراتيونس": "demes.demes.Graph.in_generations",
    "ديميس_ديميس_ديم": "demes.demes.Deme",
    "ديميس_ديميس_ديم_اسيرت_أغلق": "demes.demes.Deme.assert_close",
    "ديميس_ديميس_ديم_حجم_عند": "demes.demes.Deme.size_at",
    "ديميس_ديميس_ديم_يسكلوس": "demes.demes.Deme.isclose",
    "ديميس_ديميس_صحيح_ور_عشري": "demes.demes.int_or_float",
    "ديميس_ديميس_فاليد_ديم_اسم": "demes.demes.valid_deme_name",
    "ديميس_ديميس_فاليدات_عنصر": "demes.demes.validate_item",
    "ديميس_ديميس_فينيت": "demes.demes.finite",
    "ديميس_ديميس_قسّم": "demes.demes.Split",
    "ديميس_ديميس_قسّم_اسيرت_أغلق": "demes.demes.Split.assert_close",
    "ديميس_ديميس_قسّم_يسكلوس": "demes.demes.Split.isclose",
    "ديميس_ديميس_مجموع_ليس_ثان_واحد": "demes.demes.sum_less_than_one",
    "ديميس_ديميس_ميرج": "demes.demes.Merge",
    "ديميس_ديميس_ميرج_اسيرت_أغلق": "demes.demes.Merge.assert_close",
    "ديميس_ديميس_ميرج_يسكلوس": "demes.demes.Merge.isclose",
    "ديميس_ديميس_نون_نيجاتيف": "demes.demes.non_negative",
    "ديميس_ديميس_نونزيرو_طول": "demes.demes.nonzero_len",
    "ديميس_ديميس_ونيت_ينتيرفال": "demes.demes.unit_interval",
    "ديميس_ديميس_يبوتش": "demes.demes.Epoch",
    "ديميس_ديميس_يبوتش_اسيرت_أغلق": "demes.demes.Epoch.assert_close",
    "ديميس_ديميس_يبوتش_يسكلوس": "demes.demes.Epoch.isclose",
    "ديميس_ديميس_يسكلوس_ديم_بروبورتيونس": "demes.demes.isclose_deme_proportions",
    "ديميس_مس_إلى_مس": "demes.ms.to_ms",
    "ديميس_مس_اربط": "demes.ms.Join",
    "ديميس_مس_بوبولاتيون_جروث_معدل_تشانج": "demes.ms.PopulationGrowthRateChange",
    "ديميس_مس_بوبولاتيون_حجم_تشانج": "demes.ms.PopulationSizeChange",
    "ديميس_مس_بويلد_بارسير": "demes.ms.build_parser",
    "ديميس_مس_بويلد_جراف": "demes.ms.build_graph",
    "ديميس_مس_جروث_معدل_تشانج": "demes.ms.GrowthRateChange",
    "ديميس_مس_حجم_تشانج": "demes.ms.SizeChange",
    "ديميس_مس_خيار": "demes.ms.Option",
    "ديميس_مس_ريماب_ديم_ناميس": "demes.ms.remap_deme_names",
    "ديميس_مس_ستروكتور": "demes.ms.Structure",
    "ديميس_مس_ستروكتور_فروم_نارجس": "demes.ms.Structure.from_nargs",
    "ديميس_مس_عشري_نص": "demes.ms.float_str",
    "ديميس_مس_فروم_مس": "demes.ms.from_ms",
    "ديميس_مس_قسّم": "demes.ms.Split",
    "ديميس_مس_قيمة_خطأ_ارجومينت_بارسير": "demes.ms.ValueErrorArgumentParser",
    "ديميس_مس_قيمة_خطأ_ارجومينت_بارسير_خطأ": "demes.ms.ValueErrorArgumentParser.error",
    "ديميس_مس_كويرك_نارجس": "demes.ms.coerce_nargs",
    "ديميس_مس_ميجراتيون_ماتريكس_تشانج": "demes.ms.MigrationMatrixChange",
    "ديميس_مس_ميجراتيون_ماتريكس_تشانج_فروم_نارجس": "demes.ms.MigrationMatrixChange.from_nargs",
    "ديميس_مس_ميجراتيون_ماتريكس_ينتري_تشانج": "demes.ms.MigrationMatrixEntryChange",
    "ديميس_مس_ميجراتيون_معدل_تشانج": "demes.ms.MigrationRateChange",
    "ديميس_مس_يفينت": "demes.ms.Event",
}

DEMES_CONSTS = {
}

IMPORT_MODULES = ['demes', 'demes.demes', 'demes.load_dump', 'demes.ms']
IMPORT_CHECK = r"(?<![\w.])(?:demes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEMES_HELP = [
    "# demes - مكتبة demes للغة APL",
]

_DEMES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _demes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEMES_CONSTS:
        return DEMES_CONSTS[word]
    if word in DEMES_FUNCS:
        return DEMES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEMES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEMES_TOKEN.sub(_demes_replace, text)
