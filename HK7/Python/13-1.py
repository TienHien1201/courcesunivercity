# Bểu thức chính quy trong python đc sd dể tìm kiếm xứ lí mẫu kiểm tra chuỗi
import re
# Hàm chính trong python
# re.match()# kiểm tra chuỗi có xh ở đẫu chuỗi hay không
# chuoi = input()
# Tạo ra mẫu(pattern)

# parrtern = r'Hello'
# ketqua = re.match(parrtern, chuoi)
# if ketqua:
#     print("Có tìm thấy",ketqua.group())
# else:
#     print("Khong tim thay")

# # re.search Tìm kiếm mẫu trong chuỗi trả về kq đầu tiên tìm thấy
# parrtern = r'\d'
# ketqua = re.search(parrtern, chuoi)
# if ketqua:
#     print("Có tìm thấy",ketqua.start())
# else:
#     print("Khong tim thay")

#     # re.findall() trả về danh sách tất cả các kq khớp
# parrtern = r'\d'
# ketqua = re.findall(parrtern, chuoi)
# print(ketqua);

# # re.sub() thay thế chuỗi tìm thấy bằng chuỗi mới
# parrtern = r"love"#laf mẫu thì phải để r
# thaythe  = "yêu"
# ketqua = re.sub(parrtern, thaythe, chuoi)
# print(ketqua)

# # re.split() tách chuỗi theo mẫu, trả về danh sách các chuỗi
# parttern = r"[,;]"
# ketqua = re.split(parttern, chuoi)
# print(ketqua)

# Exercise 1: kiểm tra chuỗi có phải à email hay không
# chuoi = input()
# parttern = r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-z]{2,3}"#dấu + là phải cho các ký tự xh ít nhất trên 1 lần
# ketqua = re.match(parttern, chuoi)
# if ketqua:
#     print("Đây là email")
# else: 
#     print("Không phải email")
# Exercise 2: kiểm tra số điện thoại có hợp lệ hay không bắt đầu -> 09, 03, 08, +84
# chuoi = input()
# parttern = r"^(09|03|08|\+84)\d{8}$"#^ dùng để khớp với đầu chuỗi.Dấu $ đánh dấu kết thúc chuỗi
# ketqua = re.match(parttern, chuoi)
# if ketqua:
#     print("Số điện thoại hợp lệ")
# else: 
#     print("Số điện thoại không hợp lệ")

# Exercise 3: kiểm tra đầu vào nhập có phải là biến số xe hay không -> 59-DB 124.56
# chuoi = input("Nhập vào biển số xe ")
# pattern = r"^[1-9][0-9]-[A-Z][A-Z0-9]\s[0-9]{3}\.[0-9]{2}$"
# ketqua = re.match(pattern, chuoi)
# if ketqua:
#     print("Đầu vào nhập là biến số xe")
# else:
#     print("Đầu vào nhập không phải là biến số xe")
# # Exercise 4: kiểm tra đầu vào có phải là ngày tháng năm hay không -> 12/12/2020 
# chuoi = input("Nhập vào ngày tháng năm: ")
# pattern = r"^(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/[0-9]{4}$"#|[12] là ký tự 1 hoặc 2 chứ k phải số 12
# ketqua = re.match(pattern, chuoi)
# if ketqua:
#     print("Đầu vào nhập là ngày tháng năm")
# else:
#     print("Đầu vào nhập không phải là ngày tháng năm")

#     # Exercises 77
# list = {key:key**2 for key in range(1, 21)}
# print(list)

# Exercises 83
# list = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# print("Nửa đầu:", list[:len(list)//2])
# print("Nửa cuối:", list[len(list)//2:])

# Exercises 84
# tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# tupleResult = tuple(i for i in tuple if i %2 ==0)
# print(tupleResult)

# Exercises 85
# list1 = []
# while True:
#     try:
#         so = int(input())
#         if so: 
#             list1.append(so)
        
#     except: 
#         print("Phải nhập số")
#         break
# result = list(filter(lambda x: x % 2 == 0, list1)) 
# print(result)

# Map là 1 hàm tích hợp sẳn dc sd trên hàm cho từng  phần tử của list, i interable(list, tuple, set...) trả về là 1 interable lưu ý nn chuyển về dạnh list, map(fnc, interable..) -> hàm mà bạn muốn áp dụng lên từng phần tử ...................interable. Map không làm thây đổi dữ liệu gốc mà trả về 1 iterable
# Exercises 86
list1 = []
while True:
    try:
        so = int(input())
        if so: 
            list1.append(so)
        
    except: 
        print("Phải nhập số")
        break
result = list(map(lambda x: x**2, list1)) 
print(result)

def tinh(x): 
    return x**2
result = list(map(tinh, list1))
print(result)
# Map và for: map dễ đọc hơn khi áp dụng các thao tác thao tác lặp trên dữ liệu, tuy nhiên các thao tác phức tạp thì for dễ đọc hơn

