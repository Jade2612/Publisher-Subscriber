from common import chay

dem = {}


def xu_ly(tin):
    mon = tin["ma_mon"]
    dem[mon] = dem.get(mon, 0) + 1
    print(f"Thống kê: SV {tin['ma_sv']} vừa đăng ký {mon}. Tổng đăng ký {mon}: {dem[mon]}")


chay("thong_ke", xu_ly)