cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n========== SHOPEE CART MANAGEMENT ==========")
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn (1-5): ")

    match choice:

        case "1":
            if len(cart_items) == 0:
                print("Giỏ hàng trống!")
                continue

            total_quantity = 0
            total_amount = 0

            print("\n===== CHI TIẾT GIỎ HÀNG =====")
            print("STT | Mã SP | Tên SP | SL | Đơn giá | Thành tiền")

            for index, (product_id, product_name, quantity, unit_price) in enumerate(cart_items):
                subtotal = quantity * unit_price

                total_quantity += quantity
                total_amount += subtotal

                print(
                    index + 1,
                    product_id,
                    product_name,
                    quantity,
                    unit_price,
                    subtotal
                )

            print("-" * 50)
            print("Tổng số lượng:", total_quantity)
            print("Tổng tiền:", total_amount)

        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip()
            product_name = input("Nhập tên sản phẩm: ").strip()

            try:
                quantity = int(input("Nhập số lượng: "))
                unit_price = int(input("Nhập đơn giá: "))

                if quantity <= 0 or unit_price < 0:
                    print("Lỗi: Số lượng phải > 0 và đơn giá >= 0")
                    continue

            except ValueError:
                print("Dữ liệu không hợp lệ!")
                continue

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Sản phẩm đã tồn tại, đã cộng dồn số lượng.")
                    break

            if not found:
                cart_items.append(
                    [product_id, product_name, quantity, unit_price]
                )
                print("Thêm sản phẩm thành công!")

        case "3":
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()

            try:
                new_quantity = int(input("Nhập số lượng mới: "))

                if new_quantity <= 0:
                    print("Lỗi: Số lượng phải > 0")
                    continue

            except ValueError:
                print("Dữ liệu không hợp lệ!")
                continue

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print("Cập nhật thành công!")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip()

            found = False

            for index in range(len(cart_items)):
                if cart_items[index][0] == product_id:
                    del cart_items[index]
                    found = True
                    print("Xóa sản phẩm thành công!")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Tạm biệt!")
            break

        case _:
            print("Lựa chọn phải từ 1 đến 5!")