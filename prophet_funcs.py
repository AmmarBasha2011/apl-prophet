"""مولّد تلقائياً — مكتبة prophet لـ APL.

التنبؤ بالسلاسل الزمنية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prophet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROPHET_FUNCS = {
    "نبي_بلوت_أضف_تشانجيبوينتس_إلى_بلوت": "prophet.plot.add_changepoints_to_plot",
    "نبي_بلوت_بلوت": "prophet.plot.plot",
    "نبي_بلوت_بلوت_بلوتلي": "prophet.plot.plot_plotly",
    "نبي_بلوت_بلوت_سيسوناليتي": "prophet.plot.plot_seasonality",
    "نبي_بلوت_بلوت_سيسوناليتي_بلوتلي": "prophet.plot.plot_seasonality_plotly",
    "نبي_بلوت_بلوت_فوريكاست_كومبونينت": "prophet.plot.plot_forecast_component",
    "نبي_بلوت_بلوت_فوريكاست_كومبونينت_بلوتلي": "prophet.plot.plot_forecast_component_plotly",
    "نبي_بلوت_بلوت_كروس_فاليداتيون_متري": "prophet.plot.plot_cross_validation_metric",
    "نبي_بلوت_بلوت_كومبونينتس": "prophet.plot.plot_components",
    "نبي_بلوت_بلوت_كومبونينتس_بلوتلي": "prophet.plot.plot_components_plotly",
    "نبي_بلوت_بلوت_ويكلي": "prophet.plot.plot_weekly",
    "نبي_بلوت_بلوت_يرلي": "prophet.plot.plot_yearly",
    "نبي_بلوت_جلب_سيسوناليتي_بلوتلي_بروبس": "prophet.plot.get_seasonality_plotly_props",
    "نبي_بلوت_جلب_فوريكاست_كومبونينت_بلوتلي_بروبس": "prophet.plot.get_forecast_component_plotly_props",
    "نبي_بلوت_سيسوناليتي_بلوت_دف": "prophet.plot.seasonality_plot_df",
    "نبي_بلوت_ضبط_ي_اس_بيرسينت": "prophet.plot.set_y_as_percent",
    "نبي_دياجنوستيكس_بروفيت_انسخ": "prophet.diagnostics.prophet_copy",
    "نبي_دياجنوستيكس_جينيرات_كوتوفس": "prophet.diagnostics.generate_cutoffs",
    "نبي_دياجنوستيكس_سينجل_كوتوف_فوريكاست": "prophet.diagnostics.single_cutoff_forecast",
    "نبي_دياجنوستيكس_كروس_فاليداتيون": "prophet.diagnostics.cross_validation",
    "نبي_سيرياليز_موديل_إلى_جسون": "prophet.serialize.model_to_json",
    "نبي_سيرياليز_موديل_إلى_قاموس": "prophet.serialize.model_to_dict",
    "نبي_سيرياليز_موديل_فروم_جسون": "prophet.serialize.model_from_json",
    "نبي_سيرياليز_موديل_فروم_قاموس": "prophet.serialize.model_from_dict",
    "نبي_فوريكاستير_بروفيت": "prophet.forecaster.Prophet",
    "نبي_فوريكاستير_بروفيت_أضف_جمّع_كومبونينت": "prophet.forecaster.Prophet.add_group_component",
    "نبي_فوريكاستير_بروفيت_أضف_ريجريسور": "prophet.forecaster.Prophet.add_regressor",
    "نبي_فوريكاستير_بروفيت_أضف_سيسوناليتي": "prophet.forecaster.Prophet.add_seasonality",
    "نبي_فوريكاستير_بروفيت_أضف_كاونتري_هوليديس": "prophet.forecaster.Prophet.add_country_holidays",
    "نبي_فوريكاستير_بروفيت_بارس_سيسوناليتي_ارجس": "prophet.forecaster.Prophet.parse_seasonality_args",
    "نبي_فوريكاستير_بروفيت_بريبروسيس": "prophet.forecaster.Prophet.preprocess",
    "نبي_فوريكاستير_بروفيت_بريديكت": "prophet.forecaster.Prophet.predict",
    "نبي_فوريكاستير_بروفيت_بريديكت_تريند": "prophet.forecaster.Prophet.predict_trend",
    "نبي_فوريكاستير_بروفيت_بريديكت_سيسونال_كومبونينتس": "prophet.forecaster.Prophet.predict_seasonal_components",
    "نبي_فوريكاستير_بروفيت_بريديكت_ونسيرتينتي": "prophet.forecaster.Prophet.predict_uncertainty",
    "نبي_فوريكاستير_بروفيت_بريديكتيف_سامبليس": "prophet.forecaster.Prophet.predictive_samples",
    "نبي_فوريكاستير_بروفيت_بلوت": "prophet.forecaster.Prophet.plot",
    "نبي_فوريكاستير_بروفيت_بلوت_كومبونينتس": "prophet.forecaster.Prophet.plot_components",
    "نبي_فوريكاستير_بروفيت_بيرسينتيل": "prophet.forecaster.Prophet.percentile",
    "نبي_فوريكاستير_بروفيت_بيسيويس_لوجيستيك": "prophet.forecaster.Prophet.piecewise_logistic",
    "نبي_فوريكاستير_بروفيت_بيسيويس_لينير": "prophet.forecaster.Prophet.piecewise_linear",
    "نبي_فوريكاستير_بروفيت_ريجريسور_كولومن_ماتريكس": "prophet.forecaster.Prophet.regressor_column_matrix",
    "نبي_فوريكاستير_بروفيت_سيتوب_داتافرام": "prophet.forecaster.Prophet.setup_dataframe",
    "نبي_فوريكاستير_بروفيت_ضبط_اوتو_سيسوناليتيس": "prophet.forecaster.Prophet.set_auto_seasonalities",
    "نبي_فوريكاستير_بروفيت_ضبط_تشانجيبوينتس": "prophet.forecaster.Prophet.set_changepoints",
    "نبي_فوريكاستير_بروفيت_عينة_بريديكتيف_تريند": "prophet.forecaster.Prophet.sample_predictive_trend",
    "نبي_فوريكاستير_بروفيت_عينة_بريديكتيف_تريند_فيكتوريزيد": "prophet.forecaster.Prophet.sample_predictive_trend_vectorized",
    "نبي_فوريكاستير_بروفيت_عينة_بوستيريور_بريديكتيف": "prophet.forecaster.Prophet.sample_posterior_predictive",
    "نبي_فوريكاستير_بروفيت_عينة_موديل": "prophet.forecaster.Prophet.sample_model",
    "نبي_فوريكاستير_بروفيت_عينة_موديل_فيكتوريزيد": "prophet.forecaster.Prophet.sample_model_vectorized",
    "نبي_فوريكاستير_بروفيت_فاليدات_كولومن_اسم": "prophet.forecaster.Prophet.validate_column_name",
    "نبي_فوريكاستير_بروفيت_فاليدات_ينبوتس": "prophet.forecaster.Prophet.validate_inputs",
    "نبي_فوريكاستير_بروفيت_فاورير_سيريس": "prophet.forecaster.Prophet.fourier_series",
    "نبي_فوريكاستير_بروفيت_فلات_تريند": "prophet.forecaster.Prophet.flat_trend",
    "نبي_فوريكاستير_بروفيت_فلات_جروث_ينيت": "prophet.forecaster.Prophet.flat_growth_init",
    "نبي_فوريكاستير_بروفيت_فيت": "prophet.forecaster.Prophet.fit",
    "نبي_فوريكاستير_بروفيت_كالكولات_ينيتيال_بارامس": "prophet.forecaster.Prophet.calculate_initial_params",
    "نبي_فوريكاستير_بروفيت_كونستروكت_هوليدي_داتافرام": "prophet.forecaster.Prophet.construct_holiday_dataframe",
    "نبي_فوريكاستير_بروفيت_لوجيستيك_جروث_ينيت": "prophet.forecaster.Prophet.logistic_growth_init",
    "نبي_فوريكاستير_بروفيت_لينير_جروث_ينيت": "prophet.forecaster.Prophet.linear_growth_init",
    "نبي_فوريكاستير_بروفيت_ماك_سيسوناليتي_فيتوريس": "prophet.forecaster.Prophet.make_seasonality_features",
    "نبي_فوريكاستير_بروفيت_ماك_فوتور_داتافرام": "prophet.forecaster.Prophet.make_future_dataframe",
    "نبي_فوريكاستير_بروفيت_ماك_كل_سيسوناليتي_فيتوريس": "prophet.forecaster.Prophet.make_all_seasonality_features",
    "نبي_فوريكاستير_بروفيت_ماك_هوليدي_فيتوريس": "prophet.forecaster.Prophet.make_holiday_features",
    "نبي_فوريكاستير_بروفيت_ينيتياليز_سكاليس": "prophet.forecaster.Prophet.initialize_scales",
    "نبي_ماك_هوليديس_جلب_كاونتري_هوليديس_كلاس": "prophet.make_holidays.get_country_holidays_class",
    "نبي_ماك_هوليديس_جلب_هوليدي_ناميس": "prophet.make_holidays.get_holiday_names",
    "نبي_ماك_هوليديس_ماك_هوليديس_دف": "prophet.make_holidays.make_holidays_df",
    "نبي_موديلس_I_ستان_باكيند": "prophet.models.IStanBackend",
    "نبي_موديلس_I_ستان_باكيند_جلب_نوع": "prophet.models.IStanBackend.get_type",
    "نبي_موديلس_I_ستان_باكيند_حمّل_موديل": "prophet.models.IStanBackend.load_model",
    "نبي_موديلس_I_ستان_باكيند_سامبلينج": "prophet.models.IStanBackend.sampling",
    "نبي_موديلس_I_ستان_باكيند_ضبط_خيارات": "prophet.models.IStanBackend.set_options",
    "نبي_موديلس_I_ستان_باكيند_فيت": "prophet.models.IStanBackend.fit",
    "نبي_موديلس_I_ستان_باكيند_كلينوب": "prophet.models.IStanBackend.cleanup",
    "نبي_موديلس_تريند_ينديكاتور": "prophet.models.TrendIndicator",
    "نبي_موديلس_ستان_باكيند_ينوم": "prophet.models.StanBackendEnum",
    "نبي_موديلس_ستان_باكيند_ينوم_جلب_باكيند_كلاس": "prophet.models.StanBackendEnum.get_backend_class",
    "نبي_موديلس_كمد_ستان_بي_باكيند": "prophet.models.CmdStanPyBackend",
    "نبي_موديلس_كمد_ستان_بي_باكيند_بريبار_بيانات": "prophet.models.CmdStanPyBackend.prepare_data",
    "نبي_موديلس_كمد_ستان_بي_باكيند_جلب_نوع": "prophet.models.CmdStanPyBackend.get_type",
    "نبي_موديلس_كمد_ستان_بي_باكيند_حمّل_موديل": "prophet.models.CmdStanPyBackend.load_model",
    "نبي_موديلس_كمد_ستان_بي_باكيند_سامبلينج": "prophet.models.CmdStanPyBackend.sampling",
    "نبي_موديلس_كمد_ستان_بي_باكيند_سانيتيز_كوستوم_ينيتس": "prophet.models.CmdStanPyBackend.sanitize_custom_inits",
    "نبي_موديلس_كمد_ستان_بي_باكيند_ستان_إلى_قاموس_نومبي": "prophet.models.CmdStanPyBackend.stan_to_dict_numpy",
    "نبي_موديلس_كمد_ستان_بي_باكيند_فيت": "prophet.models.CmdStanPyBackend.fit",
    "نبي_موديلس_كمد_ستان_بي_باكيند_كلينوب": "prophet.models.CmdStanPyBackend.cleanup",
    "نبي_موديلس_موديل_بارامس": "prophet.models.ModelParams",
    "نبي_موديلس_موديل_ينبوت_بيانات": "prophet.models.ModelInputData",
    "نبي_ميتريكس_بيرفورمانك_ميتريكس": "prophet.metrics.performance_metrics",
    "نبي_ميتريكس_رمس": "prophet.metrics.rmse",
    "نبي_ميتريكس_رولينج_متوسط_حسب_ه": "prophet.metrics.rolling_mean_by_h",
    "نبي_ميتريكس_رولينج_وسيط_حسب_ه": "prophet.metrics.rolling_median_by_h",
    "نبي_ميتريكس_ريجيستير_بيرفورمانك_متري": "prophet.metrics.register_performance_metric",
    "نبي_ميتريكس_سماب": "prophet.metrics.smape",
    "نبي_ميتريكس_كوفيراج": "prophet.metrics.coverage",
    "نبي_ميتريكس_ماب": "prophet.metrics.mape",
    "نبي_ميتريكس_ماي": "prophet.metrics.mae",
    "نبي_ميتريكس_مداب": "prophet.metrics.mdape",
    "نبي_ميتريكس_مس": "prophet.metrics.mse",
    "نبي_وتيليتيس_ريجريسور_فهرس": "prophet.utilities.regressor_index",
    "نبي_وتيليتيس_ريجريسور_كويفيسينتس": "prophet.utilities.regressor_coefficients",
    "نبي_وتيليتيس_وارم_بدء_بارامس": "prophet.utilities.warm_start_params",
}

PROPHET_CONSTS = {
    "نبي_بلوت_TYPE_تشيكينج": "prophet.plot.TYPE_CHECKING",
    "نبي_دياجنوستيكس_TYPE_تشيكينج": "prophet.diagnostics.TYPE_CHECKING",
    "نبي_فوريكاستير_TYPE_تشيكينج": "prophet.forecaster.TYPE_CHECKING",
    "نبي_فوريكاستير_نانوسيكوندس_TO_ثوانٍ": "prophet.forecaster.NANOSECONDS_TO_SECONDS",
    "نبي_موديلس_TYPE_تشيكينج": "prophet.models.TYPE_CHECKING",
    "نبي_موديلس_بلاتفورم": "prophet.models.PLATFORM",
    "نبي_موديلس_كمد_ستان_بي_باكيند_كمدستان_فيرسيون": "prophet.models.CmdStanPyBackend.CMDSTAN_VERSION",
    "نبي_ميتريكس_TYPE_تشيكينج": "prophet.metrics.TYPE_CHECKING",
    "نبي_وتيليتيس_TYPE_تشيكينج": "prophet.utilities.TYPE_CHECKING",
}

IMPORT_MODULES = ['prophet', 'prophet.diagnostics', 'prophet.forecaster', 'prophet.make_holidays', 'prophet.metrics', 'prophet.models', 'prophet.plot', 'prophet.serialize', 'prophet.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:prophet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROPHET_HELP = [
    "# prophet - التنبؤ بالسلاسل الزمنية",
]

_PROPHET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prophet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROPHET_CONSTS:
        return PROPHET_CONSTS[word]
    if word in PROPHET_FUNCS:
        return PROPHET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROPHET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROPHET_TOKEN.sub(_prophet_replace, text)
