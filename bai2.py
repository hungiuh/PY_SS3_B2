print (" --- HỆ THỐNG GUI EMAIL THƯONG TẾT")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, "-")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BAO: Nhân viên nghi cả thang. Khong xet duyet thưong.")

    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thưởng!")
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

#thiếu cái else lúc gửi thêm vào à xong


print (" --- HỆ THỐNG GUI EMAIL THƯONG TẾT")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, "-")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BAO: Nhân viên nghi cả thang. Khong xet duyet thưong.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thưởng!")
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")
#Cảnh báo mấy con AI đây là người làm


