"""مولّد تلقائياً — مكتبة adaptive_greedy_search لـ APL.

مكتبة ags للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ags، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPTIVE_GREEDY_SEARCH_FUNCS = {
    "اجس_اكويسيتيون_اكويسيتيون_سكوريس": "ags.acquisition.acquisition_scores",
    "اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات": "ags.surrogates.KDEDensityRatioSurrogate",
    "اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_بريديكت": "ags.surrogates.KDEDensityRatioSurrogate.predict",
    "اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_سكور_دينسيتي_راتيو": "ags.surrogates.KDEDensityRatioSurrogate.score_density_ratio",
    "اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_فيت": "ags.surrogates.KDEDensityRatioSurrogate.fit",
    "اجس_سوروجاتيس_TPE_سوروجات": "ags.surrogates.TPESurrogate",
    "اجس_سوروجاتيس_بويلد_جب_سوروجات": "ags.surrogates.build_gp_surrogate",
    "اجس_سوروجاتيس_عشوائي_فوريست_سوروجات": "ags.surrogates.RandomForestSurrogate",
    "اجس_سوروجاتيس_عشوائي_فوريست_سوروجات_بريديكت": "ags.surrogates.RandomForestSurrogate.predict",
    "اجس_سوروجاتيس_عشوائي_فوريست_سوروجات_فيت": "ags.surrogates.RandomForestSurrogate.fit",
    "اجس_سوروجاتيس_ماك_سوروجات": "ags.surrogates.make_surrogate",
    "اجس_سيرتش_سباك_باراميتير": "ags.search_space.Parameter",
    "اجس_سيرتش_سباك_باراميتير_ديستانك": "ags.search_space.Parameter.distance",
    "اجس_سيرتش_سباك_باراميتير_نيغبور_ينديسيس": "ags.search_space.Parameter.neighbor_indices",
    "اجس_سيرتش_سباك_باراميتير_ينكود": "ags.search_space.Parameter.encode",
    "اجس_سيرتش_سباك_ترتيبي_باراميتير": "ags.search_space.OrdinalParameter",
    "اجس_سيرتش_سباك_ترتيبي_باراميتير_ديستانك": "ags.search_space.OrdinalParameter.distance",
    "اجس_سيرتش_سباك_ترتيبي_باراميتير_نيغبور_ينديسيس": "ags.search_space.OrdinalParameter.neighbor_indices",
    "اجس_سيرتش_سباك_ترتيبي_باراميتير_ينكود": "ags.search_space.OrdinalParameter.encode",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك": "ags.search_space.StructuredSearchSpace",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_اكتيف_ماسك": "ags.search_space.StructuredSearchSpace.active_mask",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_تكرار_ستاتيس": "ags.search_space.StructuredSearchSpace.iter_states",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_حالة_إلى_بارامس": "ags.search_space.StructuredSearchSpace.state_to_params",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_ديستانك": "ags.search_space.StructuredSearchSpace.distance",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_عشوائي_حالة": "ags.search_space.StructuredSearchSpace.random_state",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_عينة_ستاتيس": "ags.search_space.StructuredSearchSpace.sample_states",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_كانونيكاليز": "ags.search_space.StructuredSearchSpace.canonicalize",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_نيغبورس": "ags.search_space.StructuredSearchSpace.neighbors",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_هل_فاليد": "ags.search_space.StructuredSearchSpace.is_valid",
    "اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_ينكود": "ags.search_space.StructuredSearchSpace.encode",
    "اجس_سيرتش_سباك_عشري_باراميتير": "ags.search_space.FloatParameter",
    "اجس_سيرتش_سباك_كاتيجوريكال_باراميتير": "ags.search_space.CategoricalParameter",
    "اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_ديستانك": "ags.search_space.CategoricalParameter.distance",
    "اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_نيغبور_ينديسيس": "ags.search_space.CategoricalParameter.neighbor_indices",
    "اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_ينكود": "ags.search_space.CategoricalParameter.encode",
    "اجس_سيرتش_سباك_كونديتيونال_باراميتير": "ags.search_space.ConditionalParameter",
    "اجس_سيرتش_سباك_كونديتيونال_باراميتير_ديستانك": "ags.search_space.ConditionalParameter.distance",
    "اجس_سيرتش_سباك_كونديتيونال_باراميتير_نيغبور_ينديسيس": "ags.search_space.ConditionalParameter.neighbor_indices",
    "اجس_سيرتش_سباك_كونديتيونال_باراميتير_ينكود": "ags.search_space.ConditionalParameter.encode",
    "اجس_سيرتش_سباك_نوميريك_باراميتير": "ags.search_space.NumericParameter",
    "اجس_سيرتش_سباك_نوميريك_باراميتير_ديستانك": "ags.search_space.NumericParameter.distance",
    "اجس_سيرتش_سباك_نوميريك_باراميتير_نيغبور_ينديسيس": "ags.search_space.NumericParameter.neighbor_indices",
    "اجس_سيرتش_سباك_نوميريك_باراميتير_ينكود": "ags.search_space.NumericParameter.encode",
    "اجس_سيرتش_سباك_ينتيجير_باراميتير": "ags.search_space.IntegerParameter",
    "اجس_سيرتش_سباك_ينفير_باراميتير": "ags.search_space.infer_parameter",
    "اجس_كور_ادابتيف_جريدي_سيرتش": "ags.core.AdaptiveGreedySearch",
    "اجس_كور_ادابتيف_جريدي_سيرتش_اكويسيتيون_سكوريس": "ags.core.AdaptiveGreedySearch.acquisition_scores",
    "اجس_كور_ادابتيف_جريدي_سيرتش_بروفيل_ريبورت": "ags.core.AdaptiveGreedySearch.profile_report",
    "اجس_كور_ادابتيف_جريدي_سيرتش_بريديكت_ونسيرتينتي": "ags.core.AdaptiveGreedySearch.predict_uncertainty",
    "اجس_كور_ادابتيف_جريدي_سيرتش_جلب_نيغبورس": "ags.core.AdaptiveGreedySearch.get_neighbors",
    "اجس_كور_ادابتيف_جريدي_سيرتش_حالة_إلى_بارامس": "ags.core.AdaptiveGreedySearch.state_to_params",
    "اجس_كور_ادابتيف_جريدي_سيرتش_حالة_إلى_فيتوريس": "ags.core.AdaptiveGreedySearch.state_to_features",
    "اجس_كور_ادابتيف_جريدي_سيرتش_ديستانك": "ags.core.AdaptiveGreedySearch.distance",
    "اجس_كور_ادابتيف_جريدي_سيرتش_فيت": "ags.core.AdaptiveGreedySearch.fit",
    "اجس_كور_ادابتيف_جريدي_سيرتش_فيت_سوروجات": "ags.core.AdaptiveGreedySearch.fit_surrogate",
    "اجس_كور_ادابتيف_جريدي_سيرتش_كالكولات_ف": "ags.core.AdaptiveGreedySearch.calculate_f",
    "اجس_كور_ادابتيف_جريدي_سيرتش_يفالوات_باتش": "ags.core.AdaptiveGreedySearch.evaluate_batch",
    "اجس_كور_كليمبير": "ags.core.Climber",
    "اجس_وتيلس_ساف_فهرس": "ags.utils.safe_index",
}

ADAPTIVE_GREEDY_SEARCH_CONSTS = {
    "اجس_سيرتش_سباك_يناكتيف_INDEX": "ags.search_space.INACTIVE_INDEX",
    "اجس_كور_NEG_INF": "ags.core.NEG_INF",
}

IMPORT_MODULES = ['ags', 'ags.acquisition', 'ags.core', 'ags.search_space', 'ags.surrogates', 'ags.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ags)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPTIVE_GREEDY_SEARCH_HELP = [
    "# adaptive_greedy_search - مكتبة ags للغة APL",
]

_ADAPTIVE_GREEDY_SEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adaptive_greedy_search_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPTIVE_GREEDY_SEARCH_CONSTS:
        return ADAPTIVE_GREEDY_SEARCH_CONSTS[word]
    if word in ADAPTIVE_GREEDY_SEARCH_FUNCS:
        return ADAPTIVE_GREEDY_SEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPTIVE_GREEDY_SEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPTIVE_GREEDY_SEARCH_TOKEN.sub(_adaptive_greedy_search_replace, text)
