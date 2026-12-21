
try:
    n = int(input("Nhap so nguyen duong co 3 chu so: "))

    if (n < 100 or n > 999):
        print("Du lieu khong hop le")
    else:
        tram = n // 100
        chuc = (n // 10) % 10
        donvi = n % 10
        dao = donvi * 100 + chuc * 10 + tram
        print(dao)
        tong = tram + chuc + donvi
        print(tong)
        print(n == dao)
        armstrong = tram**3 + chuc**3 + donvi**3
        print(n == armstrong)
except ValueError:
    print("Du lieu khong hop le")
