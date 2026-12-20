from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

a = float(input("Nhap diem thu nhat: "))
b = float(input("Nhap diem thu hai: "))
c = float(input("Nhap diem thu ba: "))

diem_tb = tinh_trung_binh(a, b, c)

ket_qua = xep_loai(diem_tb)

print(f"{diem_tb:.2f}")
print(ket_qua)