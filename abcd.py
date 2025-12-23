N = int(input("Nhập số lượng số nguyên N: "))

x = int(input("Nhập số thứ 1: "))
max_val = x
min_val = x
tong = x
dem_chan = 1 if x % 2 == 0 else 0

for i in range(2, N + 1):
    x = int(input(f"Nhập số thứ {i}: "))
    
    if x > max_val:
        max_val = x
    if x < min_val:
        min_val = x
    
    tong += x
    
    if x % 2 == 0:
        dem_chan += 1

print("Số lớn nhất:", max_val)
print("Số nhỏ nhất:", min_val)
print("Giá trị trung bình:", tong / N)
print("Số lượng số chẵn:", dem_chan)









