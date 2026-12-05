"""مولّد تلقائياً — مكتبة ropwr لـ APL.

مكتبة ropwr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ropwr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROPWR_FUNCS = {
    "روبور_أساس_روبوست_PW_ريجريسيون": "ropwr.base.RobustPWRegression",
    "روبور_أساس_روبوست_PW_ريجريسيون_بريديكت": "ropwr.base.RobustPWRegression.predict",
    "روبور_أساس_روبوست_PW_ريجريسيون_ضبط_بريديكت_ريكويست": "ropwr.base.RobustPWRegression.set_predict_request",
    "روبور_أساس_روبوست_PW_ريجريسيون_ضبط_فيت_ريكويست": "ropwr.base.RobustPWRegression.set_fit_request",
    "روبور_أساس_روبوست_PW_ريجريسيون_فيت": "ropwr.base.RobustPWRegression.fit",
    "روبور_أساس_روبوست_PW_ريجريسيون_فيت_بريديكت": "ropwr.base.RobustPWRegression.fit_predict",
    "روبور_ديريكت_لسق_ديريكت": "ropwr.direct.lsq_direct",
    "روبور_ديريكت_لسق_ديريكت_سيباراتيد": "ropwr.direct.lsq_direct_separated",
    "روبور_كفكس_بروبليم_معلومات": "ropwr.cvx.problem_info",
    "روبور_كفكس_سوكب_سوكب": "ropwr.cvx_socp.socp",
    "روبور_كفكس_سوكب_سوكب_سيباراتيد": "ropwr.cvx_socp.socp_separated",
    "روبور_كفكس_قب_قب": "ropwr.cvx_qp.qp",
    "روبور_كفكس_قب_قب_سيباراتيد": "ropwr.cvx_qp.qp_separated",
    "روبور_كفكس_كومبوت_تشانج_بوينت": "ropwr.cvx.compute_change_point",
    "روبور_كفكس_مونوتونيك_تريند_كونسترينتس": "ropwr.cvx.monotonic_trend_constraints",
    "روبور_ماتريسيس_سوبماتريكس_A": "ropwr.matrices.submatrix_A",
    "روبور_ماتريسيس_سوبماتريكس_A_D": "ropwr.matrices.submatrix_A_D",
    "روبور_ماتريسيس_سوبماتريكس_D": "ropwr.matrices.submatrix_D",
    "روبور_ماتريسيس_ماتريكس_A": "ropwr.matrices.matrix_A",
    "روبور_ماتريسيس_ماتريكس_A_D": "ropwr.matrices.matrix_A_D",
    "روبور_ماتريسيس_ماتريكس_A_H": "ropwr.matrices.matrix_A_H",
    "روبور_ماتريسيس_ماتريكس_D": "ropwr.matrices.matrix_D",
    "روبور_ماتريسيس_ماتريكس_H": "ropwr.matrices.matrix_H",
    "روبور_ماتريسيس_ماتريكس_S": "ropwr.matrices.matrix_S",
}

ROPWR_CONSTS = {
}

IMPORT_MODULES = ['ropwr', 'ropwr.base', 'ropwr.cvx', 'ropwr.cvx_qp', 'ropwr.cvx_socp', 'ropwr.direct', 'ropwr.matrices']
IMPORT_CHECK = r"(?<![\w.])(?:ropwr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROPWR_HELP = [
    "# ropwr - مكتبة ropwr للغة APL",
]

_ROPWR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ropwr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROPWR_CONSTS:
        return ROPWR_CONSTS[word]
    if word in ROPWR_FUNCS:
        return ROPWR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROPWR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROPWR_TOKEN.sub(_ropwr_replace, text)
