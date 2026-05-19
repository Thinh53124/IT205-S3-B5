"""
PHÂN TÍCH & ĐỀ XUẤT GIẢI PHÁP:
1. Phân tích Input:
- Dữ liệu nhập từ bàn phím (string)
- Cần ép kiểu sang:
  + str  : mã nhân viên, họ tên
  + float: lương, điểm KPI
  + int  : số năm kinh nghiệm

- Các trường dữ liệu:
  + employee_id
  + employee_name
  + current_salary
  + performance_score
  + experience_years

- Validation:
  + employee_id        : không được rỗng
  + employee_name      : không được rỗng
  + current_salary     : > 0
  + performance_score  : từ 1.0 → 5.0
  + experience_years   : >= 0


2. Phân tích Output:
- Hiển thị lỗi nếu nhập sai
- Bắt nhập lại đến khi hợp lệ
- Sau khi nhập thành công:
  + In Hồ sơ Nhân sự Điện tử
  + In Log hệ thống (type dữ liệu)
- Hỏi người dùng có muốn nhập tiếp không


3. Yêu cầu xử lý:
- Dùng vòng lặp while để validation
- Có vòng lặp ngoài để nhập nhiều nhân viên
- Không cho phép lưu dữ liệu sai


4. Đề xuất giải pháp:

Giải pháp:
- Dùng while True + break

Cách làm:
- Mỗi field sẽ có vòng lặp kiểm tra riêng
- Nếu dữ liệu sai:
  + báo lỗi
  + continue nhập lại
- Nếu đúng:
  + break sang field tiếp theo

Ưu điểm:
- Dễ hiểu
- Dễ bảo trì
- Phù hợp CLI Application

Nhược điểm:
- Nhiều vòng lặp lồng nhau

5. Chốt lựa chọn:
- Chọn giải pháp while True + break

Lý do:
- Đơn giản
- Rõ ràng
- Phổ biến trong thực tế
- Phù hợp người mới học Python

"""

# KIOSK HR SYSTEM
print("===============KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI===============")

while True:
    print("\n[Nhập thông tin nhân viên]")
    # EMPLOYEE ID
    while True:
        employee_id = input("1. Enter Employee ID (VD: DEV01): ").strip()

        if employee_id == "":
            print("[!] LỖI: Employee ID không được để trống.")
            continue
        else:
            break

    # EMPLOYEE NAME
    while True:
        employee_name = input("2. Enter Full Name: ").strip()

        if employee_name == "":
            print("[!] LỖI: Họ tên không được để trống.")
            continue
        else:
            break

    # CURRENT SALARY
    while True:
        try:
            current_salary = float(
                input("3. Enter Current Salary in VND (Number > 0): ")
            )

            if current_salary <= 0:
                print("[!] LỖI: Lương không thể là số âm hoặc bằng 0.")
                continue
            else:
                break

        except:
            print("[!] LỖI: Vui lòng nhập số hợp lệ.")

    # PERFORMANCE SCORE
    while True:
        try:
            performance_score = float(
                input("4. Enter Performance Score (1.0 to 5.0): ")
            )
            if performance_score < 1.0 or performance_score > 5.0:
                print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
                continue
            else:
                break
        except:
            print("[!] LỖI: Vui lòng nhập số hợp lệ.")

    # EXPERIENCE YEARS
    while True:
        try:
            experience_years = int(
                input("5. Enter Year of Experience (Integer >= 0): ")
            )

            if experience_years < 0:
                print("[!] LỖI: Số năm kinh nghiệm không được âm.")
                continue
            else:
                break

        except:
            print("[!] LỖI: Vui lòng nhập số nguyên hợp lệ.")

    # HỒ SƠ NHÂN SỰ ĐIỆN TỬ
    print("========================E-PROFILE CẬP NHẬT========================")
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary:,.0f} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    # SYSTEM LOG
    print("========================IT SYSTEM LOG========================")
    print(f"employee_id        | {type(employee_id)}")
    print(f"employee_name      | {type(employee_name)}")
    print(f"current_salary     | {type(current_salary)}")
    print(f"performance_score  | {type(performance_score)}")
    print(f"experience_years   | {type(experience_years)}")
    print("-" * 50)

    # HỎI NHẬP TIẾP
    continue_program = input(
        "Do you want to enter another employee? (y/n): "
    ).lower()

    if continue_program != "y":
        print("Đang tắt kiosk... Tạm biệt!")
        break