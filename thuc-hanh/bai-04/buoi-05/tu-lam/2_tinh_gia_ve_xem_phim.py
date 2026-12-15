
def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc


tuoi = int(input("Nhập tuổi: "))
gia_moi = int(input("Nhập giá gốc mới:   "))


gia_ve_1 = tinh_gia_ve(tuoi)

gia_ve_2 = tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi)

print(f"{gia_ve_1:.0f}")
print(f"{gia_ve_2:.0f}")
