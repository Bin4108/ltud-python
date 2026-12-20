da_hoc = int(input("Nhap so phut da hoc: "))
muc_tieu = int(input("Nhap so phut muc tieu: "))

phan_tram = lambda da_hoc, muc_tieu: min(da_hoc / muc_tieu * 100, 100)

ket_qua = phan_tram(da_hoc, muc_tieu)

print(f"{ket_qua:.2f}%")