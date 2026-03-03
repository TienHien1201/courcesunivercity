# from và import là 2 từ khóa được sử dụng để nhập các mô-đun và chức năng từ các mô đun
#  khác vào chương 
# import module_name
import math
# nếu mô-đun có nhiều phần tử, cần gọi từng phần tử
# module_name.function_name()
# hoặc module_name.variable_name
print(math.sqrt(25))
print(math.pi)
# from...import...
# from module_name import element_name
#  chỉ nhập một hoặc một số phần tử cụ thể từ mô-đun
# không cần gọi mô-đun khi sử dụng phần tử đó
from math import sqrt,pi
print(sqrt(25))
# from...import *
# from module_name import*
# nhập tất cả các phần tử trong mô-đun, nhưng có thể gây nhầm lẫn và làm
# xung đột tên biến
# các này không nên dùng trong các dự án lớn
# Đổi tên mô_đun hoặc phần tử (as)
# import module_name as alias
# from module_name import element_name as alias
# sử dụng as để đặt bí danh cho mô-đun hoặc phần tử, giúp mã ngắn gọn
import math as m
print(m.sqrt(25))
from math import sqrt as s
print(s(25))
