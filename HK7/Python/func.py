# Demo
# def tich(a,b): 
#     return a*b
# def thuong(a,b):
#     return a/b

# tich,thuong = tinh_thuong(10,5)
# print("Tích: ",tich)
# print("Thương: ",thuong)
# # ham co so luong tham o khong xac dinh:
# # Dung *agrs: Nhan nhieu doi so dang tuple
# # Dung **Kwaegs: Nhan nhieu doi so dang dictionary(key-value)

# def tinh_tong(*args):
#     return sum(args)

# # Goi ham``
# print(tinh_tong(1,2,3,4,5,6,7,8,9,10))


# def thong_tin(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key},{value}" )

# # Goi ham
# thong_tin(name="Hoang",age=20,address="Ha Noi")


# Execercise
# Exercise 1
# def tinh_tien_dien(so_kwh):
#    if so_kwh < 0:
#       return "Số kwh không hợp lệ"
#    else:
#     if(so_kwh > 0 and so_kwh <= 50): 
#          return so_kwh * 1500
#     elif(so_kwh > 50 and so_kwh <= 100):
#        return (50 * 1500) + (so_kwh - 50 ) * 2000
#     else:
#         return (50 * 1500) + ( 50 * 2000 ) +(so_kwh - 100) *3000
    
# # Goi ham
# print(tinh_tien_dien(-1))

# Exercise 2
# amount =  float(input("Nhap vao so tien can doi: "))
# currency = input("Nhap vao loai tien te: ")
# def quy_doi_tien_te(amount, currency):
#    if(amount < 0):
#         return "So tien khong hop le"
#    if(currency != "USD" or currency != "EUR" and currency != "JPY"):
#        return "Loai tien te khong hop le"
#    if currency == "USD":
#       return amount / 24000 
#    elif currency == "EUR":
#       return amount / 26000 
#    elif currency == "JPY":
#         return amount / 180 

# def quy_doi(amount, currency):
#     tygia = {"USD": 24000, "EUR": 26000, "JPY": 180}
#     if currency not in tygia:
#         return "Loai tien te khong hop le"
#     return amount / tygia[currency]
# print("So tien quy doi: {quy_doi_tien_te(amount,currency):,.2f} {currency}")
   
# Exercise 3: 
# def tinh_bmi(can_nang, chieu_cao):
#     bmi = can_nang / (chieu_cao * chieu_cao)
#     if bmi < 18.5:
#         return bmi,"Thieu can"
#     elif bmi >= 18.5 and bmi < 25:
#         return "Binh thuong"
#     elif bmi >= 25 :
#         return bmi,"Thua can"
#     else:
#         return bmi,"Beo phi"
# can_nang = float(input("Nhap vao can nang: "))
# chieu_cao = float(input("Nhap vao chieu cao: "))
# print(tinh_bmi(can_nang,chieu_cao))

# Exercise 4:
#  1. Tính tiền thue phong khach san v1
def tinh_tien_khach(so_dem,loai_phong):
   if so_dem > 0 and so_dem <= 5:
    if loai_phong == "thuong":
       tong_tien = so_dem * 500000
       return tong_tien, "VND/dếm"
    elif loai_phong == "vip":
       tong_tien = so_dem * 1000000
       return tong_tien, "VND/dếm"
   elif so_dem > 5 and so_dem <= 10:
    if loai_phong == "thuong":
       tong_tien = so_dem * 500000
       return tong_tien * 0.9, "VND/dếm"
    elif loai_phong == "vip":
       tong_tien = so_dem * 1000000
       return tong_tien * 0.9, "VND/dếm"
    elif so_dem > 10:   
     if loai_phong == "thuong":
        tong_tien = so_dem * 500000
        return tong_tien * 0.8, "VND/dếm"
     elif loai_phong == "vip":
       tong_tien = so_dem * 1000000
       return tong_tien * 0.8, "VND/dếm"
     
#  1. Tính tiền thue phong khach san v2
def tinh_tien_thue_ks(so_dem, loai_phong):
   bang_gia = {"thuong": 500000, "vip": 1000000}
   tong_tien = so_dem * bang_gia[loai_phong]
   if so_dem > 5:
      tong_tien += tong_tien * 0.9
   elif so_dem > 10:
      tong_tien += tong_tien * 0.8
   return tong_tien, "VND/dếm"
   

# 2. Mã hóa và giải mã văn bản bằng mã Caesar
def ma_hoa_caesar(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_amount = shift % 26
            if char.islower():
                result += chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
            elif char.isupper():
                result += chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
        else:
            result += char
    return result

def giai_ma_caesar(text, shift):
    return ma_hoa_caesar(text, -shift)
   
def main():
 while True:
  print("\nChọn chương trình:")
  print("1. Tính tiền thue phong khach san")
  print("2. Mã hóa và giải mã văn bản bằng mã Caesar")
  print("3. Dự đoán số năm hoàn vốn của một dự án đầu tư")
  print("4. Quản lý điểm sinh viên với hệ thống xếp hạng")
  print("5. Mô phỏng thuật toán xác suất Monty Hall")
  print("6. Tính toán số dư tài khoản ngân hàng theo giao dịch")
  print("7. Hệ thống đặt vé máy bay")
  print("8. Hệ thống chấm công và tính lương nhân viên")
  print("9. Hệ thống gợi ý sản phẩm bằng phân loại KNN (giả lập)")
  print("10. Mô phỏng hệ thống quản lý thư viện")
  print("0. Thoát chương trình")

  lua_chon = input("Nhập lựa chọn của bạn: ")
  if lua_chon == "1":
     print("Tính tiền thue phong khach san")
     so_dem = int(input("Nhập số đêm ở khách sạn: "))
     loai_phong = input("Nhập loại phòng (thuong/vip): ")
     print("Số tiên phải trả: ",tinh_tien_thue_ks(so_dem,loai_phong))
  elif lua_chon == "2":
    print("Mã hóa và giải mã văn bản bằng mã Caesar")
    van_ban = input("Nhập văn bản: ")
    ma = int(input("Nhập mã dịch chuyển: "))
    ma_hoa = ma_hoa_caesar(van_ban, ma)
    print("Văn bản đã mã hóa: ", ma_hoa)
    giai_ma = giai_ma_caesar(ma_hoa, ma)
    print("Văn bản đã giải mã: ", giai_ma)
  elif lua_chon == "3":
     print("Dự đoán số năm hoàn vốn của một dự án đầu tư")
  elif lua_chon == "4":
      print("Quản lý điểm sinh viên với hệ thống xếp hạng")
  elif lua_chon == "5":
     print("Mô phỏng thuật toán xác suất Monty Hall")
  elif lua_chon == "6":
     print("Tính toán số dư tài khoản ngân hàng theo giao dịch")
  elif lua_chon == "7":
      print("Hệ thống đặt vé máy bay")
  elif lua_chon == "8":
      print("Hệ thống chấm công và tính lương nhân viên")
  elif lua_chon == "9":
      print("Hệ thống gợi ý sản phẩm bằng phân loại KNN (giả lập)")
  elif lua_chon == "10":
      print("Mô phỏng hệ thống quản lý thư viện")
  elif lua_chon == "0":
      print("Thoát chương trình")
      break
  

if __name__ == "__main__":
   main()

