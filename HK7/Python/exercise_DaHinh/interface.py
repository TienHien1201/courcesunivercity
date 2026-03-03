# Đa hih la 1 phuong thuc cos ther co nhieu hanh vi hoac cach the hien khac
# Trong py da hinh co the thuc hien qua viec ghi de phuong thuc (overriding)
# Lop con co the dinh nghia lai phuong thuc cua lop cha de co hanh vi rieng
# class Animal:
#     def tieng_keu(self):
#       return "sound"
# class Dog(Animal):
#     def tieng_keu(self):
#       return "Woof woof"
# class Cat(Animal):
#     def tieng_keu(self):
#       return "Meow Meow"
# animal = [Dog(), Cat()]
# for a in animal:
#     print(a.tieng_keu())

# 2.Da hinh voi phuong thuc chung
# Khong yeu cau cac lop con phai ke thua cung 1 lop cha de sd da hinh, chi chi cac lop co cung ten phuong thuc va goi theo cung 1 cach
# class Car: 
#    def di_chuyen(self):
#       return "Xe chay"
# class BMW:
#    def di_chuyen(self):
#       return "BMW"
# class Toyota:
#     def di_chuyen(self):
#         return "Toyota"
# xe = [Car() ,BMW(), Toyota()]
# for x in xe:
#     print(x.di_chuyen())

# Excercise: 
import re 
class Chuyen_xe: 
   def __init__(self, ma_so_chuyen, ho_ten_tai_xe, so_xe, doanh_thu):
    @staticmethod
    def check(ma_so_chuyen, so_xe, doanh_thu):
      return so_xe > 0 and doanh_thu > 0 and bool( re.match("^[A-Z]{2}\d{3}$", ma_so_chuyen))
    if not self.check(ma_so_chuyen, so_xe, doanh_thu):
      raise ValueError("Du lieu khong hop le")
  
    def input_car(self): 
        self.ma_so_chuyen = input("Nhap ma so chuyen: ")
        self.so_xe = int(input("Nhap so xe: "))
        self.doanh_thu = float(input("Nhap doanh thu: "))

# Phuong thuc nay tra ve cac doi tuong co kieu string
    def __str__(self):
       return f"Ma so chuyen: {self.ma_so_chuyen}, Ho ten tai xe: {self.ho_ten_tai_xe}, So xe: {self.so_xe}, Doanh thu: {self.doanh_thu}"

