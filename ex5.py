raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; M0u-vn-24-003 "

choice = ""
while choice != "4":
    choice = input('''\n
        ====== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG ======
        1. Hiển thị chuỗi mã vạch gốc
        2. Giải mã, làm sạch và in báo cáo kiểm kê
        3. Tra cứu nhanh theo đuôi Serial
        4. Thoát chương trình
        ===============================================
        Nhập lựa chọn của bạn (1-4):
    ''')

    match choice:
        case "1":
            print("\n*** Chức năng 1: Hiển thị dữ liệu gốc")
            print(raw_batch)

        case "2":
            print("\n*** Chức năng 2: Giải mã, làm sạch và in báo cáo kiểm kê")
            
            product_list = raw_batch.split(";")
            
            total_valid_products = 0
            total_products = 0
            
            print("\n" + "="*85)
            print(f"'MÃ SP' | 'XUẤT XỨ' | 'NĂM SX' | 'SERIAL' | 'TRẠNG THÁI'")
            print("-"*85)
            
            for item in product_list:
                if item.strip() == "":
                    continue
                    
                total_products += 1 
                
                clean_item = item.strip().upper()
                
                parts = clean_item.split("-")
                
                product_type = parts[0]
                country = parts[1]
                raw_year = parts[2]
                serial = parts[3]
                
                full_year = "20" + raw_year
                
                if serial.isdigit() == True:
                    status = "Pass"
                    total_valid_products += 1  
                else:
                    status = "Lỗi Serial - Reject"
                
                print(f"{product_type} | {country} | {full_year} | {serial} | {status}")
                
            print()
            print(f"Đã giải mã thành công {total_valid_products} sản phẩm hợp lệ / Tổng số {total_products} sản phẩm.")

        case "3":
            print("\n*** Chức năng 3: Tra cứu theo đuôi Serial")
            search_serial = input("Nhập 2 số cuối của Serial cần tìm: ")
            
            search_serial_clean = search_serial.strip()
            
            product_list = raw_batch.split(";")
            is_found = False  
            
            for item in product_list:
                if item.strip() == "":
                    continue
                    
                clean_item = item.strip().upper()
                parts = clean_item.split("-")
                serial = parts[3]
                
                serial_tail = serial[-2:]
                
                if serial_tail == search_serial_clean:
                    product_type = parts[0]
                    country = parts[1]
                    full_year = "20" + parts[2]
                    
                    status = "Pass" if serial.isdigit() else "Lỗi Serial - Reject"
                    
                    print("\nThông tin sản phẩm phù hợp được tìm thấy:")
                    print(f"- Mã loại SP : {product_type}")
                    print(f"- Quốc gia   : {country}")
                    print(f"- Năm sản xuất: {full_year}")
                    print(f"- Số Serial  : {serial}")
                    print(f"- Trạng thái : {status}")
                    is_found = True 
            if is_found == False:
                print("Thông báo: không tìm thấy sản phẩm phù hợp")
        case "4":
            print("Đóng ca kiểm kho. Chào tạm biệt!")
        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")