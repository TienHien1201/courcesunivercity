
import pygame
from pygame.locals import KEYDOWN, K_ESCAPE, K_RETURN, K_LEFT, K_RIGHT, K_UP, K_DOWN, QUIT, MOUSEBUTTONDOWN

import time
import random

KICH_THUOC = 40

class ThucAn:
    def __init__(self, man_hinh_cha):

        self.man_hinh_cha = man_hinh_cha
        self.hinh_anh = pygame.image.load("resources/apple.jpg").convert()  
        self.x = 120  
        self.y = 120  
    def ve(self):

        self.man_hinh_cha.blit(self.hinh_anh, (self.x, self.y))  
        pygame.display.flip() 

    def di_chuyen(self):

        self.x = random.randint(1,24)*KICH_THUOC 
        self.y = random.randint(1,19)*KICH_THUOC  

class ConRan:
    def __init__(self, man_hinh_cha):

        self.man_hinh_cha = man_hinh_cha
        self.hinh_anh = pygame.image.load("resources/block.jpg").convert()  
        self.huong = 'xuong'  
        self.do_dai = 1 
        self.x = [40]  
        self.y = [40] 

    def sang_trai(self): self.huong = 'trai' 
    def sang_phai(self): self.huong = 'phai' 
    def len_tren(self): self.huong = 'len'   
    def xuong_duoi(self): self.huong = 'xuong' 

    def di_chuyen(self):
        for i in range(self.do_dai-1, 0, -1):
            self.x[i] = self.x[i-1]  
            self.y[i] = self.y[i-1]  

        if self.huong == 'trai': self.x[0] -= KICH_THUOC
        if self.huong == 'phai': self.x[0] += KICH_THUOC 
        if self.huong == 'len': self.y[0] -= KICH_THUOC
        if self.huong == 'xuong': self.y[0] += KICH_THUOC
        self.ve() 

    def ve(self):
        for i in range(self.do_dai): 
            self.man_hinh_cha.blit(self.hinh_anh, (self.x[i], self.y[i]))  
        pygame.display.flip() 
    def tang_do_dai(self):
        self.do_dai += 1  
        self.x.append(-1)  
        self.y.append(-1)  

class Nut:
    def __init__(self, man_hinh, x, y, chieu_rong, chieu_cao, mau, noi_dung):

        self.man_hinh = man_hinh     
        self.x = x                   
        self.y = y                    
        self.chieu_rong = chieu_rong 
        self.chieu_cao = chieu_cao  
        self.mau = mau                
        self.noi_dung = noi_dung

        self.rect = pygame.Rect(x, y, chieu_rong, chieu_cao)

    def ve(self):

        pygame.draw.rect(self.man_hinh, self.mau, self.rect)

        phong_chu = pygame.font.SysFont('arial', 20)

        text = phong_chu.render(self.noi_dung, True, (255, 255, 255))

        text_rect = text.get_rect(center=self.rect.center)

        self.man_hinh.blit(text, text_rect)

    def kiem_tra_click(self, pos):

        return self.rect.collidepoint(pos)

class TroChoi:
    def __init__(self):
        # Khởi tạo game
        pygame.init() 
        pygame.display.set_caption("Trò Chơi Rắn Săn Mồi") 
        pygame.mixer.init()
        self.phat_nhac_nen()
        self.man_hinh = pygame.display.set_mode((1000, 800))  
        self.ran = ConRan(self.man_hinh)  
        self.ran.ve()
        self.thuc_an = ThucAn(self.man_hinh)  
        self.thuc_an.ve()

        self.nut_thoat = Nut(self.man_hinh, 300, 400, 120, 40, (255, 0, 0), "Thoát")     
        self.nut_tiep_tuc = Nut(self.man_hinh, 600, 400, 120, 40, (0, 255, 0), "Tiếp tục") 

    def phat_nhac_nen(self):

        pygame.mixer.music.load('resources/bg_music_1.mp3') 
        pygame.mixer.music.play(-1, 0)  

    def phat_am_thanh(self, ten_am_thanh):

        if ten_am_thanh == "va_cham": 
            am_thanh = pygame.mixer.Sound("resources/crash.mp3")
        elif ten_am_thanh == 'an': 
            am_thanh = pygame.mixer.Sound("resources/ding.mp3")
        pygame.mixer.Sound.play(am_thanh) 

    def dat_lai(self):

        self.ran = ConRan(self.man_hinh) 
        self.thuc_an = ThucAn(self.man_hinh) 

    def kiem_tra_va_cham(self, x1, y1, x2, y2):

        if x1 >= x2 and x1 < x2 + KICH_THUOC:  
            if y1 >= y2 and y1 < y2 + KICH_THUOC:  
                return True  
        return False 

    def ve_nen(self):

        nen = pygame.image.load("resources/background.jpg")  
        self.man_hinh.blit(nen, (0,0)) 

    def choi(self):

        self.ve_nen()  #
        self.ran.di_chuyen() 
        self.thuc_an.ve()  
        self.hien_thi_diem()  
        pygame.display.flip()

 
        if (self.ran.x[0] < 0 or self.ran.x[0] >= 1000 or
            self.ran.y[0] < 0 or self.ran.y[0] >= 800):
            self.phat_am_thanh('va_cham')
            raise "Va chạm với tường"


        if self.kiem_tra_va_cham(self.ran.x[0], self.ran.y[0], 
                                self.thuc_an.x, self.thuc_an.y):
            self.phat_am_thanh("an")
            self.ran.tang_do_dai() 
            self.thuc_an.di_chuyen()  


        for i in range(2, self.ran.do_dai):
            if self.kiem_tra_va_cham(self.ran.x[0], self.ran.y[0], self.ran.x[i], self.ran.y[i]):
                self.phat_am_thanh('va_cham')
                raise "Va chạm với thân"

    def hien_thi_diem(self):

        phong_chu = pygame.font.SysFont('arial', 30) 
        diem = phong_chu.render(f"Diem: {self.ran.do_dai}", True, (176, 21, 21))
        self.man_hinh.blit(diem, (10,10)) 

    def hien_thi_ket_thuc(self):

        self.ve_nen()  
        phong_chu = pygame.font.SysFont('arial', 30)  

        dong1 = phong_chu.render(f"Tro choi ket thuc! diem cua ban: {self.ran.do_dai}", True, (255, 255, 255))
        self.man_hinh.blit(dong1, (200, 300))
        

        self.nut_thoat.ve()    
        self.nut_tiep_tuc.ve()  
        
        pygame.mixer.music.pause()  
        pygame.display.flip()  

    def chay(self):

        dang_chay = True
        tam_dung = False
        while dang_chay:

            for su_kien in pygame.event.get():
                if su_kien.type == KEYDOWN:  
                    if su_kien.key == K_ESCAPE:  
                        dang_chay = False
                    if su_kien.key == K_RETURN:  
                        pygame.mixer.music.unpause()
                        tam_dung = False

                    if not tam_dung:
                        if su_kien.key == K_LEFT: self.ran.sang_trai()
                        if su_kien.key == K_RIGHT: self.ran.sang_phai()
                        if su_kien.key == K_UP: self.ran.len_tren()
                        if su_kien.key == K_DOWN: self.ran.xuong_duoi()
                elif su_kien.type == MOUSEBUTTONDOWN: 
                    if tam_dung: 
                        if self.nut_thoat.kiem_tra_click(su_kien.pos):   
                            dang_chay = False                          
                        elif self.nut_tiep_tuc.kiem_tra_click(su_kien.pos): 
                            tam_dung = False                               
                            pygame.mixer.music.unpause()         
                            self.dat_lai()                   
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

