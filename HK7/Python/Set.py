# Set là tập hợp
arr0 = [1,3,6,78,35,55]
arr1 = [12,24,35,24,88,120,155]
newarr = arr0.intersection(arr1)
print(newarr)
# Lamda là 1 hàm ẩn danh, hàm ko có tên
# Hàm bắt đầu là def
# Thường sd cho các hàm đơn giản
# Cú pháp -> lamda argument: exprsession'
# Arguments: danh sách các tham số
# Exeprsession: là biu thức tính toán và trả về giá trị củ trên 
# Đắc điểm: - Không có tên
            # - ngắn gọn: chỉ viết trên 1 dòng
            # - TỰ  động trả về 1 giá trị k cần phải dùng phải dùng return
            # - Chỉ dùng trên biểu thức 1 dòng
# Lamda thường dùng map, filter, map, sort. Nhưng không thể tái sử dụng khi dùng lamda,  muốn tái sd thì phải dùng hàm
i=5
x = lambda i: i**2
print(x(i)) # 25

tong = lambda a,b : a+ b
print(tong(2,3))
# Exercise 76
