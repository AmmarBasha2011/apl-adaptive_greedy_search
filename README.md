# مكتبة adaptive_greedy_search للغة APL

مكتبة ags للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ags`.

## التثبيت

```
عمار مكتبة تحميل adaptive_greedy_search
```

أو من داخل مشروعك:

```apl
استورد ags
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ags`، فلازم تكون متسطبة:

```
pip install adaptive-greedy-search
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 59، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجس_اكويسيتيون_اكويسيتيون_سكوريس` | `ags.acquisition.acquisition_scores` | دالة |
| `اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات` | `ags.surrogates.KDEDensityRatioSurrogate` | دالة |
| `اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_بريديكت` | `ags.surrogates.KDEDensityRatioSurrogate.predict` | دالة |
| `اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_سكور_دينسيتي_راتيو` | `ags.surrogates.KDEDensityRatioSurrogate.score_density_ratio` | دالة |
| `اجس_سوروجاتيس_KDE_دينسيتي_راتيو_سوروجات_فيت` | `ags.surrogates.KDEDensityRatioSurrogate.fit` | دالة |
| `اجس_سوروجاتيس_TPE_سوروجات` | `ags.surrogates.TPESurrogate` | دالة |
| `اجس_سوروجاتيس_بويلد_جب_سوروجات` | `ags.surrogates.build_gp_surrogate` | دالة |
| `اجس_سوروجاتيس_عشوائي_فوريست_سوروجات` | `ags.surrogates.RandomForestSurrogate` | دالة |
| `اجس_سوروجاتيس_عشوائي_فوريست_سوروجات_بريديكت` | `ags.surrogates.RandomForestSurrogate.predict` | دالة |
| `اجس_سوروجاتيس_عشوائي_فوريست_سوروجات_فيت` | `ags.surrogates.RandomForestSurrogate.fit` | دالة |
| `اجس_سوروجاتيس_ماك_سوروجات` | `ags.surrogates.make_surrogate` | دالة |
| `اجس_سيرتش_سباك_باراميتير` | `ags.search_space.Parameter` | دالة |
| `اجس_سيرتش_سباك_باراميتير_ديستانك` | `ags.search_space.Parameter.distance` | دالة |
| `اجس_سيرتش_سباك_باراميتير_نيغبور_ينديسيس` | `ags.search_space.Parameter.neighbor_indices` | دالة |
| `اجس_سيرتش_سباك_باراميتير_ينكود` | `ags.search_space.Parameter.encode` | دالة |
| `اجس_سيرتش_سباك_ترتيبي_باراميتير` | `ags.search_space.OrdinalParameter` | دالة |
| `اجس_سيرتش_سباك_ترتيبي_باراميتير_ديستانك` | `ags.search_space.OrdinalParameter.distance` | دالة |
| `اجس_سيرتش_سباك_ترتيبي_باراميتير_نيغبور_ينديسيس` | `ags.search_space.OrdinalParameter.neighbor_indices` | دالة |
| `اجس_سيرتش_سباك_ترتيبي_باراميتير_ينكود` | `ags.search_space.OrdinalParameter.encode` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك` | `ags.search_space.StructuredSearchSpace` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_اكتيف_ماسك` | `ags.search_space.StructuredSearchSpace.active_mask` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_تكرار_ستاتيس` | `ags.search_space.StructuredSearchSpace.iter_states` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_حالة_إلى_بارامس` | `ags.search_space.StructuredSearchSpace.state_to_params` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_ديستانك` | `ags.search_space.StructuredSearchSpace.distance` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_عشوائي_حالة` | `ags.search_space.StructuredSearchSpace.random_state` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_عينة_ستاتيس` | `ags.search_space.StructuredSearchSpace.sample_states` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_كانونيكاليز` | `ags.search_space.StructuredSearchSpace.canonicalize` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_نيغبورس` | `ags.search_space.StructuredSearchSpace.neighbors` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_هل_فاليد` | `ags.search_space.StructuredSearchSpace.is_valid` | دالة |
| `اجس_سيرتش_سباك_ستروكتوريد_سيرتش_سباك_ينكود` | `ags.search_space.StructuredSearchSpace.encode` | دالة |
| `اجس_سيرتش_سباك_عشري_باراميتير` | `ags.search_space.FloatParameter` | دالة |
| `اجس_سيرتش_سباك_كاتيجوريكال_باراميتير` | `ags.search_space.CategoricalParameter` | دالة |
| `اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_ديستانك` | `ags.search_space.CategoricalParameter.distance` | دالة |
| `اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_نيغبور_ينديسيس` | `ags.search_space.CategoricalParameter.neighbor_indices` | دالة |
| `اجس_سيرتش_سباك_كاتيجوريكال_باراميتير_ينكود` | `ags.search_space.CategoricalParameter.encode` | دالة |
| `اجس_سيرتش_سباك_كونديتيونال_باراميتير` | `ags.search_space.ConditionalParameter` | دالة |
| `اجس_سيرتش_سباك_كونديتيونال_باراميتير_ديستانك` | `ags.search_space.ConditionalParameter.distance` | دالة |
| `اجس_سيرتش_سباك_كونديتيونال_باراميتير_نيغبور_ينديسيس` | `ags.search_space.ConditionalParameter.neighbor_indices` | دالة |
| `اجس_سيرتش_سباك_كونديتيونال_باراميتير_ينكود` | `ags.search_space.ConditionalParameter.encode` | دالة |
| `اجس_سيرتش_سباك_نوميريك_باراميتير` | `ags.search_space.NumericParameter` | دالة |
| `اجس_سيرتش_سباك_نوميريك_باراميتير_ديستانك` | `ags.search_space.NumericParameter.distance` | دالة |
| `اجس_سيرتش_سباك_نوميريك_باراميتير_نيغبور_ينديسيس` | `ags.search_space.NumericParameter.neighbor_indices` | دالة |
| `اجس_سيرتش_سباك_نوميريك_باراميتير_ينكود` | `ags.search_space.NumericParameter.encode` | دالة |
| `اجس_سيرتش_سباك_ينتيجير_باراميتير` | `ags.search_space.IntegerParameter` | دالة |
| `اجس_سيرتش_سباك_ينفير_باراميتير` | `ags.search_space.infer_parameter` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش` | `ags.core.AdaptiveGreedySearch` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_اكويسيتيون_سكوريس` | `ags.core.AdaptiveGreedySearch.acquisition_scores` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_بروفيل_ريبورت` | `ags.core.AdaptiveGreedySearch.profile_report` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_بريديكت_ونسيرتينتي` | `ags.core.AdaptiveGreedySearch.predict_uncertainty` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_جلب_نيغبورس` | `ags.core.AdaptiveGreedySearch.get_neighbors` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_حالة_إلى_بارامس` | `ags.core.AdaptiveGreedySearch.state_to_params` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_حالة_إلى_فيتوريس` | `ags.core.AdaptiveGreedySearch.state_to_features` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_ديستانك` | `ags.core.AdaptiveGreedySearch.distance` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_فيت` | `ags.core.AdaptiveGreedySearch.fit` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_فيت_سوروجات` | `ags.core.AdaptiveGreedySearch.fit_surrogate` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_كالكولات_ف` | `ags.core.AdaptiveGreedySearch.calculate_f` | دالة |
| `اجس_كور_ادابتيف_جريدي_سيرتش_يفالوات_باتش` | `ags.core.AdaptiveGreedySearch.evaluate_batch` | دالة |
| `اجس_كور_كليمبير` | `ags.core.Climber` | دالة |
| `اجس_وتيلس_ساف_فهرس` | `ags.utils.safe_index` | دالة |
| `اجس_سيرتش_سباك_يناكتيف_INDEX` | `ags.search_space.INACTIVE_INDEX` | ثابت |
| `اجس_كور_NEG_INF` | `ags.core.NEG_INF` | ثابت |
