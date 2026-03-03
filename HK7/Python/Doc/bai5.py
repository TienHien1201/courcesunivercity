def xep_hang_sinh_vien(danh_sach_diem):
    xep_hang=[]
    for diem in danh_sach_diem:
        if diem >=9.0:
            xep_hang.append("xuất sắc")
        elif diem>=8.0:
            xep_hang.append("giỏi")
        elif diem >=6.5:
            xep_hang.append("khá")
        elif diem >= 5.0:
            xep_hang.append("trung bình")
        else:
            xep_hang.append("yếu")   
    return xep_hang

import random
def monty_hall_simulation(so_lan_thu_nghiem, chon_doi_cua):
    win_count = 0
    for _ in range(so_lan_thu_nghiem):
        #đặt xe trong 3 của random
        cua_co_xe= random.randint(0,2)
        #player chọn 1 cửa random
        lua__chon_nguoi_choi= random.randint(0,2)
        #mc mở 1 cửa có dê không phải cửa người chơi chọn hoặc có cửa có xe
        cac_cua_con_lai=[cua for cua in range(3) if cua!=lua__chon_nguoi_choi and cua!=cua_co_xe]
        cua_mo= random.choice(cac_cua_con_lai)
        #người chơi dudocj quyền giữ nguyên hoặc đổi
        if chon_doi_cua:
            #chọn cửa còn lại chưa mở
            lua__chon_nguoi_choi=next(cua for cua in range(3) if cua!=lua__chon_nguoi_choi and cua!=cua_mo)
        #người chơi chọn của có xe
        if lua__chon_nguoi_choi == cua_co_xe:
            win_count+=1
    ty_le_thang = win_count/so_lan_thu_nghiem
    return ty_le_thang

def main ():
    while True:
        print("1- chương trình quản lý điểm sinh viên:")
        print("2- mô phỏng thuật toán xác xuất monty hall:")
        print("3- tính toán số dư tài khoản ngân hàng theo giao dịch ")
        print("0- thoát khỏi chương trình")
        choice= int(input("mời bạn chọn"))
        if choice == 1:
            user = input("nhập điểm")
            danh_sach_diem= list(map(float,user.split()))
            xep_hang= xep_hang_sinh_vien(danh_sach_diem)
            print("xếp hạng của bạn là",xep_hang)
        elif choice==2:
            print("thuật toán monty hall ")
            # so_lan_thu_nghiem =10
            # ty_le_doi= monty_hall_simulation(so_lan_thu_nghiem, True)
            # ty_le_khong_doi=monty_hall_simulation(so_lan_thu_nghiem, False)
            # print(f"- Tỷ lệ thắng khi **ĐỔI** cửa: {ty_le_doi:.2%}")
            # print(f"- Tỷ lệ thắng khi **KHÔNG ĐỔI** cửa: {ty_le_khong_doi:.2%}")
            lua_chon=int(input("nhập l chọn "))
        elif choice==3:
            print("thực hiện bài 3 ")  
        elif choice==0:
            print("thoát khỏi chương trình ")  
            break
        else:
            print("bạn chọn khong đúng")
#gọi hàm
if __name__=="__main__":
    main()