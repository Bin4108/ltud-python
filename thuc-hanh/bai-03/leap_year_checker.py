nam = int(input("Vui lòng nhập năm: "))
nhuan = (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)
if(nhuan):
    print("Năm nhuận")
else:
    print("Không nhuận")