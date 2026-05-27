while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))
    if so_luong > 0:
        break

for i in range(so_luong):
    ten = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm: "))

    if so_ngay_lam < 0 or so_ngay_lam > 22:
        print("* Dữ liệu không hợp lệ")
        continue

    if so_ngay_lam == 0:
        print(f"{ten} nghỉ toàn bộ tháng")

    print(f"{ten}: ", end="")
    for j in range(so_ngay_lam):
        for k in range(1):
            print("*", end="")
    print()

    if so_ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")
