tien_hang = int(input("Nhập tiền hàng: "))
phi = 15000
tong_tien = tien_hang + phi
if(tien_hang < 0):
    print("Không hợp lệ")
elif(tien_hang <= 199999):
    print("Phí: ",phi)
    print("Tổng tiền: ",tong_tien)
elif(tien_hang >=200000):
    phi -= 15000
    tong_tien = tien_hang + phi
    print("Phí: ",phi)
    print("Tổng tiền: ",tong_tien)