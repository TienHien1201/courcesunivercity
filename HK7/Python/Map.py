# Exercises 69
# Nhậv vào chuỗi 
# Duyệt qua chuỗi
# check is Num vs isdigit, is text vs isalpha
# x = input("Nhập vào 1 chuỗi: ")
# Dem = 0
# for i in x:
#  if i.isdigit(): Dem += 1
#  elif(i.isalpha()): Dem += 1
# else: Dem += 1
# print ("countIsdigit: ", Dem)
# print ("countIsalpha: ", Dem)
# print ("countSpace: ", Dem)

# Exercises 70
# import re
# x = input("Nhập vào 1 chuỗi: ")
# print(re.findall(r"\d+",x))

# exercises 71
# v1: use formal
# arr = [5,6,77,45,22,12,24]
# newArr = []
# for i in arr:
#     if(i % 2 == 0):
#       newArr.append(i)
# print (newArr)
# # V2 use list comprehension đ
# newArr1 = [i for i in arr if(i % 2 == 0)]
# print (newArr1)

# Exercises 72
# newArr = []
# while(True):
#  arr = input("Nhập vào 1 mảng: ")
#  if arr:
#    newArr.append(arr)
#  else:
#   break 
# newArr72 = [i for i in newArr if(i != 24)]
# print (newArr72)