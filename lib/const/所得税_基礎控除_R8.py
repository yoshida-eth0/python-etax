"""
定数定義 所得税 基礎控除
"""
import sys

from meta.所得税 import I所得税_基礎控除
from utils import get_range_dict_value


class 所得税_基礎控除_R8(I所得税_基礎控除):
    """
    所得税 基礎控除 令和8〜令和9年分の定義

    参考:
        令和８年度税制改正による所得税の基礎控除の引上げ等について｜国税庁
        https://www.nta.go.jp/users/gensen/2026kiso/index.htm

        源泉所得税の改正のあらまし 令和８年４月
        https://www.nta.go.jp/publication/pamph/gensen/2026kaisei.pdf
        ref/源泉所得税の改正のあらまし_R8.pdf
    """
    __所得税_基礎控除の定義: dict[range,int] = {
        # 489万円以下
        range(-sys.maxsize,   4_890_001): 1_040_000,
        # 489万円超655万円以下
        range(   4_890_001,   6_550_001): 670_000,
        # 655万円超2,350万円以下
        range(   6_550_001,  23_500_001): 620_000,
        # 2,350万円超2,400万円以下
        range(  23_500_001,  24_000_001): 480_000,
        # 2,400万円超2,450万円以下
        range(  24_000_001,  24_500_001): 320_000,
        # 2,450万円超2,500万円以下
        range(  24_500_001,  25_000_001): 160_000,
        # 2,500万円超
        range(  25_000_001, sys.maxsize): 0,
    }

    def 所得税_基礎控除(self, 所得金額等_合計: int) -> int:
        return get_range_dict_value(self.__所得税_基礎控除の定義, 所得金額等_合計)
