from common import chay

lich = {}


def xu_ly(tin):
    sv = tin["ma_sv"]
    lich.setdefault(sv, []).append(tin["ma_mon"])
    print(f"Thời khóa biểu của {sv}: {lich[sv]}")


chay("tkb", xu_ly)
