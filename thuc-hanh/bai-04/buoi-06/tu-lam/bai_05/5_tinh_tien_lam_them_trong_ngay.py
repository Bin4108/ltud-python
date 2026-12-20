def tinh_luong(so_gio, don_gia, he_so_tang_ca=1.5):

    def tinh_tien_tang_ca(gio_tang_ca):
        return gio_tang_ca * don_gia * he_so_tang_ca

    if so_gio <= 8:
        tien_gio_thuong = so_gio * don_gia
        gio_tang_ca = 0
    else:
        tien_gio_thuong = 8 * don_gia
        gio_tang_ca = so_gio - 8

    tien_tang_ca = tinh_tien_tang_ca(gio_tang_ca)

    tong_tien = tien_gio_thuong + tien_tang_ca

    return tien_gio_thuong, tien_tang_ca, tong_tien


so_gio = float(input("Nhap so gio lam: "))
don_gia = float(input("Nhap don gia moi gio: "))

tien_thuong, tien_tang_ca, tong_tien = tinh_luong(so_gio, don_gia)

print(f"{tien_thuong:.0f}")
print(f"{tien_tang_ca:.0f}")
print(f"{tong_tien:.0f}")
