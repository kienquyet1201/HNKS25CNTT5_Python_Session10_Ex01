cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("--------------SHOPEE CART MANAGEMENT SYSTEM-------------")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    choice = input("Mời bạn chọn chức năng (1-5): ")
    if choice == "1":
        print("--- CHI TIẾT GIỎ HÀNG ---")
        if len(cart_items) == 0:
            print("Giỏ hàng đang trống.")
        else:
            print(
                f"{'STT':<5}{'Mã SP':<10}{'Tên sản phẩm':<25}"
                f"{'SL':<8}{'Đơn giá':<15}{'Thành tiền'}"
            )
            total_quantity = 0
            total_money = 0
            for index, item in enumerate(cart_items, start=1):
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]

                amount = quantity * price

                total_quantity += quantity
                total_money += amount

                print(
                    f"{index:<5}{product_id:<10}{product_name:<25}"
                    f"{quantity:<8}{price:<15,}{amount:,}"
                )

            print("-" * 70)
            print(f"Tổng số lượng sản phẩm: {total_quantity}")
            print(f"Tổng tiền thanh toán: {total_money:,}đ")
    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")
        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Lỗi: Số lượng hoặc đơn giá không hợp lệ.")
                continue

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if not found:
                cart_items.append(
                    [product_id, product_name, quantity, price]
                )
                print("Đã thêm sản phẩm mới.")

        except ValueError:
            print("Vui lòng nhập số hợp lệ.")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần cập nhật: ")

        try:
            new_quantity = int(
                input("Nhập số lượng mới: ")
            )

            if new_quantity <= 0:
                print("Lỗi: Số lượng phải lớn hơn 0.")
                continue
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print("Cập nhật thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        except ValueError:
            print("Vui lòng nhập số hợp lệ.")
    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Đã xóa sản phẩm khỏi giỏ hàng.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
    elif choice == "5":
        print("Thoát chương trình...")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")