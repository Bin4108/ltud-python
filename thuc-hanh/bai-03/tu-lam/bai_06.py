so_gio = int(input("Vui lòng nhập số giờ: "))
so_sach = int(input("Vui lòng nhập số sách: "))

if(so_gio >= 8 and so_gio <= 16 and so_sach != 0):
    print("Mở quầy")
else:
    print("Chưa mở")