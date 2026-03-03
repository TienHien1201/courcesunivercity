# String

# Example 1
# s= """Chào các bạn
#                    có khỏe không """
# print(s)
# # Các thao tác với String
# s2= "Hello, world"
# print( len(s2))
# # Truy cập data bằng chỉ số
# print(s2[4])
# # Cắt chuỗi
# print(s2[0:4])
# print(s2[-3])
# Nối chuỗi +
# S2.lower(), S2.upper(), S2.split("Ký tự muốn cắt")

# # Example 2
# s="SV001;Nguyen Van A 12/10/1999"
# arr = s.split(";")
# for value in arr:
#     print(value)
# s1="_"
# print(s1.join(arr))

# # Thay thế chuỗi replace(old, new, count)
# s2 = "Công nghệ thông tin"
# s3 = s2.replace("Thông", "info")
# print(s3)
# s4 = "abc xyz info uio ryt abc"
# s5 = s4.replace("abc", "python", 1)
# print(s5)

# # Example 3
# s6="cntt vs web vs ltdd"
# s7 = s6.partition("vs")
# print(s7)
# # Chuỗi yếu hơn danh sách
# # Tập hợp có thể thay đổi và cho phép trùng lặp phần tử
# # Tạo danh sách
# list = [1,2,3,4,5,6,7,10]
# list1 = ["Java", "JavaScript", "python"]
# list2 = [1,"javaScript", True]
# #Thao tác với list: 
# # append: thêm vào cuối list
# list.append(7)
# print(list)
# # insert: Chèn phần tử tại vị trí
# list.insert(2,10)#Thêm số 10 vao vị trí sô 2
# print(list)
# # Remove(phần tử cần xóa)
# list.remove(4)#Xóa sô 4 trong list
# print(list)
# # Sort  
# list.sort()
# print(list)
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Exercises 64
# string = input("Mời bạn nhập chuỗi có dấu phải: ")
# s = string.split(",");
# newString = sorted(i.strip() for i in s)
# print (newString)
# print (",".join(newString))
# Exercises 65
# lines = []
# print("Nhập dòng vào, nhấn Enter kết thúc: ")
# while True:
#     dong = input()
#     if dong: 
#         lines.append(dong)
#     else:
#         break
# for line in lines:
#     print(line.upper())

# Exercises 66
# str = set(input("Nhập vào chuỗi cách nhau bởi khoảng trắng: ").split(" "))
# newStr = sorted(str)
# print(str)

# Exercises 67
result = []
str = input("Nhập vào chuỗi các số nhị phân có 4 chữ số và phân tách bởi dấu ,: ").split(",")

for i in str: 
        # Đổi nhị phân thành thập phân
        thap_phan = int(i,2)
        if (thap_phan % 5 == 0): 
          result.append(i)

if(len(result) <= 0): 
          print("Không có số nhị phân có 4 chữ số nào chia hết cho 5 !")      
print("Số nhiều chia 5: ", ",".join(result) )

