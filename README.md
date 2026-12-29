Last updated: 2026-12-05

# مكتبة gmr للغة APL

مكتبة gmr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gmr`.

## التثبيت

```
عمار مكتبة تحميل gmr
```

أو من داخل مشروعك:

```apl
استورد gmr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gmr`، فلازم تكون متسطبة:

```
pip install gmr
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جمر_جم_GMM` | `gmr.gmm.GMM` | دالة |
| `جمر_جم_GMM_إلى_بروبابيليتي_دينسيتي` | `gmr.gmm.GMM.to_probability_density` | دالة |
| `جمر_جم_GMM_إلى_ريسبونسيبيليتيس` | `gmr.gmm.GMM.to_responsibilities` | دالة |
| `جمر_جم_GMM_إلى_مفن` | `gmr.gmm.GMM.to_mvn` | دالة |
| `جمر_جم_GMM_إلى_يليبسيس` | `gmr.gmm.GMM.to_ellipses` | دالة |
| `جمر_جم_GMM_ابلي_وراكل_ابروكسيماتينج_شرينكاج` | `gmr.gmm.GMM.apply_oracle_approximating_shrinkage` | دالة |
| `جمر_جم_GMM_بريديكت` | `gmr.gmm.GMM.predict` | دالة |
| `جمر_جم_GMM_شرط` | `gmr.gmm.GMM.condition` | دالة |
| `جمر_جم_GMM_عينة` | `gmr.gmm.GMM.sample` | دالة |
| `جمر_جم_GMM_عينة_كونفيدينك_ريجيون` | `gmr.gmm.GMM.sample_confidence_region` | دالة |
| `جمر_جم_GMM_فروم_سامبليس` | `gmr.gmm.GMM.from_samples` | دالة |
| `جمر_جم_GMM_هل_ين_كونفيدينك_ريجيون` | `gmr.gmm.GMM.is_in_confidence_region` | دالة |
| `جمر_جم_GMM_يكستراكت_مفن` | `gmr.gmm.GMM.extract_mvn` | دالة |
| `جمر_جم_بلوت_خطأ_يليبسيس` | `gmr.gmm.plot_error_ellipses` | دالة |
| `جمر_جم_كمينسبلوسبلوس_ينيتياليزاتيون` | `gmr.gmm.kmeansplusplus_initialization` | دالة |
| `جمر_جم_كوفاريانك_ينيتياليزاتيون` | `gmr.gmm.covariance_initialization` | دالة |
| `جمر_سكليرن_جاوسيان_ميكستور_ريجريسور` | `gmr.sklearn.GaussianMixtureRegressor` | دالة |
| `جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_بريديكت` | `gmr.sklearn.GaussianMixtureRegressor.predict` | دالة |
| `جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_ضبط_سكور_ريكويست` | `gmr.sklearn.GaussianMixtureRegressor.set_score_request` | دالة |
| `جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_فيت` | `gmr.sklearn.GaussianMixtureRegressor.fit` | دالة |
| `جمر_مفن_MVN` | `gmr.mvn.MVN` | دالة |
| `جمر_مفن_MVN_إلى_بروبابيليتي_دينسيتي` | `gmr.mvn.MVN.to_probability_density` | دالة |
| `جمر_مفن_MVN_إلى_نورم_عامل_اند_يكسبونينتس` | `gmr.mvn.MVN.to_norm_factor_and_exponents` | دالة |
| `جمر_مفن_MVN_إلى_يليبس` | `gmr.mvn.MVN.to_ellipse` | دالة |
| `جمر_مفن_MVN_بريديكت` | `gmr.mvn.MVN.predict` | دالة |
| `جمر_مفن_MVN_سكواريد_ماهالانوبيس_ديستانك` | `gmr.mvn.MVN.squared_mahalanobis_distance` | دالة |
| `جمر_مفن_MVN_سيجما_بوينتس` | `gmr.mvn.MVN.sigma_points` | دالة |
| `جمر_مفن_MVN_شرط` | `gmr.mvn.MVN.condition` | دالة |
| `جمر_مفن_MVN_عينة` | `gmr.mvn.MVN.sample` | دالة |
| `جمر_مفن_MVN_عينة_كونفيدينك_ريجيون` | `gmr.mvn.MVN.sample_confidence_region` | دالة |
| `جمر_مفن_MVN_فروم_سامبليس` | `gmr.mvn.MVN.from_samples` | دالة |
| `جمر_مفن_MVN_مارجيناليز` | `gmr.mvn.MVN.marginalize` | دالة |
| `جمر_مفن_MVN_هل_ين_كونفيدينك_ريجيون` | `gmr.mvn.MVN.is_in_confidence_region` | دالة |
| `جمر_مفن_MVN_يستيمات_فروم_سيجما_بوينتس` | `gmr.mvn.MVN.estimate_from_sigma_points` | دالة |
| `جمر_مفن_بلوت_خطأ_يليبس` | `gmr.mvn.plot_error_ellipse` | دالة |
| `جمر_مفن_ريجريسيون_كويفيسينتس` | `gmr.mvn.regression_coefficients` | دالة |
| `جمر_مفن_شرط` | `gmr.mvn.condition` | دالة |
| `جمر_مفن_ينفيرت_ينديسيس` | `gmr.mvn.invert_indices` | دالة |
| `جمر_وتيلس_تشيك_عشوائي_حالة` | `gmr.utils.check_random_state` | دالة |
