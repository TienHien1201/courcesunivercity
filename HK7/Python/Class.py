# Lớp (class): Lớp là một khuôn mẫu(template) để tạo ra các đối tượng.
# Các thuộc tính(attributes) và phương thức(method)
# Cú pháp kháo báo một lớp trong python:
# Class TenLop:
#   constructor
#   def __init__(self,thamSo1,thamSo2):
#       self.thuocTinh1 = thamSo1
#       self.thuocTinh2 = thamSo2
#   Phương thức
#   def hien_thi(self):
#       thực thi phương thức
# Sự thể hiện của 1 class chính là đối tượng. Nó được tạo ra từ lớp và có các thuộc tính cũng như phương thức
# Ví dụ tạo ra lớp người
class Nguoi:

    # Hàm tạo có đối số
    def __init__(self,ten,tuoi):
        self.ten = ten
        self.tuoi = tuoi
    # phuong thuc
    def in_fo(self):
        print(f'Tôi tên là: {self.ten}, tuổi: {self.tuoi}')

# Tạo ra đối tượng cú pháp: tenDoiTuong = TenLop() => Gọi đến hàm tạo không có đối số 
# tenDoiTuong = TenLop(giaTri1,giaTri2,...) => Gọi đến hàm tạo có đối số
# Hàm tạo được gọi khi nó tạo ra đối tượng
nguoi1 = Nguoi('An', 34)
# Gọi phương thức cú pháp: tenDoiTuong.tenPhuongThuc(thamSo (nếu có))
nguoi1.in_fo()

#####################################33
# Các hàm tạo trong python 
# Hàm tạo là 1 phương thức đặc biệt ở trong một lớp, nhiệm vụ là khởi tạo các đối 
# tượng khi chúng ta được tạo ra từ lớp. Giúp gán giá trị bán đầu cho các thuộc tính của đối tượng
# 1. Hàm tạo mặc định, nghĩa là nếu như không tạo ra hàm tạo thì python nó sẽ tự động tạo ra 1 hàm tạo mặc định không có tham số
#Cú pháp: def_init_(self): 
#          pass
#   def __init__(self):
#         self.thuoctinh1 = giatri1
#         self.thuoctinh2 = giatri2  
# Ví dụ 
class DongVat:
    def tiengKeu(self):
        print("Các con vật kêu")

# Tạo ra đối tượng 
dv = DongVat() # Gọi đến hàm tạo không có đối số hoặc
dv.tiengKeu()

################
class LoaiMeo():
    # Hàm tạo không cso đối số
    def __init__(self):
        self.tendv="Meo trang"
        self.soThang = "3 thang"

    def gioiThieuMeo(self):
        print(f'Mèo {self.tendv} - so Thang {self.soThang}')

meo = LoaiMeo() # Gọi đến hàm tạo không có đối số 
meo.gioiThieuMeo()
# 2- Ham tao __new__()
# Duoc goi truoc __init__().No kiem soat qa trinh tao 1 doi tuong
class TenA: 
    def __new__(cls):
        print("Hien thi ham new truoc init")
        isinstance = super().__new__(cls)
        return isinstance
    def __init__(self):
        print("Ham tao chay sau")
a = TenA()

# 3 - Ham tao sao chep: trong python ko co ham tao sao chep nhu c++, nhunng co
# the tao 1 ham de sao chep doi tuong
# Cu phap: @classmethod
#          def tenpt(cls,tendoituong): 
#               return cls(tendoituong.thuoctinh...)
class SinhVien: 
    def __init__(self, ten, mssv):
        self.ten = ten
        self.mssv = mssv

    def hien_thi(self):
        ptint(f"Sinh vien: {self.ten} - mssv: {self.mssv}")
# Tu tao ham tao sao chep doi tuong
@classmethod
def copy_doituong(cls, obj):
    return cls(obj.ten,obj.mssv)
# Tao doi tuong 
sv = SinhVien("Anh", 123)
sv.hien_thi()
# Tao ra doi tuong sao chep
sv1 = SinhVien.copy_doituong(sv)
sv1.hien_thi()
# seft: la 1 tham so dac biet dai dien cho chinh doi tuong hien tai.
# No dc su dung de truy cap vao thuoc tinh va pt
# Khi dc dinh nghia mot pt trong class, python yeu cau phai truyen it nhat mot tham so vao
# (do do thuong dat ten la seft)
# Bat buoc phai co seft
# Co the thay the seft bang ten khac nhung k nen

# Vi du dat def la 1 ten khac
class TenB: 
    def __init__(obj):
        pass
    def thong_tin(obj): 
        print("TenB")
b = TenB()
b.thong_tin()
# Khi khong co thuoc tinh hay phuong thuc nao can truy cap den doi tuong thi bo self
# vi du ham static(@staticmethods) vi khong truy cap thuoc tinh cua pt
class TenLopAB: 
    @staticmethod
    def tinhtoan(x):
        return x**x
print(TenLopAB.tinhtoan(6))