from interface import Chuyen_xe
from ChuyenXeNoiThanh import ChuyenXeNoiThanh
from ChuyenXeNgoaiThanh import ChuyenXeNgoaiThanh

class QuanLiXe:
    def __init__(self):
        self.danh_sach_xe = []  # Danh sách chứa cả xe nội thành và xe ngoại thành

    def nhap_chuyen_xe_noi_thanh(self):
        so_lan_nhap = int(input("Nhập số lần nhập chuyến xe nội thành: "))
        for xe in range(so_lan_nhap):
             print("\n--- Nhập thông tin chuyến xe nội thành ---")
             maSoChuyen = input("Nhập mã số chuyến: ")
             hoTenTaiXe = input("Nhập họ tên tài xế: ")
             soXe = input("Nhập số xe: ")
             doanhThu = float(input("Nhập doanh thu: "))
             soKm = int(input("Nhập số km: "))
             soTuyen = input("Nhập số tuyến: ")
             xe = ChuyenXeNoiThanh(maSoChuyen, hoTenTaiXe, soXe, doanhThu, soKm, soTuyen)
             self.danh_sach_xe.append(xe)
        print("Đã thêm chuyến xe nội thành.")
       

    def nhap_chuyen_xe_ngoai_thanh(self):
        so_lan_nhap = int(input("Nhập số lần nhập chuyến xe ngoại thành: "))
        for _ in range(so_lan_nhap):   
           print("\n--- Nhập thông tin chuyến xe ngoại thành ---")
           maSoChuyen = input("Nhập mã số chuyến: ")
           hoTenTaiXe = input("Nhập họ tên tài xế: ")
           soXe = input("Nhập số xe: ")
           doanhThu = float(input("Nhập doanh thu: "))
           noiDen = input("Nhập nơi đến: ")
           soNgayDiDuoc = int(input("Nhập số ngày đi được: "))
           xe = ChuyenXeNgoaiThanh(maSoChuyen, hoTenTaiXe, soXe, doanhThu, noiDen, soNgayDiDuoc)
           self.danh_sach_xe.append(xe)
        print("Đã thêm chuyến xe ngoại thành.")
   
    def xuat_danh_sach_chuyen_xe_noi_thanh(self):
        print("\n--- Danh sách chuyến xe nội thành ---")
        for xe in self.danh_sach_xe:
            # Trong Python, isinstance() là một hàm dùng để kiểm tra xem một đối tượng có thuộc về một lớp cụ 
            # thể hoặc một nhóm lớp nào đó hay không.
            if isinstance(xe, ChuyenXeNoiThanh):
                print(xe)

    def xuat_danh_sach_chuyen_xe_ngoai_thanh(self):
        print("\n--- Danh sách chuyến xe ngoại thành ---")
        for xe in self.danh_sach_xe:
            if isinstance(xe, ChuyenXeNgoaiThanh):
                print(xe)

    def xuat_tat_ca_cac_xe(self):
        print("\n--- Danh sách tất cả chuyến xe ---")
        for xe in self.danh_sach_xe:
            print(xe)

    def tong_doanh_thu(self):
        doanh_thu_noi_thanh = sum(xe.doanhThu for xe in self.danh_sach_xe if isinstance(xe, ChuyenXeNoiThanh))
        doanh_thu_ngoai_thanh = sum(xe.doanhThu for xe in self.danh_sach_xe if isinstance(xe, ChuyenXeNgoaiThanh))
        print(f"Tổng doanh thu xe nội thành: {doanh_thu_noi_thanh}")
        print(f"Tổng doanh thu xe ngoại thành: {doanh_thu_ngoai_thanh}")
        print(f"Tổng doanh thu tất cả xe: {doanh_thu_noi_thanh + doanh_thu_ngoai_thanh}")

    def tim_kiem_tai_xe(self):
        hoTenTaiXe = input("Nhập tên tài xế cần tìm: ")
        print(f"\n--- Kết quả tìm kiếm tài xế {hoTenTaiXe} ---")
        found = False
        for xe in self.danh_sach_xe:
            if xe.hoTenTaiXe.lower() == hoTenTaiXe.lower():
                print(xe)
                found = True
        if not found:
            print("Không tìm thấy tài xế.")

    def tim_kiem_ma_so_chuyen_xe_ngoai_thanh(self):
        maSoChuyen = input("Nhập mã số chuyến xe ngoại thành cần tìm: ")
        print(f"\n--- Kết quả tìm kiếm chuyến xe ngoại thành có mã {maSoChuyen} ---")
        found = False
        for xe in self.danh_sach_xe:
            if isinstance(xe, ChuyenXeNgoaiThanh) and xe.maSoChuyen == maSoChuyen:
                print(xe)
                found = True
        if not found:
            print("Không tìm thấy chuyến xe ngoại thành có mã này.")

    def tim_doanh_thu_lon_nhat(self):
        if not self.danh_sach_xe:
            print("Chưa có dữ liệu về chuyến xe.")
            return

        max_xe = max(self.danh_sach_xe, key=lambda xe: xe.doanhThu)
        print("\n🔝 Chuyến xe có doanh thu cao nhất:")
        print(max_xe)

    def sap_xep(self):
        print("\n--- Sắp xếp danh sách xe ---")
        self.danh_sach_xe.sort(key=lambda xe: xe.hoTenTaiXe.lower(), reverse=True)
        print("🔹 Đã sắp xếp xe theo tên tài xế (giảm dần).")

    def menu(self):
        while True:
            print("\nQUẢN LÝ CHUYẾN XE")
            print("1. Nhập chuyến xe nội thành")
            print("2. Nhập chuyến xe ngoại thành")
            print("3. Xuất danh sách chuyến xe nội thành")
            print("4. Xuất danh sách chuyến xe ngoại thành")
            print("5. Xuất tất cả các xe")
            print("6. Tổng doanh thu của xe nội thành và ngoại thành")
            print("7. Tìm kiếm tài xế")
            print("8. Tìm kiếm mã số chuyến xe ngoại thành")
            print("9. Tìm chuyến xe có doanh thu lớn nhất")
            print("10. Sắp xếp xe theo tên tài xế")
            print("0. Thoát chương trình")

            try:
                lua_chon = int(input("Mời nhập lựa chọn: "))
                if lua_chon == 1:
                    self.nhap_chuyen_xe_noi_thanh()
                elif lua_chon == 2:
                    self.nhap_chuyen_xe_ngoai_thanh()
                elif lua_chon == 3:
                    self.xuat_danh_sach_chuyen_xe_noi_thanh()
                elif lua_chon == 4:
                    self.xuat_danh_sach_chuyen_xe_ngoai_thanh()
                elif lua_chon == 5:
                    self.xuat_tat_ca_cac_xe()
                elif lua_chon == 6:
                    self.tong_doanh_thu()
                elif lua_chon == 7:
                    self.tim_kiem_tai_xe()
                elif lua_chon == 8:
                    self.tim_kiem_ma_so_chuyen_xe_ngoai_thanh()
                elif lua_chon == 9:
                    self.tim_doanh_thu_lon_nhat()
                elif lua_chon == 10:
                    self.sap_xep()
                elif lua_chon == 0:
                    print("🔚 Thoát chương trình.")
                    break
                else:
                    print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")

if __name__ == "__main__":
    quan_ly_xe = QuanLiXe()
    quan_ly_xe.menu()