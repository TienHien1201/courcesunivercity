from sach import Sach
class QuanLySach: 
    def __init__(self):
        self.danh_sach = []
    def main(self):
        while True:
            print("\n1. Thêm sách")
            print("2. Xóa sách")
            print("3. Sửa sách")
            print("4. Hiển thị sách")
            print("5. Tìm kiếm sách theo tiêu đề")
            print("6. Sap xep sách")
            print("7. Thoát")
            chon = input("Chọn chức năng: ")
            if chon == "1":
                if len(self.danh_sach) < 4: 
                 s = Sach()
                 s.in_put()
                 self.danh_sach.append(s)
            elif chon == "2":
                try:
                  vi_tri_xoa = int(input("Nhap vao vi tri sach can xoa: "))
                  if vi_tri_xoa < len(self.danh_sach):
                    del self.danh_sach[vi_tri_xoa]
                    print("Xoa thanh cong")
                  else:
                      print("Xoa that bai")
                except ValueError: 
                      print("Vi tri Xoa khong hop le")
            elif chon == "3":
                print("Sach sau khi sua: ")
                tim_tieu_de = input("Nhap tieu de can tim: ")
                ket_qua_tim = [s for s in self.danh_sach if s.get_tieu_de().lower() == tieu_de_tim.lower()]
                for sach in self.danh_sach: 
                    if sach.get_tieu_de().lower() == tieu_de_tim.lower():
                        sach.set_tac_gia( input("Nhap lai tac gia"))
                        flag = False
                    if(flag == False): 
                        print("Khong co tieu de can cap nhat")
            elif chon == "4":
                if not self.danh_sach:
                    print("Danh sách sách rỗng")
                    continue
                else: 
                    for sach in self.danh_sach:
                        print(sach) 
            elif chon == "5":
               tieu_de_tim = input("Nhap tieu de can tim vao")
               ket_qua_tim = [s for s in self.danh_sach if s.get_tieu_de().lower() == tieu_de_tim.lower()]
               if not ket_qua_tim:
                   print("Không tìm thấy sách nào")
               else:
                   for sach in ket_qua_tim:
                       print(sach)
            elif chon == "6":
                self.danh_sach.sort(key=lambda s: s.get_tieu_de().lower())
                for sach in self.danh_sach:
                    print(sach)
            elif chon == "7":
                break
            else:
                print("Chọn chức năng không tồn tại")
def main():
    qls = QuanLySach()
    qls.main()
    
if __name__ == "__main__":
    main()