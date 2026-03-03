class Sach: 
    def __init__(self, tieu_de = "python", tac_gia = "Anh" ):
        self.tieu_de = tieu_de
        self.tac_gia = tac_gia
    def get_tieu_de(self):
        return self.tieu_de
    def get_tac_gia(self):
        return self.tac_gia
    def set_tac_gia(self, tac_gia):
        self.tac_gia = tac_gia
    def set_tieu_de(self, tieu_de):
        self.tieu_de = tieu_de
    def in_put(self):
        self.set_tieu_de(input("Nhap tieu de: "))
        self.set_tac_gia(input("Nhap tac gia: "))
    def __str__ (self):
        return f"Sach: {self.get_tieu_de()} | {self.get_tac_gia()}"

    
def main ():
    sach = Sach("Python", "Anh")
    print(sach)
if __name__ == "__main__":
    main()