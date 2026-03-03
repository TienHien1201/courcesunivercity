# Lớp trừu tượng là 1 lớp không thể tạo đối tượng từ nó, mà chỉ được làm khuôn mẫu
#  cho các lớp con kế thừa. Lớp này có thể chứa các phương thức trừu tượng, nhưng 
# phương thức chỉ được khai báo mà chưa có nội dung
# Trong python để định nghĩa một lớp là trừu tượng, ta sử dụng module abc kế thừa từ ABC
# Sử dụng @abstractmethod để đánh dấu phương thức trừu tượng
from abc import ABC, abstractmethod
class Animal:
    @abstractmethod
    def make_sound(self):
        pass
class Dog(Animal):
    def make_sound(self):
        return "woof"
class Cat(Animal):
    def make_sound(self):
        return "Meow"
# a=Animal()#sai
dog=Dog()
cat=Cat()
print(dog.make_sound())
print(cat.make_sound())
# Đặc điểm của lớp trừu tượng.
#- Lớp trừu tượng có thể chứa cả phương thức có triển khai và pt trừu tượng
#- Bất kỳ lớp con nào kế thừa lớp trừu tượng đều phải thực hiện (override) tất
# cả các phương thức trừu tượng của lớp cha
# Lớp trừu tượng hoàn toàn có thể kế thừa từ một lớp từu trượng. Khi một lớp
# trừu tượng kế thừa từ một lớp trừu trượng khác có thể:
# - Giữ nguyên phương thức trừu tượng từ lớp cha( bắt buộc lớp con triển khai)
# - Cung cấp triển khai cho một số pt trừu tượng của lớp con nhưng có thể định nghĩa
# thêm pt trừu tượng
