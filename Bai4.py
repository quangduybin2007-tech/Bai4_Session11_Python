# Khởi tạo danh sách sản phẩm mặc định trong hệ thống Yody
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]


def display_menu():
    """Hiển thị menu chức năng của hệ thống"""
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    print("=" * 43)


# Vòng lặp chính điều phối ứng dụng (Main Loop)
while True:
    display_menu()
    choice_input = input("Vui lòng nhập lựa chọn của bạn (1-5): ").strip()

    # Bẫy 5 — Người dùng nhập sai lựa chọn menu (Nhập chữ, ký tự đặc biệt)
    try:
        choice = int(choice_input)
    except ValueError:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')
        continue

    if choice < 1 or choice > 5:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')
        continue

    # Xử lý các chức năng dựa trên lựa chọn hợp lệ
    if choice == 1:
        print("\n--- DANH SÁCH SẢN PHẨM HIỆN TẠI ---")
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                # Tính toán trạng thái dựa trên số lượng tồn kho thực tế
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == 2:
        print("\n--- BÁN SẢN PHẨM CHO KHÁCH HÀNG ---")
        raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
        raw_qty = input("Nhập số lượng khách mua: ").strip()

        # Bẫy 1 — Chuẩn hóa mã sản phẩm
        clean_id = raw_id.strip().upper()

        # Bẫy 2 — Kiểm tra sản phẩm có tồn tại trong hệ thống hay không
        target_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                target_product = product
                break

        if target_product is None:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue

        # Bẫy 3 — Kiểm tra số lượng mua có phải số nguyên dương hay không
        try:
            buy_qty = int(raw_qty)
            if buy_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
        except ValueError:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue

        # Bẫy 4 — Kiểm tra số lượng mua vượt quá lượng hàng tồn kho hiện có
        if buy_qty > target_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue

        # Tiến hành trừ kho, tăng lượng hàng đã bán và xuất hóa đơn
        target_product["quantity"] -= buy_qty
        target_product["sold"] += buy_qty
        total_payment = buy_qty * target_product["price"]
        print(f"[THÀNH CÔNG] Đã bán {buy_qty} {target_product['product_name']}.")
        print(f"Tổng tiền khách cần thanh toán: {total_payment} VND")

    elif choice == 3:
        print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")
        raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        raw_qty = input("Nhập số lượng nhập thêm: ").strip()

        # Bẫy 1 — Chuẩn hóa mã sản phẩm nhập kho
        clean_id = raw_id.strip().upper()

        # Bẫy 2 — Kiểm tra mã sản phẩm tồn tại
        target_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                target_product = product
                break

        if target_product is None:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue

        # Bẫy 3 — Kiểm tra số lượng nhập kho hợp lệ
        try:
            add_qty = int(raw_qty)
            if add_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
        except ValueError:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue

        # Thực hiện cộng dồn lượng hàng nhập vào kho
        target_product["quantity"] += add_qty
        print(f"[THÀNH CÔNG] Đã nhập thêm {add_qty} sản phẩm vào mã {clean_id}.")
        print(f"Tồn kho hiện tại của {target_product['product_name']}: {target_product['quantity']}")

    elif choice == 4:
        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        total_revenue = 0
        total_all_sold = 0
        max_sold_qty = -1
        best_selling_product = ""

        # Duyệt qua danh sách để tính toán chỉ số doanh thu
        for index, product in enumerate(product_list, start=1):
            product_revenue = product["price"] * product["sold"]
            total_revenue += product_revenue
            total_all_sold += product["sold"]

            print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}")

            # Tìm sản phẩm có số lượng bán ra cao nhất
            if product["sold"] > max_sold_qty:
                max_sold_qty = product["sold"]
                best_selling_product = product["product_name"]

        print("-" * 43)
        # Bẫy 5 (Bổ sung bẫy nghiệp vụ) — Kiểm tra trường hợp chưa có sản phẩm nào được bán ra
        if total_all_sold == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"Tổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_selling_product}")

    elif choice == 5:
        print("\nThoát chương trình.")
        break