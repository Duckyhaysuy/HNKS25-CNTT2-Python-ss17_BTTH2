import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000"
]

def show_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    for product in product_list:
        data = product.split("-")

        if len(data) < 4:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
            continue

        product_id = data[0]
        product_name = data[1]
        product_price = data[2]
        product_rating = data[3]

        if not product_price.isdigit():
            print(f"Bỏ qua sản phẩm {product_id} do giá không hợp lệ")
            continue

        info = {
            "id": f"{product_id:<10}",
            "name": f"{product_name:<20}",
            "price": f"{int(product_price):,}",
            "rating": product_rating
        }

        template = "Mã: {id} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"
        print(template.format_map(info))

def get_sort_key(product):
    data = product.split("-")
    if len(data) < 4:
        return (999999, 999999)

    price = data[2]
    rating = data[3]

    rating_check = rating.replace(".", "", 1)

    if not price.isdigit() or not rating_check.isdigit():
        return (999999, 999999)

    return (-float(rating), int(price))

def sort_products():
    print("--- SẮP XẾP SẢN PHẨM ---")
    product_list.sort(key=get_sort_key)
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    count = 1

    for product in product_list:
        print(f"{count}. {product}")
        count += 1

def calculate_total():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    price_list = []
    for product in product_list:
        data = product.split("-")

        if len(data) < 4:
            continue

        price = data[2]

        if price.isdigit():
            price_list.append(int(price))

    total = functools.reduce(lambda acc, current: acc + current, price_list, 0)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")

while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        show_labels()

    elif choice == "2":
        sort_products()

    elif choice == "3":
        calculate_total()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ!")