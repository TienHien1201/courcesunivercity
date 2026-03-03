# Nhập các thư viện cần thiết
import pygame  # Thư viện để tạo game
from pygame.locals import *  # Chứa các hằng số phím điều khiển
import time  # Điều khiển thời gian/tốc độ game
import random  # Tạo số ngẫu nhiên cho vị trí thức ăn

KICH_THUOC = 40  # Định nghĩa kích thước 1 ô là 40px

class ThucAn:
    def __init__(self, man_hinh_cha):
        # Khởi tạo đối tượng thức ăn với màn hình được truyền vào
        self.man_hinh_cha = man_hinh_cha  # Lưu màn hình để vẽ
        self.hinh_anh = pygame.image.load("resources/apple.jpg").convert()  # Tải hình ảnh táo
        self.x = 120  # Vị trí x ban đầu
        self.y = 120  # Vị trí y ban đầu

    def ve(self):
        # Vẽ thức ăn lên màn hình tại vị trí x,y
        self.man_hinh_cha.blit(self.hinh_anh, (self.x, self.y))  # Vẽ hình ảnh táo
        pygame.display.flip()  # Cập nhật màn hình để hiển thị thức ăn

    def di_chuyen(self):
        # Di chuyển thức ăn đến vị trí ngẫu nhiên trên màn hình
        self.x = random.randint(1,24)*KICH_THUOC  # Tạo vị trí x ngẫu nhiên (1-24 ô)
        self.y = random.randint(1,19)*KICH_THUOC  # Tạo vị trí y ngẫu nhiên (1-19 ô)

class ConRan:
    def __init__(self, man_hinh_cha):
        # Khởi tạo đối tượng rắn
        self.man_hinh_cha = man_hinh_cha
        self.hinh_anh = pygame.image.load("resources/block.jpg").convert()  # Hình ảnh cho mỗi đốt rắn
        self.huong = 'xuong'  # Hướng di chuyển ban đầu
        self.do_dai = 1  # Độ dài ban đầu của rắn
        self.x = [40]  # List chứa tọa độ x của các đốt rắn
        self.y = [40]  # List chứa tọa độ y của các đốt rắn

    # Các phương thức điều khiển hướng di chuyển
    def sang_trai(self): self.huong = 'trai'  # Đổi hướng sang trái
    def sang_phai(self): self.huong = 'phai'  # Đổi hướng sang phải 
    def len_tren(self): self.huong = 'len'    # Đổi hướng lên trên
    def xuong_duoi(self): self.huong = 'xuong' # Đổi hướng xuống dưới

    def di_chuyen(self):
        # Di chuyển rắn theo hướng hiện tại
        # Cập nhật vị trí các đốt rắn, đốt sau di chuyển đến vị trí đốt trước
        for i in range(self.do_dai-1, 0, -1):
            self.x[i] = self.x[i-1]  # Di chuyển tọa độ x
            self.y[i] = self.y[i-1]  # Di chuyển tọa độ y

        # Cập nhật vị trí đầu rắn theo hướng di chuyển
        if self.huong == 'trai': self.x[0] -= KICH_THUOC
        if self.huong == 'phai': self.x[0] += KICH_THUOC 
        if self.huong == 'len': self.y[0] -= KICH_THUOC
        if self.huong == 'xuong': self.y[0] += KICH_THUOC
        self.ve()  # Vẽ lại rắn sau khi di chuyển

    def ve(self):
        # Vẽ toàn bộ thân rắn lên màn hình
        for i in range(self.do_dai):  # Duyệt qua từng đốt của rắn
            self.man_hinh_cha.blit(self.hinh_anh, (self.x[i], self.y[i]))  # Vẽ từng đốt rắn
        pygame.display.flip()  # Cập nhật màn hình để hiển thị rắn

    def tang_do_dai(self):
        # Tăng độ dài rắn khi ăn được thức ăn
        self.do_dai += 1  # Tăng độ dài lên 1
        self.x.append(-1)  # Thêm tọa độ x tạm thời cho đốt mới
        self.y.append(-1)  # Thêm tọa độ y tạm thời cho đốt mới
        # (Tọa độ thực sẽ được cập nhật trong lần di_chuyen tiếp theo)

class Nut:
    def __init__(self, man_hinh, x, y, chieu_rong, chieu_cao, mau, noi_dung):
        # Khởi tạo thuộc tính của nút bấm
        self.man_hinh = man_hinh       # Màn hình để vẽ nút
        self.x = x                     # Vị trí x của nút
        self.y = y                     # Vị trí y của nút
        self.chieu_rong = chieu_rong  # Chiều rộng của nút
        self.chieu_cao = chieu_cao    # Chiều cao của nút
        self.mau = mau                # Màu sắc của nút
        self.noi_dung = noi_dung      # Chữ hiển thị trên nút
        # Tạo hình chữ nhật cho nút để vẽ và xử lý va chạm
        self.rect = pygame.Rect(x, y, chieu_rong, chieu_cao)

    def ve(self):
        # Vẽ nền nút với màu đã chọn
        pygame.draw.rect(self.man_hinh, self.mau, self.rect)
        # Thiết lập font chữ cho nút
        phong_chu = pygame.font.SysFont('arial', 20)
        # Tạo text với màu trắng
        text = phong_chu.render(self.noi_dung, True, (255, 255, 255))
        # Căn giữa text trong nút
        text_rect = text.get_rect(center=self.rect.center)
        # Vẽ text lên nút
        self.man_hinh.blit(text, text_rect)

    def kiem_tra_click(self, pos):
        # Kiểm tra xem vị trí click chuột có nằm trong vùng của nút không
        return self.rect.collidepoint(pos)

class TroChoi:
    def __init__(self):
        # Khởi tạo game
        pygame.init()  # Khởi tạo pygame
        pygame.display.set_caption("Trò Chơi Rắn Săn Mồi")  # Đặt tiêu đề cửa sổ
        pygame.mixer.init()  # Khởi tạo âm thanh
        self.phat_nhac_nen()  # Bật nhạc nền
        self.man_hinh = pygame.display.set_mode((1000, 800))  # Tạo cửa sổ game
        self.ran = ConRan(self.man_hinh)  # Tạo rắn
        self.ran.ve()
        self.thuc_an = ThucAn(self.man_hinh)  # Tạo thức ăn
        self.thuc_an.ve()
        # Khởi tạo 2 nút với vị trí và màu sắc khác nhau
        self.nut_thoat = Nut(self.man_hinh, 300, 400, 120, 40, (255, 0, 0), "Thoát")      # Nút màu đỏ để thoát
        self.nut_tiep_tuc = Nut(self.man_hinh, 600, 400, 120, 40, (0, 255, 0), "Tiếp tục") # Nút màu xanh để chơi tiếp

    def phat_nhac_nen(self):
        # Phát nhạc nền của trò chơi
        pygame.mixer.music.load('resources/bg_music_1.mp3')  # Tải file nhạc
        pygame.mixer.music.play(-1, 0)  # Phát nhạc lặp vô tận (-1) từ giây thứ 0

    def phat_am_thanh(self, ten_am_thanh):
        # Phát âm thanh hiệu ứng khi có sự kiện xảy ra
        if ten_am_thanh == "va_cham":  # Âm thanh khi va chạm
            am_thanh = pygame.mixer.Sound("resources/crash.mp3")
        elif ten_am_thanh == 'an':  # Âm thanh khi ăn được thức ăn
            am_thanh = pygame.mixer.Sound("resources/ding.mp3")
        pygame.mixer.Sound.play(am_thanh)  # Phát âm thanh một lần

    def dat_lai(self):
        # Khởi tạo lại trò chơi khi game over
        self.ran = ConRan(self.man_hinh)  # Tạo rắn mới
        self.thuc_an = ThucAn(self.man_hinh)  # Tạo thức ăn mới

    def kiem_tra_va_cham(self, x1, y1, x2, y2):
        # Kiểm tra va chạm giữa hai đối tượng dựa trên tọa độ và kích thước
        # x1,y1: tọa độ đối tượng thứ nhất
        # x2,y2: tọa độ đối tượng thứ hai
        # Trả về True nếu hai đối tượng chạm nhau
        if x1 >= x2 and x1 < x2 + KICH_THUOC:  # Kiểm tra trùng nhau theo trục x
            if y1 >= y2 and y1 < y2 + KICH_THUOC:  # Kiểm tra trùng nhau theo trục y
                return True  # Có va chạm
        return False  # Không có va chạm

    def ve_nen(self):
        # Vẽ hình nền của trò chơi
        nen = pygame.image.load("resources/background.jpg")  # Tải hình nền
        self.man_hinh.blit(nen, (0,0))  # Vẽ nền tại vị trí (0,0)

    def choi(self):
        # Xử lý một frame của game
        self.ve_nen()  # Vẽ nền
        self.ran.di_chuyen()  # Di chuyển rắn
        self.thuc_an.ve()  # Vẽ thức ăn
        self.hien_thi_diem()  # Hiển thị điểm
        pygame.display.flip()

        # Kiểm tra va chạm với tường
        if (self.ran.x[0] < 0 or self.ran.x[0] >= 1000 or
            self.ran.y[0] < 0 or self.ran.y[0] >= 800):
            self.phat_am_thanh('va_cham')
            raise "Va chạm với tường"

        # Kiểm tra ăn thức ăn
        if self.kiem_tra_va_cham(self.ran.x[0], self.ran.y[0], 
                                self.thuc_an.x, self.thuc_an.y):
            self.phat_am_thanh("an")
            self.ran.tang_do_dai()  # Tăng độ dài rắn
            self.thuc_an.di_chuyen()  # Di chuyển thức ăn

        # Kiểm tra va chạm với thân
        for i in range(2, self.ran.do_dai):
            if self.kiem_tra_va_cham(self.ran.x[0], self.ran.y[0], self.ran.x[i], self.ran.y[i]):
                self.phat_am_thanh('va_cham')
                raise "Va chạm với thân"

    def hien_thi_diem(self):
        # Hiển thị điểm số hiện tại (độ dài của rắn)
        phong_chu = pygame.font.SysFont('arial', 30)  # Cài đặt font chữ
        diem = phong_chu.render(f"Diem: {self.ran.do_dai}", True, (176, 21, 21))  # Tạo text hiển thị điểm
        self.man_hinh.blit(diem, (10,10))  # Vẽ điểm ở góc trên bên trái

    def hien_thi_ket_thuc(self):
        # Hiển thị màn hình kết thúc khi game over
        self.ve_nen()  # Vẽ lại nền
        phong_chu = pygame.font.SysFont('arial', 30)  # Cài đặt font chữ
        # Tạo và hiển thị thông báo điểm số
        dong1 = phong_chu.render(f"Tro choi ket thuc! diem cua ban: {self.ran.do_dai}", True, (255, 255, 255))
        self.man_hinh.blit(dong1, (200, 300))
        
        # Vẽ hai nút điều khiển
        self.nut_thoat.ve()     # Vẽ nút thoát game
        self.nut_tiep_tuc.ve()  # Vẽ nút chơi tiếp
        
        pygame.mixer.music.pause()  # Tạm dừng nhạc nền
        pygame.display.flip()  # Cập nhật màn hình

    def chay(self):
        # Vòng lặp chính của game
        dang_chay = True
        tam_dung = False
        while dang_chay:
            # Xử lý input từ người chơi
            for su_kien in pygame.event.get():
                if su_kien.type == KEYDOWN:  # Nếu có phím được nhấn
                    if su_kien.key == K_ESCAPE:  # Thoát game
                        dang_chay = False
                    if su_kien.key == K_RETURN:  # Chơi lại
                        pygame.mixer.music.unpause()
                        tam_dung = False
                    # Xử lý điều khiển rắn
                    if not tam_dung:
                        if su_kien.key == K_LEFT: self.ran.sang_trai()
                        if su_kien.key == K_RIGHT: self.ran.sang_phai()
                        if su_kien.key == K_UP: self.ran.len_tren()
                        if su_kien.key == K_DOWN: self.ran.xuong_duoi()
                elif su_kien.type == MOUSEBUTTONDOWN:  # Khi người dùng click chuột
                    if tam_dung:  # Chỉ xử lý click khi đang ở màn hình kết thúc
                        if self.nut_thoat.kiem_tra_click(su_kien.pos):      # Nếu click vào nút thoát
                            dang_chay = False                               # Kết thúc trò chơi
                        elif self.nut_tiep_tuc.kiem_tra_click(su_kien.pos): # Nếu click vào nút tiếp tục
                            tam_dung = False                               # Tắt trạng thái tạm dừng
                            pygame.mixer.music.unpause()                    # Tiếp tục phát nhạc
                            self.dat_lai()                                 # Khởi tạo lại trò chơi
                elif su_kien.type == QUIT:
                    dang_chay = False
            try:
                if not tam_dung:
                    self.choi()
            except Exception as e:
                self.hien_thi_ket_thuc()
                tam_dung = True
                self.dat_lai()
            time.sleep(.25)

if __name__ == '__main__':
    tro_choi = TroChoi()
    tro_choi.chay()

