# Pyhon không có từ khóa interface như các ngôn ngữ(jav,c#), ta có thể
# tạo 1 giao diện bằng cách sử dụng lớp trừu tượng chứa toàn phương thức
# trừu tượng
from abc import ABC,abstractmethod
# ĐỊnh nghĩa interface
class Shape(ABC):
    @abstractmethod
    def tinh_cv(self):
        pass
    @abstractmethod
    def tinh_dt(self):
        pass
class Shape_1(Shape):
    @abstractmethod
    def tinh_abc(self):
        pass
# lớp con phải triển khai hết tất cả các phương thức
import math
class Rectange(Shape_1):
    def __init__(self,cd,cr):
        self.cd=cd
        self.cr=cr
    def tinh_cv(self):
        return (self.cd+self.cr)*2
    def tinh_dt(self):
        return self.cd*self.cr
    def tinh_abc(self):
        return self.cd+self.cr
class HinhTron(Shape_1):
    def __init__(self,bk):
        self.bk=bk
    def tinh_cv(self):
        return math.pi*2
    def tinh_dt(self):
        return math.pi*self.bk**2
    def tinh_abc(self):
        return self.bk*2
rect=Rectange(5,10)
print(rect.tinh_cv())
print(rect.tinh_dt())
print(rect.tinh_abc())
ht=HinhTron(6)
print(ht.tinh_cv())
print(ht.tinh_dt())
print(ht.tinh_abc())
# self.thuoctinh=>public
# self._thuoctinh=>protected
#self.__thuoctinh=>private
        