
total_laptop = 0
total_phone = 0
total_tablet = 0
list_product = []
name_product = ["Laptop", "Phone", "Tablet"]

while True:
    try:
        choice = int(input("""
    ---------- MENU ----------
    1. Xem báo cáo tồn kho
    2. Nhập kho
    3. Xuất kho 
    4. Cảnh báo hàng tồn kho thấp
    5. Thoát chương trình
    --------------------------
    Mời bạn nhập lựa chọn: """))
        
        if choice == 5:
            print("Tạm biệt! Hẹn gặp lại.")
            break
            
    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu số!")
        continue

    match choice:
        case 1:
            print(f"\n--- BÁO CÁO TỒN KHO ---")
            print(f"Laptop: {total_laptop}")
            print(f"Phone:  {total_phone}")
            print(f"Tablet: {total_tablet}")
            print("-" * 23)

            list_product.append(total_laptop)
            list_product.append(total_phone)
            list_product.append(total_tablet)

            for name, quantity in zip(name_product, list_product):
                print(f"{name:<20} : ", end="")
                print("*" * quantity)


        case 2:
            while True:
                try:
                    choice_v2 = int(input("""
------- BẠN MUỐN NHẬP HÀNG NÀO -------
1. Laptop
2. Phone
3. Tablet
4. Quay lại Menu chính
--------------------------------------
Mời bạn: """))
                    if choice_v2 == 4:
                        break
                    if choice_v2 not in (1, 2, 3):
                        print("Vui lòng nhập sản phẩm hợp lệ!")
                        continue
                    
                    match choice_v2:
                        case 1:
                            quantity_laptop = int(input("Nhập số lượng laptop cần nhập: "))
                            total_laptop += quantity_laptop
                        case 2:
                            quantity_phone = int(input("Nhập số lượng phone cần nhập: "))
                            total_phone += quantity_phone
                        case 3:
                            quantity_tablet = int(input("Nhập số lượng tablet cần nhập: "))
                            total_tablet += quantity_tablet
                    
                    print("Nhập kho thành công!")
                    break
                except ValueError:
                    print("Vui lòng sản phẩm hợp lệ!")

        case 3:
            while True:
                try:
                    choice_v3 = int(input("""
------- BẠN MUỐN XUẤT HÀNG NÀO -------
1. Laptop
2. Phone
3. Tablet
4. Quay lại Menu chính
--------------------------------------
Mời bạn: """))
                    if choice_v3 == 4:
                        break
                    if choice_v3 not in (1, 2, 3):
                        print("Vui lòng nhập sản phẩm hợp lệ!")
                        continue
                    
                    match choice_v3:
                        case 1:
                            quantity_laptop_out = int(input("Nhập số lượng laptop cần xuất: "))
                            if quantity_laptop_out <= total_laptop:
                                total_laptop -= quantity_laptop_out
                            else:
                                print("Không đủ hàng trong kho để xuất!")
                        case 2:
                            quantity_phone_out = int(input("Nhập số lượng phone cần xuất: "))
                            if quantity_phone_out <= total_phone:
                                total_phone -= quantity_phone_out 
                            else:
                                print("Không đủ hàng trong kho để xuất!")
                        case 3:
                            quantity_tablet_out = int(input("Nhập số lượng tablet cần xuất: "))
                            if quantity_tablet_out <= total_tablet:
                                total_tablet -= quantity_tablet_out 
                            else:
                                print("Không đủ hàng trong kho để xuất!")
                    
                    print("Xuất kho thành công!")
                    break
                except ValueError:
                    print("Vui lòng nhập số lượng hợp lệ!")

        case 4:
            print("\n--- CẢNH BÁO TỒN KHO THẤP ---")
            if total_laptop < 10: 
                print(f"[CẢNH BÁO]: Laptop sắp hết chỉ còn {total_laptop} sản phẩm")
            if total_phone < 10: 
                print(f"[CẢNH BÁO]: Phone sắp hết chỉ còn {total_phone} sản phẩm")
            if total_tablet < 10: 
                print(f"[CẢNH BÁO]: Tablet sắp hết chỉ còn {total_tablet} sản phẩm")
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")