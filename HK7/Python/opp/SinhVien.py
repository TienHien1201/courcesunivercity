class SinhVien: 
    def __init__(self, ten="A", mssv= 0, diemlt=0.0, diemth=0.0):
        self.ten = ten
        self.mssv = mssv
        self.diemlt = diemlt
        self.diemth = diemth
    def get_ten(self): 
        return self.ten
    def get_mssv(self): 
        return self.mssv
    def get_diemlt(self):
        return self.diemlt
    def get_diemth(self):
        return self.diemth
    def set_mssv(self, x):
        self.mssv = x
    def set_ten(self, x):
        self.ten = x
    def set_diemlt(self, x): 
        self.diemlt = x
    def set_diemth(self, x):
        self.diemth = x
    def tinh_diem_trung_binh(self): 
        # return (self.set_diemlt()+ self.set_diemlt())/ 2
        return (self.get_diemlt() + self.get_diemth()) / 2
    def to_string(self):
        return (f"Tên: {self.get_ten()} | MSSV: {self.get_mssv()} |"
                f"DiemLt{self.get_diemlt()} | DiemTh {self.get_diemth():.2f} | "
                f"DiemTB: {self.tinh_diem_trung_binh():.2f}"  )
def main(): 
        sv1 = SinhVien("Nguyen Van A", 1, 8, 9.7)
        print(sv1.to_string())  
        sv2 = SinhVien("", 0, 0, 0)
        sv2.set_mssv(input("Nhap vao ma so sinh vien: "))
        sv2.set_ten(input("Nhap vao ten sinh vien: "))
        sv2.set_diemlt(float(input("Nhap diem ly thuyet: ")))
        sv2.set_diemth(float(input("Nhap diem thi thuc hanh: ")))
        print(sv2.to_string)
if __name__ == "__main__":
        main()
