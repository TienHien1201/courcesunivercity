from interface import Chuyen_xe
class ChuyenXeNgoaiThanh(Chuyen_xe):
    # Trong ham tao lop con 
    def __init__(self, maSoChuyen, hoTenTaiXe, soXe, doanhThu, noiDen, soNgayDiDuoc):
        if  soNgayDiDuoc< 0: 
            raise ValueError("So ngay di duoc khong hop") 
        super().__init__(maSoChuyen, hoTenTaiXe, soXe, doanhThu)
        self.noiDen = noiDen
        self.soNgay = soNgayDiDuoc
    def input(self): 
        super().input_car()
        self.noiDen = input("Nhap noi den: ")
        self.soNgay = int(input("Nhap so ngay di duoc: "))
    def __str__(self):
        return super().__str__()+ f"Noi den: {self.noiDen}, So ngay di duoc: {self.soNgay}"