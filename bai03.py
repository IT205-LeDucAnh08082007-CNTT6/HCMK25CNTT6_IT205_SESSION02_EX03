# 1. PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# Phân tích Input/Output
# - Input:
#   + Họ và tên bệnh nhân: Chuỗi ký tự từ bàn phím.
#   + Tuổi của bệnh nhân: Chuỗi ký tự số từ bàn phím, cần chuyển sang kiểu số nguyên.
# - Output: In ra cảnh báo lỗi nếu dữ liệu rác, hoặc in ra Phiếu khám bệnh kèm kết quả phân luồng tương ứng với độ tuổi nếu dữ liệu hợp lệ.

# Đề xuất giải pháp
# - Sử dụng hàm input() kết hợp int() để nhận dữ liệu đầu vào.
# - Để xử lý bẫy họ tên trống hoặc toàn khoảng trắng, mình sẽ dùng phương thức strip() để loại bỏ các khoảng trắng thừa rồi kiểm tra xem chuỗi có rỗng hay không.
# - Dùng cấu trúc if-else lồng nhau: Khối if đầu tiên đóng vai trò như một "màng lọc" để check dữ liệu lỗi (tên rỗng hoặc tuổi ngoài khoảng từ 0 đến 150). Nếu dữ liệu sạch, khối else bên dưới mới tiến hành rẽ nhánh if-elif-else để phân luồng độ tuổi và in phiếu.

# Thiết kế thuật toán
# - Bước 1: Nhập Họ và tên bệnh nhân, xóa khoảng trắng thừa ở hai đầu bằng strip().
# - Bước 2: Nhập Tuổi bệnh nhân và ép kiểu sang số nguyên.
# - Bước 3: Kiểm tra tính hợp lệ của dữ liệu:
#   + Nếu (Tên bằng rỗng) HOẶC (Tuổi < 0) HOẶC (Tuổi > 150) -> In thông báo lỗi và dừng chương trình.
#   + Ngược lại (Dữ liệu hợp lệ) -> Chuyển sang Bước 4.
# - Bước 4: Xét các nhánh điều kiện tuổi để phân luồng:
#   + Nếu Tuổi < 6 -> Xếp loại ưu tiên Nhi.
#   + Nếu Tuổi >= 80 -> Xếp loại ưu tiên Lão khoa.
#   + Còn lại -> Xếp loại khám thường.
# - Bước 5: In Phiếu khám bệnh điện tử hoàn chỉnh ra màn hình.


# 2. TRIỂN KHAI CODE PYTHON

patient_name = input("Nhập họ và tên bệnh nhân: ").strip()
patient_age = int(input("Nhập tuổi của bệnh nhân: "))

if patient_name == "" or patient_age < 0 or patient_age > 150:
    print("\nLỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."


    print("\n---------------------------------------------")
    print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ            ")
    print("---------------------------------------------")
    print(" Họ và tên     :", patient_name)
    print(" Tuổi          :", patient_age)
    print(" Phân luồng    :", triage_result)
    print("---------------------------------------------")