from bisect import bisect_left

from 住民税 import 住民税, 住民税の税額


def ふるさと納税上限額(x住民税: 住民税):
    """
    ふるさと納税で控除される寄付額の上限を算出する

    args:
        x住民税 (住民税): 住民税(住民税.納税者.ふるさと納税額 は無視される)
    """
    def ふるさと納税上限額_区分別(住民税の税額: 住民税の税額):
        """
        区分ごとのふるさと納税で控除される寄付額の上限を算出する
        """
        def kihu_to_koujo(kihu: int):
            """
            ふるさと納税額から特例控除額に変換する
            """
            x住民税.納税者.ふるさと納税額 = kihu
            return 住民税の税額.寄附金税額控除_ふるさと納税_特例控除額

        # 控除額の上限
        max_koujo = 住民税の税額.寄附金税額控除_ふるさと納税_特例控除額上限

        # 二分探索する幅
        kihu_l = 0
        kihu_r = 100_000
        koujo = kihu_to_koujo(kihu_r)

        while koujo!=max_koujo:
            kihu_l = kihu_r
            kihu_r = kihu_l * 2
            koujo = kihu_to_koujo(kihu_r)

        # 二分探索
        return bisect_left(range(kihu_l, kihu_r), max_koujo, key=kihu_to_koujo) + kihu_l

    try:
        ふるさと納税額_bak = x住民税.納税者.ふるさと納税額
        return min(map(ふるさと納税上限額_区分別, x住民税.住民税の税額一覧))
    finally:
        # 変更した納税者を元の値に戻す
        x住民税.納税者.ふるさと納税額 = ふるさと納税額_bak
