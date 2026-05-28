branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False] 

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4):
"""))
    match choice:
        case 1:
            print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print("Tên Cơ Sở                 | Doanh Thu   | Trạng Thái")
            print("------------------------------------------------------")

            total_daily_revenues = 0

            for index in range(len(branch_names)):
                if target_achieved[index]:
                    status = "Đạt"
                else:
                    status = "Không Đạt"

                print(f"{branch_names[index]} | {daily_revenues[index]} | {status}")

                total_daily_revenues += daily_revenues[index]

            print("------------------------------------------------------")
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_daily_revenues} VND")
        
        case 2:
            # tìm doanh thu lớn nhất và nhỏ nhất
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            # tìm vị trí index max , min
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            # lấy tên chi nhánh theo index
            max_branch = branch_names[max_index]
            min_branch = branch_names[min_index]
            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            print(f"- Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenue} VND)")
            print(f"- Cơ sở có doanh thu THẤP NHẤT: {min_branch} ({min_revenue} VND)")

        case 3:
            print("\n--- DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU ---")

            # tạo danh sách rỗng
            failed_branches = []

            # duyệt qua tất cả chi nhánh
            for index in range(len(branch_names)):
                if target_achieved[index] == False:
                    failed_branches.append(branch_names[index])

            # kiểm tra và hiển thị kết quả
            if failed_branches:
                print(failed_branches)
            else:
                print("Tất cả cơ sở đạt chỉ tiêu")
        case 4:
            print("Đã thoát chương trình!")
            break
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4!")