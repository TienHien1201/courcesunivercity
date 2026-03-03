# Tuple dạng cấu trúc dữ liệu không thể thây đổi sau khi đc lưu trữ nhóm giá trị. Tuple tuong tự như list nhưng có 1 , tạo tuple: dùng dấu () or không dùng ngoặc 
tuple = (1,2,3)
tuple = ('a','b','c')
tuple = (1,'python',[3,4,5])
# Tuple rỗng
tuple =1,2,3,4,5
# Lưu ý: tuple chỉ có 1 ppt thì có ngoặc và dấu , 
tuple = (1,)
# Tuple ở dạg list thì có thể thay đổi giá trị
# Tính chất: ko thể thay đổi giá trị của tuple khi đa đc tạo ra
# có thể lồng tuple vào nhau

# Lỗi vì k thay đổi đc giá trị
tuple[2] = 30
print(tuple)
tuple = ((1,2),(3,4),(5,6))
print(tuple([1][1]))

# Các phương thức của tuple là count() và index(): trả về chỉ số đầu tiên trong tuple