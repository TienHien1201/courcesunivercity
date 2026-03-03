# mô-đun sys
# Lấy danh sách tham số dòng lệnh (sys.argv)
# là 1 danh sách chứa các tham số được truyền vào khi chạy script pthon
# import sys
import sys
# print("Tên script",sys.argv[0])
# if len(sys.argv)>1:
#     print("Tham số",sys.argv[1:])
# thoát khỏi chương trình (sys.exit)
# print("Trước khi thoát")
# sys.exit()
# print("Dòng này không chạy sau khi thoát")
# đọc phiên python đang dùng
print(sys.version)
print(sys.version_info)
# đường dẫn tìm kiếm module sys.path
print(sys.path)
# kích thước của một đối tượng sys.getsizeof() trả về kích thước bộ nhớ 1 đối tượng
x=100
print(sys.getsizeof(x))
# kiểm tra hệ điều hành sys.platform
print(sys.platform)
# xuất dữ liệu ra lỗi (sys.stderr)
# hoặc đầu ra chuẩn sys.stout
sys.stdout.write("Đây là output thông thường\n")
sys.stderr.write("Đây là lỗi")