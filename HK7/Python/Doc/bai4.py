# mô-đun về time
import time
# các hàm quan trọng time
# lấy thời gian hiện tại dang timestampe(time.time())=> trả về giây kể từ epoch time
# (01-01-1970 00:00:00 UTC)
timestample=time.time()
print("Thời gian hiện tai",timestample)
# chuyển timestample thành thời gian đọc được(time.ctime())
print(time.ctime())
print(time.ctime(1739756152))
# dừng chương trình tại 1 khoảng thời gian time.sleep()
print("Chờ 3 giây.....")
time.sleep(3)
print("đã ngủ xong")
# lấy thời gian hiện tại dưới dạng struct_time(time.localtime())
t=time.localtime()
print("Năm:",t.tm_year)
print("Tháng",t.tm_mon)
print("Ngày:",t.tm_mday)
# chuyển struct_time thành chuỗi(time.strftime())
# time.strftime(format,time_obj) dùng để định dạng time
t=time.localtime()
format_time=time.strftime("%Y-%m-%d %H:%M:%S %A",t)
print("time khi đã định dạng:",format_time)
# format: %A: ngày trong tuần,%B: thấy đầy đủ
# chuyển đổi chuỗi thời gian thành struct_time(time.strptime())
time_string="17-02-2025 08:51:56"
time_obj=time.strptime(time_string,"%d-%m-%Y %H:%M:%S")
print("Time:",time_obj)
# đo thời gian chạy chương trình time.perf_counter()
start=time.perf_counter()
time.sleep(6)
end=time.perf_counter()
print(f"CHương trình chạy trong {end-start:.4f} giây")