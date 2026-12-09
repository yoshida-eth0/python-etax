"""
定数定義 給与所得控除
"""
import sys

from meta.給与所得控除 import I給与所得控除, 給与所得控除後の金額Protocol
from utils import get_range_dict_value, intfloor


class 給与所得控除_R7(I給与所得控除):
    """
    給与所得控除 令和7年分以降の定義

    参考:
        令和７年度税制改正による所得税の基礎控除の見直し等について｜国税庁
        https://www.nta.go.jp/users/gensen/2025kiso/index.htm

        令和７年度税制改正による所得税の基礎控除の見直し等について（源泉所得税関係）
        https://www.nta.go.jp/publication/pamph/gensen/0025004-025.pdf
        ref/所得税の基礎控除の見直し等について（源泉所得税関係）_R7.pdf

        令和７年分の年末調整等のための給与所得控除後の給与等の金額の表
        https://www.nta.go.jp/publication/pamph/gensen/nencho2025/pdf/114.pdf
    """
    __給与所得控除の定義: dict[range,給与所得控除後の金額Protocol] = {
        # ～650,999円
        range(-sys.maxsize,     651_000): lambda a: 0,
        # 651,000円～1,899,999円
        range(     651_000,   1_900_000): lambda a: a - 650_000,
        # 1,900,000円～3,599,999円
        range(   1_900_000,   3_600_000): lambda a: round(intfloor(a/4, 3) * 2.8 - 80_000),
        # 3,600,000円～6,599,999円
        range(   3_600_000,   6_600_000): lambda a: round(intfloor(a/4, 3) * 3.2 - 440_000),
        # 6,600,000円～8,499,999円
        range(   6_600_000,   8_500_000): lambda a: round(a * 0.9 - 1_100_000),
        # 8,500,000円～
        range(   8_500_000, sys.maxsize): lambda a: a - 1_950_000,
    }

    def 給与所得控除後の金額の式(self, 給与等の収入金額: int) -> 給与所得控除後の金額Protocol:
        return get_range_dict_value(self.__給与所得控除の定義, 給与等の収入金額)

