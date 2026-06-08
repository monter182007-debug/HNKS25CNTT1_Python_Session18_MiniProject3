def input_price():
    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): ").strip())
            if price > 0:
                return price
            print("[Lỗi]: Giá trị đơn hàng phải là số nguyên lớn hơn 0!")
        except ValueError:
            print("[Lỗi]: Định dạng không hợp lệ, vui lòng nhập một số nguyên!")

def display_orders(orders):
    print("\n--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")
    if not orders:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return
        
    print(f"{'MÃ ĐƠN':<8} | {'TÊN ĐẠI LÝ':<20} | {'GIÁ TRỊ (VND)':<14} | {'TRẠNG THÁI'}")
    print("-" * 60)
    for order in orders:
        print(f"{order['id']:<8} | {order['name']:<20} | {order['price']:<14,} | {order['status']}")
    print("-" * 60)

def add_order(orders):
    print("\n--- TẠO MỚI ĐƠN HÀNG ---")
    while True:
        id_input = input("Nhập mã đơn hàng: ").strip()
        order_id = id_input.upper()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
            
        is_duplicate = False
        for order in orders:
            if order["id"] == order_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            continue
        else:
            break
            
    while True:
        name_input = input("Nhập tên đại lý: ").strip()
        if not name_input:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        agency_name = " ".join(name_input.split()).title()
        break
        
    price = input_price()
    
    new_order = {
        "id": order_id,
        "name": agency_name,
        "price": price,
        "status": "Unpaid"
    }
    orders.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

def update_payment_status(orders):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    if not orders:
        print("Hệ thống chưa có dữ liệu đơn hàng!")
        return
        
    search_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
    if not search_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return
        
    target_order = None
    for order in orders:
        if order["id"] == search_id:
            target_order = order
            break
            
    if target_order is None:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {search_id}! (ERR-01)")
        return
        
    print(f"Tìm thấy đơn hàng của: {target_order['name']} (Giá trị: {target_order['price']:,})")
    
    if target_order["status"] == "Paid":
        print(f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
    else:
        target_order["status"] = "Paid"
        print(f"[Thành công]: Đơn hàng {search_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")

def calculate_financial_report(orders):
    total_revenue = 0
    for order in orders:
        if order["status"] == "Paid":
            total_revenue = total_revenue + order["price"]
            
    if total_revenue >= 100000000:
        discount_rate = 5
    else:
        discount_rate = 0
        
    discount_amount = int(total_revenue * (discount_rate / 100))
    return (total_revenue, discount_rate, discount_amount)

def main():
    order_management = [
        {"id": "HD001", "name": "Dai Ly Hoang Long", "price": 45000000, "status": "Paid"},
        {"id": "HD002", "name": "Tap Hoa Minh Thu", "price": 15000000, "status": "Unpaid"}
    ]
    
    while True:
        print("\n============ QUẢN LÝ ĐƠN HÀNG - AGENT ORDER ============")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("========================================================")
        
        try:
            choice_input = input("Chọn chức năng (1-5): ").strip()
            if not choice_input:
                print("Vui lòng nhập một số từ 1 đến 5!")
                continue
            choice = int(choice_input)
        except ValueError:
            print("[Lỗi]: Định dạng lựa chọn sai, vui lòng nhập lại số nguyên!")
            continue
            
        if choice == 1:
            display_orders(order_management)
        elif choice == 2:
            add_order(order_management)
        elif choice == "2":
            pass
        elif choice == 3:
            update_payment_status(order_management)
        elif choice == 4:
            print("\n--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
            revenue, rate, discount = calculate_financial_report(order_management)
            print(f"* Tổng doanh thu thực tế (Đã thanh toán): {revenue:,} VND")
            print(f"* Tỷ lệ chiết khấu áp dụng: {rate}%")
            print(f"* Số tiền chiết khấu đại lý nhận lại: {discount:,} VND")
            print("-" * 45)
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm!\n[Chương trình kết thúc]")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại số từ 1 đến 5!")

main()