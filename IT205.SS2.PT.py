# PHÂN TÍCH & ĐỀ XUẤT GIẢI PHÁP
# Input:
# - age (Tuổi bệnh nhân) -> int
# - blood_pressure (Huyết áp tâm thu) -> int
# - blood_sugar (Đường huyết) -> int
# Điều kiện y khoa:
# - age < 75
# - blood_pressure từ 90 -> 140
# - blood_sugar < 150
# Output:
# - "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# hoặc
# - "TỪ CHỐI PHẪU THUẬT"
# hoặc
# - "Dữ liệu nhập vào không hợp lệ"

# GIẢI PHÁP 1: GỘP ĐIỀU KIỆN (FLAT LOGIC)
# Ý tưởng: Dùng toán tử AND để gộp tất cả điều kiện vào 1 câu lệnh if.
# Ví dụ: if age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150
# Ưu điểm:
# - Code ngắn gọn
# - Ít thụt lề
# - Dễ viết
# Nhược điểm:
# - Không biết bệnh nhân trượt điều kiện nào
# - Thông báo lỗi chung chung
# - Khó mở rộng khi nghiệp vụ phức tạp

# GIẢI PHÁP 2: ĐIỀU KIỆN LỒNG NHAU (NESTED IF)
# Ý tưởng: Kiểm tra từng điều kiện theo từng bước bằng if lồng nhau.
# Quy trình:
# 1. Kiểm tra tuổi
# 2. Kiểm tra huyết áp
# 3. Kiểm tra đường huyết
# Ưu điểm:
# - Báo lỗi chi tiết từng nguyên nhân
# - Phù hợp hệ thống y khoa
# - Dễ bảo trì và mở rộng
# Nhược điểm:
# - Code dài hơn
# - Nhiều cấp thụt lề

# SO SÁNH HAI GIẢI PHÁP
# Flat Logic:
# - Ngắn gọn
# - Dễ đọc
# - Thông báo lỗi chưa chi tiết

# Nested If:
# - Code dài hơn
# - Nhiều if lồng nhau
# - Thông báo lỗi rõ ràng và hữu ích hơn

# CHỐT GIẢI PHÁP
# Chọn: Nested If
# Lý do:
# - Hệ thống y khoa cần biết chính xác nguyên nhân bị từ chối.
# - Điều dưỡng dễ xử lý tình huống hơn.
# - Dễ mở rộng thêm điều kiện trong tương lai.
# Trade-off:
# Chấp nhận code dài hơn để đổi lấy:
# - tính rõ ràng
# - khả năng bảo trì
# - giá trị nghiệp vụ cao hơn

# Triển khai code và sửa lỗi 
print("===== HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT =====")

# Nhập dữ liệu
age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu(mmHg): "))
blood_sugar = int(input("Nhập đường huyết(md/dL): "))

# Kiểm tra dữ liệu âm
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("\nDữ liệu nhập vào không hợp lệ!")

else:
    # Kiểm tra điều kiện phẫu thuật
    if age < 75:

        if 90 <= blood_pressure <= 140:

            if blood_sugar < 150:
                print("\nĐỦ ĐIỀU KIỆN PHẪU THUẬT")

            else:
                print("\nTỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết quá cao")

        else:
            print("\nTỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp ngoài ngưỡng an toàn")

    else:
        print("\nTỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi vượt mức cho phép")