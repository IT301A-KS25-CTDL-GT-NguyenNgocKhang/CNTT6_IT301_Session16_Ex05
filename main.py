"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ")
        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            sub_choice = input("Chọn thuật toán (1-3): ")
            alg_map = {"1": "selection", "2": "bubble", "3": "insertion"}
            if sub_choice in alg_map:
                alg = alg_map[sub_choice]
                rows, comps = sort_products(products, alg)
                for code, name, price in rows:
                    print("%s | %s | %d nghìn" % (code, name, price))
                print("Số phép so sánh: %d" % comps)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        elif choice == "2":
            try:
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
                added = add_product(products, code, name, price_text)
                print("Đã thêm %s" % added)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            sizes = [500, 1000, 2000]
            rows = bench(sizes)
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for n, t_sel, t_bub, t_ins in rows:
                print("%d | %.1f | %.1f | %.1f" % (n, t_sel, t_bub, t_ins))
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
