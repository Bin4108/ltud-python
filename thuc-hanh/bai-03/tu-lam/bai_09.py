so_gio = int(input("Nhập số giờ: "))

if (so_gio <= 0):
    print("Số giờ không hợp lệ")
elif (so_gio <= 2):
    print(5000)
else:
    tien = 5000 + (so_gio - 2) * 2000
    print(tien)
