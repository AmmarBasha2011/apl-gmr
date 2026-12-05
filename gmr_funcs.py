"""مولّد تلقائياً — مكتبة gmr لـ APL.

مكتبة gmr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gmr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GMR_FUNCS = {
    "جمر_جم_GMM": "gmr.gmm.GMM",
    "جمر_جم_GMM_إلى_بروبابيليتي_دينسيتي": "gmr.gmm.GMM.to_probability_density",
    "جمر_جم_GMM_إلى_ريسبونسيبيليتيس": "gmr.gmm.GMM.to_responsibilities",
    "جمر_جم_GMM_إلى_مفن": "gmr.gmm.GMM.to_mvn",
    "جمر_جم_GMM_إلى_يليبسيس": "gmr.gmm.GMM.to_ellipses",
    "جمر_جم_GMM_ابلي_وراكل_ابروكسيماتينج_شرينكاج": "gmr.gmm.GMM.apply_oracle_approximating_shrinkage",
    "جمر_جم_GMM_بريديكت": "gmr.gmm.GMM.predict",
    "جمر_جم_GMM_شرط": "gmr.gmm.GMM.condition",
    "جمر_جم_GMM_عينة": "gmr.gmm.GMM.sample",
    "جمر_جم_GMM_عينة_كونفيدينك_ريجيون": "gmr.gmm.GMM.sample_confidence_region",
    "جمر_جم_GMM_فروم_سامبليس": "gmr.gmm.GMM.from_samples",
    "جمر_جم_GMM_هل_ين_كونفيدينك_ريجيون": "gmr.gmm.GMM.is_in_confidence_region",
    "جمر_جم_GMM_يكستراكت_مفن": "gmr.gmm.GMM.extract_mvn",
    "جمر_جم_بلوت_خطأ_يليبسيس": "gmr.gmm.plot_error_ellipses",
    "جمر_جم_كمينسبلوسبلوس_ينيتياليزاتيون": "gmr.gmm.kmeansplusplus_initialization",
    "جمر_جم_كوفاريانك_ينيتياليزاتيون": "gmr.gmm.covariance_initialization",
    "جمر_سكليرن_جاوسيان_ميكستور_ريجريسور": "gmr.sklearn.GaussianMixtureRegressor",
    "جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_بريديكت": "gmr.sklearn.GaussianMixtureRegressor.predict",
    "جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_ضبط_سكور_ريكويست": "gmr.sklearn.GaussianMixtureRegressor.set_score_request",
    "جمر_سكليرن_جاوسيان_ميكستور_ريجريسور_فيت": "gmr.sklearn.GaussianMixtureRegressor.fit",
    "جمر_مفن_MVN": "gmr.mvn.MVN",
    "جمر_مفن_MVN_إلى_بروبابيليتي_دينسيتي": "gmr.mvn.MVN.to_probability_density",
    "جمر_مفن_MVN_إلى_نورم_عامل_اند_يكسبونينتس": "gmr.mvn.MVN.to_norm_factor_and_exponents",
    "جمر_مفن_MVN_إلى_يليبس": "gmr.mvn.MVN.to_ellipse",
    "جمر_مفن_MVN_بريديكت": "gmr.mvn.MVN.predict",
    "جمر_مفن_MVN_سكواريد_ماهالانوبيس_ديستانك": "gmr.mvn.MVN.squared_mahalanobis_distance",
    "جمر_مفن_MVN_سيجما_بوينتس": "gmr.mvn.MVN.sigma_points",
    "جمر_مفن_MVN_شرط": "gmr.mvn.MVN.condition",
    "جمر_مفن_MVN_عينة": "gmr.mvn.MVN.sample",
    "جمر_مفن_MVN_عينة_كونفيدينك_ريجيون": "gmr.mvn.MVN.sample_confidence_region",
    "جمر_مفن_MVN_فروم_سامبليس": "gmr.mvn.MVN.from_samples",
    "جمر_مفن_MVN_مارجيناليز": "gmr.mvn.MVN.marginalize",
    "جمر_مفن_MVN_هل_ين_كونفيدينك_ريجيون": "gmr.mvn.MVN.is_in_confidence_region",
    "جمر_مفن_MVN_يستيمات_فروم_سيجما_بوينتس": "gmr.mvn.MVN.estimate_from_sigma_points",
    "جمر_مفن_بلوت_خطأ_يليبس": "gmr.mvn.plot_error_ellipse",
    "جمر_مفن_ريجريسيون_كويفيسينتس": "gmr.mvn.regression_coefficients",
    "جمر_مفن_شرط": "gmr.mvn.condition",
    "جمر_مفن_ينفيرت_ينديسيس": "gmr.mvn.invert_indices",
    "جمر_وتيلس_تشيك_عشوائي_حالة": "gmr.utils.check_random_state",
}

GMR_CONSTS = {
}

IMPORT_MODULES = ['gmr', 'gmr.gmm', 'gmr.mvn', 'gmr.sklearn', 'gmr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gmr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GMR_HELP = [
    "# gmr - مكتبة gmr للغة APL",
]

_GMR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gmr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GMR_CONSTS:
        return GMR_CONSTS[word]
    if word in GMR_FUNCS:
        return GMR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GMR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GMR_TOKEN.sub(_gmr_replace, text)
