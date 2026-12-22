"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit
import re

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code = code.strip().upper()
    if not re.fullmatch(r"DMX\d{3}", code):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for p in products:
        if p[0] == code:
            raise ValueError("Mã đã có: %s" % code)
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    price_text = price_text.strip()
    try:
        price = int(price_text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([code, name, price])
    return code


def _compare(a, b):
    """So sánh hai sản phẩm a và b: trả True nếu a < b (giá tăng dần, cùng giá mã nhỏ hơn trước)."""
    if a[2] != b[2]:
        return a[2] < b[2]
    return a[0] < b[0]


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    
    rows = [p[:] for p in products]  # bản chép, không sửa products gốc
    n = len(rows)
    comparisons = 0

    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if _compare(rows[j], rows[min_idx]):
                    min_idx = j
            if min_idx != i:
                rows[i], rows[min_idx] = rows[min_idx], rows[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                # Nếu rows[j] > rows[j+1], đổi chỗ
                if not _compare(rows[j], rows[j + 1]):
                    rows[j], rows[j + 1] = rows[j + 1], rows[j]
                    swapped = True
            if not swapped:
                break

    elif algorithm == "insertion":
        for i in range(1, n):
            key = rows[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if _compare(key, rows[j]):  # key < rows[j]
                    rows[j + 1] = rows[j]
                    j -= 1
                else:
                    break
            rows[j + 1] = key

    return rows, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    results = []
    for n in sizes:
        rng = random.Random(5)
        # Dựng dữ liệu ngoài phần tính giờ
        base_data = [["DMX%03d" % k, "SP%d" % k, rng.randint(10, 100000)] for k in range(n)]
        
        # Đo Selection sort
        p_sel = [x[:] for x in base_data]
        t_sel = timeit.timeit(lambda: sort_products(p_sel, "selection"), number=1) * 1000.0
        
        # Đo Bubble sort
        p_bub = [x[:] for x in base_data]
        t_bub = timeit.timeit(lambda: sort_products(p_bub, "bubble"), number=1) * 1000.0
        
        # Đo Insertion sort
        p_ins = [x[:] for x in base_data]
        t_ins = timeit.timeit(lambda: sort_products(p_ins, "insertion"), number=1) * 1000.0
        
        results.append((n, round(t_sel, 1), round(t_bub, 1), round(t_ins, 1)))
    return results
