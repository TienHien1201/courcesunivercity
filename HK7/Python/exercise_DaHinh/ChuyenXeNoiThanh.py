from interface import Chuyen_xe
class ChuyenXeNoiThanh(Chuyen_xe):
    # Trong ham tao lop con 
    def __init__(self, maSoChuyen, hoTenTaiXe, soXe, doanhThu, soKm, soTuyen):
        super().__init__(maSoChuyen, hoTenTaiXe, soXe, doanhThu)
        if soKm < 0: 
            raise ValueError("So km khong hop le")
        self.soKm = soKm
        self.soTuyen = soTuyen
    # Phuong thuc nhap tu lop con va ke thua tu lop cha
    def input(self): 
        super().input_car()
        self.soKm = int(input("Nhap so km: "))
        self.soTuyen = input("Nhap so tuyen: ")
    def __str__(self):
        super().__str__()+ f"So km: {self.soKm}, So tuyen: {self.soTuyen}"