def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3

def du_dieu_kien(diem_1, diem_2, diem_3):
    dtb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
    return dtb >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3


diem_1 = float(input("Nhập điểm bài kiểm tra 1: "))
diem_2 = float(input("Nhập điểm bài kiểm tra 2: "))
diem_3 = float(input("Nhập điểm bài kiểm tra 3: "))

dtb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)

print(f"Điểm trung bình: {dtb:.2f}")

if du_dieu_kien(diem_1, diem_2, diem_3):
    print("Đạt")
else:
    print("Chưa đạt")