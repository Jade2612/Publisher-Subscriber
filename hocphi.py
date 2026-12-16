import json, os, sys
from common import chay

DON_GIA = 500_000
FILE = "hocphi_data.json"
LOI5 = "loi5" in sys.argv

if LOI5:
    data = {"da_xu_ly": [], "tong": {}}
else:
    data = json.load(open(FILE)) if os.path.exists(FILE) else {"da_xu_ly": [], "tong": {}}


def xu_ly(tin):
    sv = tin["ma_sv"]
    if not LOI5 and tin["id"] in data["da_xu_ly"]:
        print("Tin trùng, bỏ qua:", tin["id"])
        return
    data["tong"][sv] = data["tong"].get(sv, 0) + tin["tin_chi"] * DON_GIA
    data["da_xu_ly"].append(tin["id"])
    if not LOI5:
        json.dump(data, open(FILE, "w"))
    print(f"Tổng học phí của {sv}: {data['tong'][sv]:,} đ")


chay("hoc_phi", xu_ly)