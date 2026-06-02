sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""
order_code = ""

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA ĐƠN GIAO HÀNG GRABEXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")
    
    choice_input = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ! Vui lòng nhập một số nguyên từ 1 đến 5.")
        continue
        
    choice = int(choice_input)
    
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ! Vui lòng chọn trong khoảng từ 1 đến 5.")
        continue
        
    if choice == 1:
        input_sender_name = input("Nhập tên người gửi: ")
        input_sender_phone = input("Nhập số điện thoại người gửi: ")
        input_pickup_address = input("Nhập địa chỉ lấy hàng: ")
        input_receiver_name = input("Nhập tên người nhận: ")
        input_receiver_phone = input("Nhập số điện thoại người nhận: ")
        input_delivery_address = input("Nhập địa chỉ giao hàng: ")
        input_delivery_note = input("Nhập ghi chú giao hàng: ")
        
        if not input_sender_name.strip():
            print("Tên người gửi không được bỏ trống!")
            continue
        if not input_sender_phone.strip():
            print("Số điện thoại người gửi không được bỏ trống!")
            continue
        if not input_pickup_address.strip():
            print("Địa chỉ lấy hàng không được bỏ trống!")
            continue
        if not input_receiver_name.strip():
            print("Tên người nhận không được bỏ trống!")
            continue
        if not input_receiver_phone.strip():
            print("Số điện thoại người nhận không được bỏ trống!")
            continue
        if not input_delivery_address.strip():
            print("Địa chỉ giao hàng không được bỏ trống!")
            continue
        if not input_delivery_note.strip():
            print("Ghi chú giao hàng không được bỏ trống!")
            continue
            
        sender_name = input_sender_name.strip()
        sender_phone = input_sender_phone.strip()
        pickup_address = " ".join(input_pickup_address.strip().split())
        receiver_name = input_receiver_name.strip()
        receiver_phone = input_receiver_phone.strip()
        delivery_address = " ".join(input_delivery_address.strip().split())
        delivery_note = input_delivery_note.strip()
        
        word_count = len(delivery_note.split())
        
        print("\n--- BÁO CÁO THỐNG KÊ ĐƠN HÀNG ---")
        print(f"Tên người gửi chuẩn hóa: {sender_name.title()}")
        print(f"Tên người nhận chuẩn hóa: {receiver_name.title()}")
        print(f"Địa chỉ lấy hàng chuẩn hóa: {pickup_address}")
        print(f"Địa chỉ giao hàng chuẩn hóa: {delivery_address}")
        print(f"Ghi chú giao hàng: {delivery_note}")
        print(f"Độ dài ghi chú giao hàng: {len(delivery_note)}")
        print(f"Số lượng từ trong ghi chú giao hàng: {word_count}")
        print(f"Ghi chú giao hàng dạng chữ thường: {delivery_note.lower()}")
        print(f"Ghi chú giao hàng dạng chữ hoa: {delivery_note.upper()}")
        print("---------------------------------")
        
    elif choice == 2:
        input_order_code = input("Nhập mã đơn hàng cần chuẩn hóa: ")
        if not input_order_code.strip():
            print("Mã đơn hàng không được để trống!")
            continue
            
        raw_code = input_order_code.strip().upper()
        normalized_code = "-".join(raw_code.split())
        
        if not normalized_code.startswith("GRAB-"):
            normalized_code = "GRAB-" + normalized_code
            
        print(f"Mã đơn hàng ban đầu: \"{input_order_code}\"")
        print(f"Mã đơn hàng sau khi được chuẩn hóa: \"{normalized_code}\"")
        order_code = normalized_code
        
    elif choice == 3:
        if not sender_phone or not receiver_phone:
            print("Vui lòng nhập dữ liệu đơn hàng ở chức năng 1 trước!")
            continue
            
        if not sender_phone.isdigit() or len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ")
            continue
            
        if not receiver_phone.isdigit() or len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ")
            continue
            
        masked_sender = sender_phone[0:3] + "*****" + sender_phone[8:10]
        masked_receiver = receiver_phone[0:3] + "*****" + receiver_phone[8:10]
        
        print("\n--- KẾT QUẢ BẢO MẬT SỐ ĐIỆN THOẠI ---")
        print(f"SĐT người gửi: {masked_sender}")
        print(f"SĐT người nhận: {masked_receiver}")
        print("--------------------------------------")
        
    elif choice == 4:
        if not delivery_note:
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
        if search_keyword in delivery_note:
            occurrence_count = delivery_note.count(search_keyword)
            delivery_note = delivery_note.replace(search_keyword, replace_keyword)
            print(f"Số lần xuất hiện của từ khóa: {occurrence_count}")
            print(f"Ghi chú đơn hàng sau khi thay thế:\n{delivery_note}")
        else:
            print("Không tìm thấy từ khóa cần tìm trong ghi chú giao hàng.")
            
    elif choice == 5:
        print("Thoát chương trình")
        break