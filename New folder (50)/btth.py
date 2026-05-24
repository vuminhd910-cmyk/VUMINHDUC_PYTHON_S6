qty_laptop = 0
qty_phone = 0
qty_tablet = 0

LOW_STOCK_THRESHOLD = 10

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO CÔNG NGHỆ ---")
    print("1. Xem báo cáo tồn kho hiện tại (Biểu đồ *)")
    print("2. Thực hiện Nhập kho")
    print("3. Thực hiện Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    print("--------------------------------------")
    
    choice = input("Vui lòng chọn chức năng (0-4): ")
    
    if choice not in ["0", "1", "2", "3", "4"]:
        print("❌ Lựa chọn không hợp lệ! Vui lòng chọn lại từ 0 đến 4.")
        continue  

    if choice == "0":
        print(" Đã thoát hệ thống quản lý kho. Tạm biệt! ")
        break # Thoát khỏi vòng lặp while True để kết thúc chương trình
        
    elif choice == "1":
        print("\n📊 BÁO CÁO TỒN KHO HIỆN TẠI:")
        
        print(f"- Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print()
        
        print(f"- Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print()
        
        print(f"- Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == "2":
        print("\n--- NHẬP KHO ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item_choice = input("Chọn loại hàng muốn nhập (1-3): ")
        
        if item_choice not in ["1", "2", "3"]:
            print(" Loại hàng không hợp lệ! Hủy thao tác nhập kho.")
            continue
            
        
        while True:
            qty_input = int(input("Nhập số lượng muốn nhập kho: "))
            if qty_input >= 0:
                break 
            else:
                print(" Số lượng nhập không được âm (< 0). Vui lòng nhập lại!")
                
        if item_choice == "1":
            qty_laptop += qty_input
            print(f" Đã nhập thành công {qty_input} Laptop vào kho.")
        elif item_choice == "2":
            qty_phone += qty_input
            print(f" Đã nhập thành công {qty_input} Phone vào kho.")
        elif item_choice == "3":
            qty_tablet += qty_input
            print(f" Đã nhập thành công {qty_input} Tablet vào kho.")

   
    elif choice == "3":
        print("\n--- XUẤT KHO ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item_choice = input("Chọn loại hàng muốn xuất (1-3): ")
        
        if item_choice not in ["1", "2", "3"]:
            print("❌ Loại hàng không hợp lệ! Hủy thao tác xuất kho.")
            continue
            
        while True:
            qty_output = int(input("Nhập số lượng muốn xuất kho: "))
            if qty_output >= 0:
                break
            else:
                print("❌ Số lượng xuất không được âm (< 0). Vui lòng nhập lại!")
                
      
        if item_choice == "1":
            if qty_output > qty_laptop:
                print(f" Thất bại: Không đủ hàng! (Yêu cầu: {qty_output}, Tồn kho hiện tại: {qty_laptop})")
            else:
                qty_laptop -= qty_output
                print(f" Đã xuất thành công {qty_output} Laptop.")
                
        elif item_choice == "2":
            if qty_output > qty_phone:
                print(f" Thất bại: Không đủ hàng! (Yêu cầu: {qty_output}, Tồn kho hiện tại: {qty_phone})")
            else:
                qty_phone -= qty_output
                print(f" Đã xuất thành công {qty_output} Phone.")
                
        elif item_choice == "3":
            if qty_output > qty_tablet:
                print(f" Thất bại: Không đủ hàng! (Yêu cầu: {qty_output}, Tồn kho hiện tại: {qty_tablet})")
            else:
                qty_tablet -= qty_output
                print(f" Đã xuất thành công {qty_output} Tablet.")

    
    elif choice == "4":
        print("\n CẢNH BÁO TỒN KHO THẤP (Dưới 5 sản phẩm):")
        has_warning = False 
        
        if qty_laptop < LOW_STOCK_THRESHOLD:
            print(f"🛑 Cảnh báo: Laptop đang ở mức báo động! Số lượng còn lại: {qty_laptop}")
            has_warning = True
            
        if qty_phone < LOW_STOCK_THRESHOLD:
            print(f"🛑 Cảnh báo: Phone đang ở mức báo động! Số lượng còn lại: {qty_phone}")
            has_warning = True
            
        if qty_tablet < LOW_STOCK_THRESHOLD:
            print(f"🛑 Cảnh báo: Tablet đang ở mức báo động! Số lượng còn lại: {qty_tablet}")
            has_warning = True
            
        if not has_warning:
            print("🟢 An toàn: Không có mặt hàng nào dưới mức tối thiểu.")  