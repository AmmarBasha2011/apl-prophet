# مكتبة prophet للغة APL

التنبؤ بالسلاسل الزمنية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prophet`.

## التثبيت

```
عمار مكتبة تحميل prophet
```

أو من داخل مشروعك:

```apl
استورد prophet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prophet`، فلازم تكون متسطبة:

```
pip install prophet
```

## الكلمات اللي بتضيفها

**112 عنصراً عربياً** (الدوال: 103، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نبي_بلوت_أضف_تشانجيبوينتس_إلى_بلوت` | `prophet.plot.add_changepoints_to_plot` | دالة |
| `نبي_بلوت_بلوت` | `prophet.plot.plot` | دالة |
| `نبي_بلوت_بلوت_بلوتلي` | `prophet.plot.plot_plotly` | دالة |
| `نبي_بلوت_بلوت_سيسوناليتي` | `prophet.plot.plot_seasonality` | دالة |
| `نبي_بلوت_بلوت_سيسوناليتي_بلوتلي` | `prophet.plot.plot_seasonality_plotly` | دالة |
| `نبي_بلوت_بلوت_فوريكاست_كومبونينت` | `prophet.plot.plot_forecast_component` | دالة |
| `نبي_بلوت_بلوت_فوريكاست_كومبونينت_بلوتلي` | `prophet.plot.plot_forecast_component_plotly` | دالة |
| `نبي_بلوت_بلوت_كروس_فاليداتيون_متري` | `prophet.plot.plot_cross_validation_metric` | دالة |
| `نبي_بلوت_بلوت_كومبونينتس` | `prophet.plot.plot_components` | دالة |
| `نبي_بلوت_بلوت_كومبونينتس_بلوتلي` | `prophet.plot.plot_components_plotly` | دالة |
| `نبي_بلوت_بلوت_ويكلي` | `prophet.plot.plot_weekly` | دالة |
| `نبي_بلوت_بلوت_يرلي` | `prophet.plot.plot_yearly` | دالة |
| `نبي_بلوت_جلب_سيسوناليتي_بلوتلي_بروبس` | `prophet.plot.get_seasonality_plotly_props` | دالة |
| `نبي_بلوت_جلب_فوريكاست_كومبونينت_بلوتلي_بروبس` | `prophet.plot.get_forecast_component_plotly_props` | دالة |
| `نبي_بلوت_سيسوناليتي_بلوت_دف` | `prophet.plot.seasonality_plot_df` | دالة |
| `نبي_بلوت_ضبط_ي_اس_بيرسينت` | `prophet.plot.set_y_as_percent` | دالة |
| `نبي_دياجنوستيكس_بروفيت_انسخ` | `prophet.diagnostics.prophet_copy` | دالة |
| `نبي_دياجنوستيكس_جينيرات_كوتوفس` | `prophet.diagnostics.generate_cutoffs` | دالة |
| `نبي_دياجنوستيكس_سينجل_كوتوف_فوريكاست` | `prophet.diagnostics.single_cutoff_forecast` | دالة |
| `نبي_دياجنوستيكس_كروس_فاليداتيون` | `prophet.diagnostics.cross_validation` | دالة |
| `نبي_سيرياليز_موديل_إلى_جسون` | `prophet.serialize.model_to_json` | دالة |
| `نبي_سيرياليز_موديل_إلى_قاموس` | `prophet.serialize.model_to_dict` | دالة |
| `نبي_سيرياليز_موديل_فروم_جسون` | `prophet.serialize.model_from_json` | دالة |
| `نبي_سيرياليز_موديل_فروم_قاموس` | `prophet.serialize.model_from_dict` | دالة |
| `نبي_فوريكاستير_بروفيت` | `prophet.forecaster.Prophet` | دالة |
| `نبي_فوريكاستير_بروفيت_أضف_جمّع_كومبونينت` | `prophet.forecaster.Prophet.add_group_component` | دالة |
| `نبي_فوريكاستير_بروفيت_أضف_ريجريسور` | `prophet.forecaster.Prophet.add_regressor` | دالة |
| `نبي_فوريكاستير_بروفيت_أضف_سيسوناليتي` | `prophet.forecaster.Prophet.add_seasonality` | دالة |
| `نبي_فوريكاستير_بروفيت_أضف_كاونتري_هوليديس` | `prophet.forecaster.Prophet.add_country_holidays` | دالة |
| `نبي_فوريكاستير_بروفيت_بارس_سيسوناليتي_ارجس` | `prophet.forecaster.Prophet.parse_seasonality_args` | دالة |
| `نبي_فوريكاستير_بروفيت_بريبروسيس` | `prophet.forecaster.Prophet.preprocess` | دالة |
| `نبي_فوريكاستير_بروفيت_بريديكت` | `prophet.forecaster.Prophet.predict` | دالة |
| `نبي_فوريكاستير_بروفيت_بريديكت_تريند` | `prophet.forecaster.Prophet.predict_trend` | دالة |
| `نبي_فوريكاستير_بروفيت_بريديكت_سيسونال_كومبونينتس` | `prophet.forecaster.Prophet.predict_seasonal_components` | دالة |
| `نبي_فوريكاستير_بروفيت_بريديكت_ونسيرتينتي` | `prophet.forecaster.Prophet.predict_uncertainty` | دالة |
| `نبي_فوريكاستير_بروفيت_بريديكتيف_سامبليس` | `prophet.forecaster.Prophet.predictive_samples` | دالة |
| `نبي_فوريكاستير_بروفيت_بلوت` | `prophet.forecaster.Prophet.plot` | دالة |
| `نبي_فوريكاستير_بروفيت_بلوت_كومبونينتس` | `prophet.forecaster.Prophet.plot_components` | دالة |
| `نبي_فوريكاستير_بروفيت_بيرسينتيل` | `prophet.forecaster.Prophet.percentile` | دالة |
| `نبي_فوريكاستير_بروفيت_بيسيويس_لوجيستيك` | `prophet.forecaster.Prophet.piecewise_logistic` | دالة |
| `نبي_فوريكاستير_بروفيت_بيسيويس_لينير` | `prophet.forecaster.Prophet.piecewise_linear` | دالة |
| `نبي_فوريكاستير_بروفيت_ريجريسور_كولومن_ماتريكس` | `prophet.forecaster.Prophet.regressor_column_matrix` | دالة |
| `نبي_فوريكاستير_بروفيت_سيتوب_داتافرام` | `prophet.forecaster.Prophet.setup_dataframe` | دالة |
| `نبي_فوريكاستير_بروفيت_ضبط_اوتو_سيسوناليتيس` | `prophet.forecaster.Prophet.set_auto_seasonalities` | دالة |
| `نبي_فوريكاستير_بروفيت_ضبط_تشانجيبوينتس` | `prophet.forecaster.Prophet.set_changepoints` | دالة |
| `نبي_فوريكاستير_بروفيت_عينة_بريديكتيف_تريند` | `prophet.forecaster.Prophet.sample_predictive_trend` | دالة |
| `نبي_فوريكاستير_بروفيت_عينة_بريديكتيف_تريند_فيكتوريزيد` | `prophet.forecaster.Prophet.sample_predictive_trend_vectorized` | دالة |
| `نبي_فوريكاستير_بروفيت_عينة_بوستيريور_بريديكتيف` | `prophet.forecaster.Prophet.sample_posterior_predictive` | دالة |
| `نبي_فوريكاستير_بروفيت_عينة_موديل` | `prophet.forecaster.Prophet.sample_model` | دالة |
| `نبي_فوريكاستير_بروفيت_عينة_موديل_فيكتوريزيد` | `prophet.forecaster.Prophet.sample_model_vectorized` | دالة |
| `نبي_فوريكاستير_بروفيت_فاليدات_كولومن_اسم` | `prophet.forecaster.Prophet.validate_column_name` | دالة |
| `نبي_فوريكاستير_بروفيت_فاليدات_ينبوتس` | `prophet.forecaster.Prophet.validate_inputs` | دالة |
| `نبي_فوريكاستير_بروفيت_فاورير_سيريس` | `prophet.forecaster.Prophet.fourier_series` | دالة |
| `نبي_فوريكاستير_بروفيت_فلات_تريند` | `prophet.forecaster.Prophet.flat_trend` | دالة |
| `نبي_فوريكاستير_بروفيت_فلات_جروث_ينيت` | `prophet.forecaster.Prophet.flat_growth_init` | دالة |
| `نبي_فوريكاستير_بروفيت_فيت` | `prophet.forecaster.Prophet.fit` | دالة |
| `نبي_فوريكاستير_بروفيت_كالكولات_ينيتيال_بارامس` | `prophet.forecaster.Prophet.calculate_initial_params` | دالة |
| `نبي_فوريكاستير_بروفيت_كونستروكت_هوليدي_داتافرام` | `prophet.forecaster.Prophet.construct_holiday_dataframe` | دالة |
| `نبي_فوريكاستير_بروفيت_لوجيستيك_جروث_ينيت` | `prophet.forecaster.Prophet.logistic_growth_init` | دالة |
| `نبي_فوريكاستير_بروفيت_لينير_جروث_ينيت` | `prophet.forecaster.Prophet.linear_growth_init` | دالة |
| `نبي_فوريكاستير_بروفيت_ماك_سيسوناليتي_فيتوريس` | `prophet.forecaster.Prophet.make_seasonality_features` | دالة |
| `نبي_فوريكاستير_بروفيت_ماك_فوتور_داتافرام` | `prophet.forecaster.Prophet.make_future_dataframe` | دالة |
| `نبي_فوريكاستير_بروفيت_ماك_كل_سيسوناليتي_فيتوريس` | `prophet.forecaster.Prophet.make_all_seasonality_features` | دالة |
| `نبي_فوريكاستير_بروفيت_ماك_هوليدي_فيتوريس` | `prophet.forecaster.Prophet.make_holiday_features` | دالة |
| `نبي_فوريكاستير_بروفيت_ينيتياليز_سكاليس` | `prophet.forecaster.Prophet.initialize_scales` | دالة |
| `نبي_ماك_هوليديس_جلب_كاونتري_هوليديس_كلاس` | `prophet.make_holidays.get_country_holidays_class` | دالة |
| `نبي_ماك_هوليديس_جلب_هوليدي_ناميس` | `prophet.make_holidays.get_holiday_names` | دالة |
| `نبي_ماك_هوليديس_ماك_هوليديس_دف` | `prophet.make_holidays.make_holidays_df` | دالة |
| `نبي_موديلس_I_ستان_باكيند` | `prophet.models.IStanBackend` | دالة |
| `نبي_موديلس_I_ستان_باكيند_جلب_نوع` | `prophet.models.IStanBackend.get_type` | دالة |
| `نبي_موديلس_I_ستان_باكيند_حمّل_موديل` | `prophet.models.IStanBackend.load_model` | دالة |
| `نبي_موديلس_I_ستان_باكيند_سامبلينج` | `prophet.models.IStanBackend.sampling` | دالة |
| `نبي_موديلس_I_ستان_باكيند_ضبط_خيارات` | `prophet.models.IStanBackend.set_options` | دالة |
| `نبي_موديلس_I_ستان_باكيند_فيت` | `prophet.models.IStanBackend.fit` | دالة |
| `نبي_موديلس_I_ستان_باكيند_كلينوب` | `prophet.models.IStanBackend.cleanup` | دالة |
| `نبي_موديلس_تريند_ينديكاتور` | `prophet.models.TrendIndicator` | دالة |
| `نبي_موديلس_ستان_باكيند_ينوم` | `prophet.models.StanBackendEnum` | دالة |
| `نبي_موديلس_ستان_باكيند_ينوم_جلب_باكيند_كلاس` | `prophet.models.StanBackendEnum.get_backend_class` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند` | `prophet.models.CmdStanPyBackend` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_بريبار_بيانات` | `prophet.models.CmdStanPyBackend.prepare_data` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_جلب_نوع` | `prophet.models.CmdStanPyBackend.get_type` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_حمّل_موديل` | `prophet.models.CmdStanPyBackend.load_model` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_سامبلينج` | `prophet.models.CmdStanPyBackend.sampling` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_سانيتيز_كوستوم_ينيتس` | `prophet.models.CmdStanPyBackend.sanitize_custom_inits` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_ستان_إلى_قاموس_نومبي` | `prophet.models.CmdStanPyBackend.stan_to_dict_numpy` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_فيت` | `prophet.models.CmdStanPyBackend.fit` | دالة |
| `نبي_موديلس_كمد_ستان_بي_باكيند_كلينوب` | `prophet.models.CmdStanPyBackend.cleanup` | دالة |
| `نبي_موديلس_موديل_بارامس` | `prophet.models.ModelParams` | دالة |
| `نبي_موديلس_موديل_ينبوت_بيانات` | `prophet.models.ModelInputData` | دالة |
| `نبي_ميتريكس_بيرفورمانك_ميتريكس` | `prophet.metrics.performance_metrics` | دالة |
| `نبي_ميتريكس_رمس` | `prophet.metrics.rmse` | دالة |
| `نبي_ميتريكس_رولينج_متوسط_حسب_ه` | `prophet.metrics.rolling_mean_by_h` | دالة |
| `نبي_ميتريكس_رولينج_وسيط_حسب_ه` | `prophet.metrics.rolling_median_by_h` | دالة |
| `نبي_ميتريكس_ريجيستير_بيرفورمانك_متري` | `prophet.metrics.register_performance_metric` | دالة |
| `نبي_ميتريكس_سماب` | `prophet.metrics.smape` | دالة |
| `نبي_ميتريكس_كوفيراج` | `prophet.metrics.coverage` | دالة |
| `نبي_ميتريكس_ماب` | `prophet.metrics.mape` | دالة |
| `نبي_ميتريكس_ماي` | `prophet.metrics.mae` | دالة |
| `نبي_ميتريكس_مداب` | `prophet.metrics.mdape` | دالة |
| `نبي_ميتريكس_مس` | `prophet.metrics.mse` | دالة |
| `نبي_وتيليتيس_ريجريسور_فهرس` | `prophet.utilities.regressor_index` | دالة |
| `نبي_وتيليتيس_ريجريسور_كويفيسينتس` | `prophet.utilities.regressor_coefficients` | دالة |
| `نبي_وتيليتيس_وارم_بدء_بارامس` | `prophet.utilities.warm_start_params` | دالة |
| `نبي_بلوت_TYPE_تشيكينج` | `prophet.plot.TYPE_CHECKING` | ثابت |
| `نبي_دياجنوستيكس_TYPE_تشيكينج` | `prophet.diagnostics.TYPE_CHECKING` | ثابت |
| `نبي_فوريكاستير_TYPE_تشيكينج` | `prophet.forecaster.TYPE_CHECKING` | ثابت |
| `نبي_فوريكاستير_نانوسيكوندس_TO_ثوانٍ` | `prophet.forecaster.NANOSECONDS_TO_SECONDS` | ثابت |
| `نبي_موديلس_TYPE_تشيكينج` | `prophet.models.TYPE_CHECKING` | ثابت |
| `نبي_موديلس_بلاتفورم` | `prophet.models.PLATFORM` | ثابت |
| `نبي_موديلس_كمد_ستان_بي_باكيند_كمدستان_فيرسيون` | `prophet.models.CmdStanPyBackend.CMDSTAN_VERSION` | ثابت |
| `نبي_ميتريكس_TYPE_تشيكينج` | `prophet.metrics.TYPE_CHECKING` | ثابت |
| `نبي_وتيليتيس_TYPE_تشيكينج` | `prophet.utilities.TYPE_CHECKING` | ثابت |
