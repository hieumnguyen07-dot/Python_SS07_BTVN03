raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
cleaned_employees = []

def normalize_data(raw_str):
    """Hàm xử lý tách chuỗi và chuẩn hóa toàn bộ dữ liệu nhân sự."""
    normalized_list = []
    raw_employees = raw_str.split("|")    
    for emp_data in raw_employees:
        fields = emp_data.split(";")
        if len(fields) == 4:
            emp_id = fields[0].strip().upper()
            name = fields[1].strip().title()
            dept = fields[3].strip().upper()
            raw_phone = fields[2].strip().replace("-", "")
            
            if raw_phone.isdigit():
                phone = "******" + raw_phone[6:]
            else:
                phone = "Invalid Format"
            emp_dict = {
                "id": emp_id,
                "name": name,
                "phone": phone,
                "dept": dept
            }
            normalized_list.append(emp_dict)
            
    return normalized_list


while True:
    print("\n" + "="*10 + " HỆ THỐNG QUẢN LÝ NHÂN SỰ " + "="*10)
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=" * 46)
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print("\n--- CHUỖI DỮ LIỆU GỐC TRÊN CRM ---")
        print(raw_data)
        
    elif choice == "2":
        print("\n--- ĐANG TIẾN HÀNH CHUẨN HÓA DỮ LIỆU... ---")
        cleaned_employees = normalize_data(raw_data)
        
        print("\n" + "-"*65)
        print(f"{'MÃ NV':<12} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
        print("-"*65)
        
        for emp in cleaned_employees:
            print(f"{emp['id']:<12} | {emp['name']:<20} | {emp['phone']:<15} | {emp['dept']:<10}")
        print("-"*65)

    elif choice == "3":
        if not cleaned_employees:
            print("\n[!] Hệ thống lưu trữ trống. Vui lòng chạy Chức năng 2 để chuẩn hóa dữ liệu trước!")
            continue
            
        print("\n--- TÌM KIẾM NHÂN VIÊN ---")
        search_input = input("Nhập mã ID nhân viên cần tìm: ")
        
        search_id_clean = search_input.strip().upper()
        
        found = False
        for emp in cleaned_employees:
            if emp['id'] == search_id_clean:
                print("\n[+] ĐÃ TÌM THẤY NHÂN VIÊN:")
                print(f" -> Mã nhân viên: {emp['id']}")
                print(f" -> Họ và tên:   {emp['name']}")
                print(f" -> Số điện thoại: {emp['phone']}")
                print(f" -> Phòng ban:   {emp['dept']}")
                found = True
                break
                
        if not found:
            print("\n[-] Không tìm thấy nhân viên.")
            
    elif choice == "4":
        print("\nThoát chương trình. Hẹn gặp lại!")
        break
        
    else:
        print("\n[!] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")