ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi = float(input("Nhập chi phí khám: "))

if ten == "":
    print("Tên không được để trống")
elif nam_sinh < 1900:
    print("Năm sinh không hợp lệ")
elif so_ngay_benh < 0:
    print("Số ngày bị bệnh không hợp lệ")
elif nhiet_do < 30 or nhiet_do > 45:
    print("Nhiệt độ không hợp lệ")
elif chi_phi <= 0:
    print("Chi phí khám không hợp lệ")

else:
    phu_phi = chi_phi * 0.1
    tong_chi_phi = chi_phi + phu_phi

    if nhiet_do > 38 and so_ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"
    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    print(f"Tên: {ten}")
    print(f"Nhiệt độ: {nhiet_do} °C")
    print(f"Số ngày bệnh: {so_ngay_benh}")
    print(f"Tình trạng: {tinh_trang}")
    print(f"Tổng chi phí: {tong_chi_phi:.1f} VND")
    print(f"Mức chi phí: {muc_chi_phi}")