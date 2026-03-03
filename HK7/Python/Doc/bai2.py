# mô-đun random trong python
# tạo ra các số ngẫu nhiên, chọn phần tử ngẫu nhiên từ danh sách và thực hiện các thao tác liên quan đến xác suất
# import random
# muốn tạo ngẫu nhiên trong khoảng [0.0,1.0]
# random.random()
import random
print(random.random())
# sinh số thực trong khoảng [a,b]
# random.uniform(a,b)
print(random.uniform(1,10))
# sinh ra số nguyên trong khoảng[a,b]
# random.randint(1,10)
print(random.randint(1,10))
# sinh ra số nguyên ngẫu nhiên với bước nhảy
# random.randrange(start,end,step)
print(random.randrange(1,10,2))
# chọn phần tử ngẫu nhiên từ danh sách
# random.choice(sequence)
danhsach=['táo','cam','bưởi','dâu','mận']
print(random.choice(danhsach))
# chọn nhiều phần tử không trùng nhau
# random.sample(sequence,k)
# k số phần tử cần lấy ra mà không bị trùng
number=[1,2,3,4,5,6]
print(random.sample(number,4))
# chọn nhiều phần tử trùng nhau
# random.choices(sequence,k)
so=[1,2,3,4,5,6]
print(random.choices(so,k=3))
# trộn ngẫu nhiên danh sách
# random.shuffle(sequence)
random.shuffle(so)
print(so)
# thiết lập hạt giống(seed) để tạo số ngẫu nhiên cố định
# Hữu ích khi cần tái tạo kêt quả giống nhau
# random.seed(value)
random.seed(10)
print(random.randint(1,100))