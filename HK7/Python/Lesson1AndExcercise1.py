from fractions import*
# Exercise 2
# print('Nhap a')
# a = int(input())
# print('Nhap b')
# b = int(input())
# print('Đây là hai so nguyen', a ,b)

# print('Ket qua chia nguyen: ', (a//b))
# print('Ket qua chia lay du: ', (a%b))

# Exercise 3
# x = 2000
# y = 3200
# for i in range(x,y):
#     if(i%7 == 0 and i% 5 > 0 ):{
# print('Cac so chia het cho 7: ', i )
#     }

# Exercise 4
# x = int(input("Nhap vao so tinh giai thua"))
# if(x==0): 
#     print("Khong tinh duoc giai thua ")
# gt = 1
# for i in range(1,x+1):
#     gt = gt*i
#     print("Giai thua ", gt)

# Exercise 5
# x = int(input("Nhâp vao N so nguyen co hai chu so: "))
# while(x < 9 or x > 99): x = int(input("Nhâp vao N so nguyen co hai chu so: "))
# a = x//10 
# b = x % 10
# print(a + b)

# Exercie 6
# a = int(input("Nhâp vao so nguyen a: "))
# b = int(input("Nhâp vao so nguyen b: "))
# while(a < 0 or b < 0): 
#     a = int(input("Nhâp vao so nguyen a: "))
#     b = int(input("Nhâp vao so nguyen b: "))
# if(a > b): print(a)
# else: print(b)

# Exercise 18
# x = int(input("Nhâp số nguyên dương n: "))
# while(x < 0): x = int(input("Nhâp số nguyên dương n: "))
# for i in range(1,x + 1): 
#  if((x % i) == 0): 
#    print(i)


# Exercise 19
# tongTien = 1000000
# print("Bạn muốn thực hiện gì ?")
# x = int(input( "Nhận số 1 nếu bạn muốn rút tiền,Nhận số 2 nếu bạn muốn nạp tiền"))
# while(True):
         
#      if(x == 1):
#           y = int(input("Nhập số tiền cần rút: ")) 
#           if(y > tongTien): 
#                  print("Số dư tài khoản hien tại của bạn là: ", tongTien,"Vui lòng nhập lại số tiền cần rút")
#           else:
#                  tongTien -= y
#                  print("Bạn đã thực hiện rút ",y,"đ", "thành công, số dư hiện tại: ", tongTien)
                
#      else:
#              print("Bạn nhập sai vui lòng nhập lại số 1 nếu bạn muốn rút tiền,Nhận số 2 nếu bạn muốn nạp tiền")
#              x = input( "Nhận số 1 nếu bạn muốn rút tiền,Nhận số 2 nếu bạn muốn nạp tiền")
     