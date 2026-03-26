# ===== BÀI 1 =====
print("hello")
class HangHoa:
    def __init__(self, ma, ten, nsx):
        self.ma = ma
        self.ten = ten
        self.nsx = nsx

    def hien_thi(self):
        print(self.ma, self.ten, self.nsx)


class HangDienMay(HangHoa):
    def __init__(self, ma, ten, nsx, thoi_gian_bh, dien_ap, cong_suat):
        super().__init__(ma, ten, nsx)
        self.thoi_gian_bh = thoi_gian_bh
        self.dien_ap = dien_ap
        self.cong_suat = cong_suat

    def hien_thi(self):
        super().hien_thi()
        print(self.thoi_gian_bh, self.dien_ap, self.cong_suat)


class HangSanhSu(HangHoa):
    def __init__(self, ma, ten, nsx, chat_lieu):
        super().__init__(ma, ten, nsx)
        self.chat_lieu = chat_lieu

    def hien_thi(self):
        super().hien_thi()
        print(self.chat_lieu)


class HangThucPham(HangHoa):
    def __init__(self, ma, ten, nsx, ngay_sx, ngay_het_han):
        super().__init__(ma, ten, nsx)
        self.ngay_sx = ngay_sx
        self.ngay_het_han = ngay_het_han

    def hien_thi(self):
        super().hien_thi()
        print(self.ngay_sx, self.ngay_het_han)


# Test bài 1
print("=== TEST BÀI 1 ===")
a = HangDienMay("DM01", "Tivi", "Sony", 24, 220, 500)
b = HangSanhSu("SS01", "Bát", "Bát Tràng", "Sứ")
c = HangThucPham("TP01", "Sữa", "Vinamilk", "01-01", "01-06")

a.hien_thi()
b.hien_thi()
c.hien_thi()
 
# ===== BÀI 2 =====

class NhanVien:
    def __init__(self, ma, ten, tuoi, gioi_tinh, dia_chi):
        self.ma = ma
        self.ten = ten
        self.tuoi = tuoi
        self.gioi_tinh = gioi_tinh
        self.dia_chi = dia_chi

    def hien_thi(self):
        print(self.ma, self.ten, self.tuoi, self.gioi_tinh, self.dia_chi)


class CongTacVien(NhanVien):
    def __init__(self, ma, ten, tuoi, gioi_tinh, dia_chi, thoi_han, phu_cap):
        super().__init__(ma, ten, tuoi, gioi_tinh, dia_chi)
        self.thoi_han = thoi_han
        self.phu_cap = phu_cap


class NhanVienChinhThuc(NhanVien):
    def __init__(self, ma, ten, tuoi, gioi_tinh, dia_chi, luong):
        super().__init__(ma, ten, tuoi, gioi_tinh, dia_chi)
        self.luong = luong


class TruongPhong(NhanVienChinhThuc):
    def __init__(self, ma, ten, tuoi, gioi_tinh, dia_chi, luong, ngay_bo_nhiem, phu_cap):
        super().__init__(ma, ten, tuoi, gioi_tinh, dia_chi, luong)
        self.ngay_bo_nhiem = ngay_bo_nhiem
        self.phu_cap = phu_cap


# Test bài 2
print("\n=== TEST BÀI 2 ===")
nv = TruongPhong("01", "An", 30, "Nam", "HN", 1000, "01-01", 500)
nv.hien_thi()

# ===== BÀI 3 =====

class CanBo:
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi):
        self.ten = ten
        self.tuoi = tuoi
        self.gioi_tinh = gioi_tinh
        self.dia_chi = dia_chi

    def hien_thi(self):
        print(self.ten, self.tuoi, self.gioi_tinh, self.dia_chi)


class CongNhan(CanBo):
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi, bac):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)
        self.bac = bac


class KySu(CanBo):
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi, nganh):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)
        self.nganh = nganh


class NhanVien(CanBo):
    def __init__(self, ten, tuoi, gioi_tinh, dia_chi, cong_viec):
        super().__init__(ten, tuoi, gioi_tinh, dia_chi)
        self.cong_viec = cong_viec


class QLCB:
    def __init__(self):
        self.ds = []

    def them(self, cb):
        self.ds.append(cb)

    def tim(self, ten):
        for cb in self.ds:
            if cb.ten == ten:
                cb.hien_thi()

    def hien_thi(self):
        for cb in self.ds:
            cb.hien_thi()


# Test bài 3
print("\n=== TEST BÀI 3 ===")
ql = QLCB()
ql.them(CongNhan("Bình", 25, "Nam", "HN", 5))
ql.them(KySu("Lan", 28, "Nữ", "HCM", "CNTT"))

ql.hien_thi()

print("Tìm:")
ql.tim("Lan")