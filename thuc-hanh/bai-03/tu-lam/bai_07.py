so_tuoi = int(input("Vui lòng nhập số tuổi: "))
if(so_tuoi<0):
    print("Tuổi không hợp lệ")
elif(so_tuoi >= 0 and so_tuoi <=5 or so_tuoi >= 65):
    print("Vé ưu tiên")
else:
    print("Vé thường")