1.  Cách con rắn được tạo ra (**init**)
    Mã nguồn
    def **init**(self, man_hinh_cha): # Khởi tạo đối tượng rắn
    self.man_hinh_cha = man_hinh_cha
    self.hinh_anh = pygame.image.load("resources/block.jpg").convert() # Hình ảnh cho mỗi đốt rắn
    self.huong = 'xuong' # Hướng di chuyển ban đầu
    self.do_dai = 1 # Độ dài ban đầu của rắn
    self.x = [40] # List chứa tọa độ x của các đốt rắn
    self.y = [40] # List chứa tọa độ y của các đốt rắn
    Giải thích dễ hiểu
    Tạo con rắn: Khi bạn tạo một con rắn (gọi ConRan(man_hinh_cha)), nó giống như bạn đặt một con rắn nhỏ lên màn hình trò chơi.
    man_hinh_cha: Đây là màn hình chính của trò chơi (nơi con rắn sẽ được vẽ lên). Nó được truyền vào để con rắn biết vẽ mình ở đâu.
    self.hinh_anh: Mỗi "đốt" (phần) của con rắn sẽ được vẽ bằng một hình ảnh (block.jpg). Mỗi đốt là một ô vuông nhỏ (kích thước KICH_THUOC, ví dụ 40 pixel).
    self.huong = 'xuong': Con rắn bắt đầu di chuyển xuống dưới (hướng ban đầu là "xuống").
    self.do_dai = 1: Ban đầu, con rắn chỉ có 1 đốt (giống như một ô vuông nhỏ).
    self.x = [40] và self.y = [40]: Đây là tọa độ của con rắn trên màn hình.
    x[0] = 40: Tọa độ ngang (trục x) của đốt đầu tiên là 40 pixel (tính từ mép trái màn hình).
    y[0] = 40: Tọa độ dọc (trục y) của đốt đầu tiên là 40 pixel (tính từ mép trên màn hình).
    Vì do_dai = 1, nên con rắn chỉ có 1 đốt, nằm ở vị trí (40, 40) trên màn hình.
    Hình dung
    Hãy tưởng tượng màn hình trò chơi là một lưới ô vuông, mỗi ô có kích thước 40x40 pixel (vì KICH_THUOC = 40).
    Ban đầu, con rắn là một ô vuông nhỏ nằm ở vị trí (40, 40), tức là cách mép trái 40 pixel và cách mép trên 40 pixel. Nó trông giống như một ô vuông màu (dựa trên hình block.jpg).
2.  Cách con rắn di chuyển (di_chuyen)
    def di_chuyen(self): # Di chuyển rắn theo hướng hiện tại # Cập nhật vị trí các đốt rắn, đốt sau di chuyển đến vị trí đốt trước
    for i in range(self.do_dai-1, 0, -1):
    self.x[i] = self.x[i-1] # Di chuyển tọa độ x
    self.y[i] = self.y[i-1] # Di chuyển tọa độ y

        # Cập nhật vị trí đầu rắn theo hướng di chuyển
        if self.huong == 'trai': self.x[0] -= KICH_THUOC
        if self.huong == 'phai': self.x[0] += KICH_THUOC
        if self.huong == 'len': self.y[0] -= KICH_THUOC
        if self.huong == 'xuong': self.y[0] += KICH_THUOC
        self.ve()  # Vẽ lại rắn sau khi di chuyển

    Giải thích dễ hiểu
    Con rắn di chuyển giống như một đoàn tàu: đầu rắn di chuyển trước theo hướng hiện tại, và các đốt sau sẽ "theo đuôi" bằng cách di chuyển đến vị trí của đốt trước đó.

Bước 1: Cập nhật vị trí các đốt sau (thân rắn)
Dòng for i in range(self.do_dai-1, 0, -1): Vòng lặp này duyệt từ đốt cuối cùng (self.do_dai-1) đến đốt thứ 2 (i=1), bỏ qua đốt đầu (i=0).
Với mỗi đốt:
self.x[i] = self.x[i-1]: Đốt sau sẽ lấy tọa độ x của đốt trước nó.
self.y[i] = self.y[i-1]: Đốt sau sẽ lấy tọa độ y của đốt trước nó.
Hình dung: Giả sử con rắn có 3 đốt (do_dai = 3), với tọa độ ban đầu là:
Đốt 0 (đầu): (40, 40)
Đốt 1: (40, 80)
Đốt 2: (40, 120)
Khi vòng lặp chạy:
Đốt 2 (i=2) di chuyển đến vị trí của đốt 1: (40, 80).
Đốt 1 (i=1) di chuyển đến vị trí của đốt 0: (40, 40).
Đốt 0 (đầu) chưa được cập nhật ở bước này.
Bước 2: Cập nhật vị trí đầu rắn
Sau khi các đốt sau đã "theo đuôi", đầu rắn (self.x[0], self.y[0]) sẽ di chuyển một bước theo hướng hiện tại (self.huong):
Nếu huong = 'trai': Đầu rắn di chuyển sang trái, giảm tọa độ x đi KICH_THUOC (40 pixel).
Nếu huong = 'phai': Đầu rắn di chuyển sang phải, tăng tọa độ x lên KICH_THUOC.
Nếu huong = 'len': Đầu rắn di chuyển lên trên, giảm tọa độ y đi KICH_THUOC.
Nếu huong = 'xuong': Đầu rắn di chuyển xuống dưới, tăng tọa độ y lên KICH_THUOC.
Hình dung (tiếp tục ví dụ trên): Giả sử hướng là 'xuong' (xuống dưới):
Đầu rắn (self.x[0], self.y[0]) ban đầu ở (40, 40).
Sau khi di chuyển xuống: self.y[0] += KICH_THUOC, nên tọa độ đầu rắn trở thành (40, 80).
Kết quả sau khi di chuyển:
Đốt 0 (đầu): (40, 80)
Đốt 1: (40, 40) (vị trí cũ của đốt 0)
Đốt 2: (40, 80) (vị trí cũ của đốt 1)
Bước 3: Vẽ lại con rắn
Sau khi cập nhật tọa độ, hàm self.ve() được gọi để vẽ lại con rắn lên màn hình với các tọa độ mới.
Tóm lại cách di chuyển
Đầu rắn di chuyển một bước (40 pixel) theo hướng hiện tại.
Các đốt sau "theo đuôi" bằng cách di chuyển đến vị trí của đốt trước đó.
Quá trình này lặp lại liên tục (mỗi 0.05 giây, do time.sleep(.05)), tạo cảm giác con rắn đang trườn. 3. Cách con rắn tăng kích thước (tang_do_dai)
def tang_do_dai(self): # Tăng độ dài rắn khi ăn được thức ăn
self.do_dai += 1 # Tăng độ dài lên 1
self.x.append(-1) # Thêm tọa độ x tạm thời cho đốt mới
self.y.append(-1) # Thêm tọa độ y tạm thời cho đốt mới # (Tọa độ thực sẽ được cập nhật trong lần di_chuyen tiếp theo)
Giải thích dễ hiểu
Khi con rắn ăn mồi (apple), nó sẽ dài ra thêm một đốt. Đây là cách hàm tang_do_dai hoạt động:

Tăng độ dài: self.do_dai += 1 tăng độ dài của rắn lên 1. Ví dụ, nếu ban đầu do_dai = 3, sau khi ăn mồi, do_dai = 4.
Thêm đốt mới:
self.x.append(-1): Thêm một giá trị tạm -1 vào danh sách tọa độ x.
self.y.append(-1): Thêm một giá trị tạm -1 vào danh sách tọa độ y.
Giá trị -1 chỉ là tạm thời, vì tọa độ thực sự của đốt mới sẽ được cập nhật trong lần gọi di_chuyen tiếp theo.
Hình dung: Giả sử con rắn có 3 đốt với tọa độ:
Đốt 0: (40, 80)
Đốt 1: (40, 40)
Đốt 2: (40, 80)
Sau khi ăn mồi:
do_dai tăng lên 4.
Thêm đốt mới: self.x = [40, 40, 40, -1], self.y = [80, 40, 80, -1].
Trong lần di_chuyen tiếp theo (giả sử hướng là 'xuong'):
Đầu rắn di chuyển: (40, 80) → (40, 120).
Đốt 1: (40, 40) → (40, 80).
Đốt 2: (40, 80) → (40, 40).
Đốt 3 (mới): (-1, -1) → (40, 80) (vị trí cũ của đốt 2).
Kết quả: Con rắn dài ra 1 đốt, và đốt mới được đặt ở vị trí của đốt cuối cùng trước đó.
Tóm lại cách tăng kích thước
Khi ăn mồi, độ dài rắn tăng lên 1.
Thêm một đốt mới vào cuối thân rắn (với tọa độ tạm -1).
Trong lần di chuyển tiếp theo, đốt mới sẽ tự động "theo đuôi" và lấy vị trí của đốt cuối cùng trước đó. 4. Cách con rắn tự ăn chính mình
Mã nguồn liên quan (trong class Game)
Mặc dù logic kiểm tra tự ăn chính mình không nằm trong class ConRan, tôi sẽ trích đoạn liên quan từ class Game (hàm play) để giải thích:
def play(self):
self.render_background()
self.snake.walk()
self.apple.draw()
self.display_score()
pygame.display.flip() # Kiểm tra rắn ăn mồi
if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
self.play_sound("ding")
self.snake.increase_length()
self.apple.move() # Kiểm tra rắn va vào thân
for i in range(3, self.snake.length):
if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
self.play_sound('crash')
raise "Collision Occurred"
Giải thích dễ hiểu
Con rắn tự ăn chính mình khi đầu rắn va chạm với một đốt nào đó trên thân rắn. Đây là cách kiểm tra được thực hiện:

Kiểm tra va chạm
Dòng for i in range(3, self.snake.length): Vòng lặp này duyệt từ đốt thứ 3 (i=3) đến đốt cuối cùng (self.snake.length-1).
Lý do bắt đầu từ đốt thứ 3: Nếu rắn có độ dài nhỏ hơn 3, nó không thể tự ăn chính mình (vì đầu rắn không thể uốn cong đủ để chạm vào thân). Điều này giúp tránh lỗi khi rắn còn quá ngắn.
Với mỗi đốt i:
self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
self.snake.x[0], self.snake.y[0]: Tọa độ của đầu rắn.
self.snake.x[i], self.snake.y[i]: Tọa độ của đốt thứ i trên thân rắn.
Hàm is_collision kiểm tra xem đầu rắn có nằm cùng vị trí với đốt thứ i không. Nếu có, nghĩa là đầu rắn đã "cắn" vào thân rắn.
Hàm is_collision (trong class Game)
def is_collision(self, x1, y1, x2, y2):
if x1 >= x2 and x1 < x2 + SIZE:
if y1 >= y2 and y1 < y2 + SIZE:
return True
return False
Hàm này kiểm tra xem hai điểm (x1, y1) và (x2, y2) có nằm cùng một ô (kích thước SIZE) không.
Trong trường hợp này:
(x1, y1) là tọa độ của đầu rắn.
(x2, y2) là tọa độ của một đốt trên thân rắn.
Nếu đầu rắn và đốt thân nằm cùng một ô (tọa độ x và y đều khớp), thì trả về True (có va chạm).
Hình dung
Giả sử con rắn có 5 đốt (do_dai = 5), với tọa độ:
Đốt 0 (đầu): (40, 80)
Đốt 1: (40, 40)
Đốt 2: (80, 40)
Đốt 3: (80, 80)
Đốt 4: (80, 120)
Nếu bạn điều khiển rắn quay lại (ví dụ: từ 'xuong' đổi thành 'trai'), đầu rắn di chuyển từ (40, 80) sang (0, 80).
Trong lần di chuyển tiếp theo, nếu bạn đổi hướng thành 'len' (lên trên), đầu rắn di chuyển từ (0, 80) sang (0, 40).
Lúc này, tọa độ của rắn là:
Đốt 0 (đầu): (0, 40)
Đốt 1: (0, 80)
Đốt 2: (40, 80)
Đốt 3: (40, 40)
Đốt 4: (80, 40)
Kiểm tra va chạm:
Đầu rắn (0, 40) so với đốt 3 (40, 40): Không va chạm (vì x khác nhau).
Đầu rắn (0, 40) so với đốt 4 (80, 40): Không va chạm (vì x khác nhau).
Nhưng nếu bạn tiếp tục di chuyển và đổi hướng sao cho đầu rắn quay lại chạm vào đốt 3 (40, 40), ví dụ:
Đầu rắn di chuyển từ (0, 40) sang (40, 40) (bằng cách đi sang phải).
Lúc này, đầu rắn (40, 40) trùng với đốt 3 (40, 40) → Va chạm → Trò chơi kết thúc.
Hậu quả của va chạm
Khi đầu rắn va chạm với thân:
self.play_sound('crash'): Phát âm thanh "crash".
raise "Collision Occurred": Ném một lỗi, khiến trò chơi chuyển sang trạng thái "Game Over" (hiển thị màn hình kết thúc).
Tóm lại cách tự ăn chính mình
Đầu rắn va chạm với thân rắn khi tọa độ của đầu rắn trùng với tọa độ của một đốt trên thân (từ đốt thứ 3 trở đi).
Va chạm được kiểm tra bằng cách so sánh tọa độ đầu rắn với từng đốt trên thân.
Khi va chạm xảy ra, trò chơi kết thúc (phát âm thanh "crash" và hiển thị màn hình "Game Over"). 5. Tóm tắt logic của con rắn
Tạo con rắn
Con rắn bắt đầu với 1 đốt, nằm ở vị trí (40, 40) trên màn hình.
Hướng ban đầu là "xuống".
Di chuyển
Đầu rắn di chuyển một bước (40 pixel) theo hướng hiện tại (trái, phải, lên, xuống).
Các đốt sau "theo đuôi" bằng cách di chuyển đến vị trí của đốt trước đó.
Quá trình này lặp lại liên tục (20 lần mỗi giây, do time.sleep(.05)), tạo cảm giác con rắn trườn.
Tăng kích thước
Khi ăn mồi, độ dài rắn tăng lên 1.
Thêm một đốt mới vào cuối thân rắn (với tọa độ tạm -1).
Trong lần di chuyển tiếp theo, đốt mới sẽ tự động "theo đuôi" và lấy vị trí của đốt cuối cùng trước đó.
Tự ăn chính mình
Đầu rắn va chạm với thân rắn khi tọa độ của đầu trùng với tọa độ của một đốt trên thân (từ đốt thứ 3 trở đi).
Khi va chạm xảy ra, trò chơi kết thúc, phát âm thanh "crash" và hiển thị màn hình "Game Over". 6. Hình dung tổng thể
Hãy tưởng tượng con rắn như một đoàn tàu:

Đầu rắn là đầu tàu, luôn đi trước và quyết định hướng đi (trái, phải, lên, xuống).
Thân rắn là các toa tàu, luôn đi theo đầu tàu bằng cách di chuyển đến vị trí của toa trước đó.
Khi con rắn ăn mồi, một toa tàu mới được thêm vào cuối đoàn tàu.
Nếu đầu tàu quay lại và đâm vào một toa tàu (tức là đầu rắn chạm vào thân), đoàn tàu "tai nạn" và trò chơi kết thúc.
