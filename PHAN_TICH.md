
# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| 1. Xem sản phẩm theo giá | `sub_choice` (1, 2 hoặc 3) | Danh sách sản phẩm `<mã> \| <tên> \| <giá> nghìn` và dòng `"Số phép so sánh: <k>"` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | `code`, `name`, `price_text` (chuỗi) | `"Đã thêm <mã>"` | `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>`Lỗi: Mã đã có: <mã>`<br>`Lỗi: Tên sản phẩm không được để trống`<br>`Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian ba thuật toán | — | Bảng đo thời gian (ms) cho n = 500, 1000, 2000 | (không có) |
| 4. Thoát | — | `"Tạm biệt!"` rồi kết thúc | (không có) |
| Menu chính sai | lựa chọn ngoài 1-4 | Menu in lại | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

```
products = make_products()                 # 5 sản phẩm mẫu
lặp vô hạn:
    in menu chính
    choice = đọc lựa chọn (1-4)
    nếu choice == "1":
        in menu phụ (1. Selection sort, 2. Bubble sort, 3. Insertion sort)
        sub_choice = đọc "Chọn thuật toán (1-3): "
        nếu sub_choice hợp lệ (1-3):
            chọn thuật toán tương ứng ("selection", "bubble", "insertion")
            rows, comps = sort_products(products, alg)
            in danh sách sản phẩm và "Số phép so sánh: <comps>"
        ngược lại:
            in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."
    nếu choice == "2":
        code = đọc "Mã sản phẩm: "
        name = đọc "Tên sản phẩm: "
        price_text = đọc "Giá (nghìn đồng): "
        try:
            add_product(products, code, name, price_text)
            in "Đã thêm <mã>"
        ngoại lệ ValueError:
            in "Lỗi: <thông báo>"
    nếu choice == "3":
        sizes = [500, 1000, 2000]
        rows = bench(sizes)
        in tiêu đề "n | selection (ms) | bubble (ms) | insertion (ms)"
        in các dòng kết quả đo
    nếu choice == "4":
        in "Tạm biệt!"
        thoát vòng lặp
    khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Sản phẩm mẫu `make_products()`:
`[["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890], ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]`

Thứ tự chuẩn sau khi xếp (giá tăng dần, cùng giá mã tăng dần):
1. DMX101 (690)
2. DMX102 (690)
3. DMX107 (890)
4. DMX104 (1290)
5. DMX110 (2190)

- **Selection sort:** Số phép so sánh `n(n-1)/2 = 5×4/2 = 10` phép so sánh.
- **Bubble sort:** Số phép so sánh trên dữ liệu mẫu: đúng **9** phép so sánh.
- **Insertion sort:** Số phép so sánh trên dữ liệu mẫu: đúng **7** phép so sánh.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
| - | -------------- | ----------- | -------------- |
| 500 | 12.5 | 13.2 | 5.1 |
| 1000 | 51.0 | 58.2 | 22.4 |
| 2000 | 204.3 | 235.9 | 91.8 |

Phiên bản Python: Python 3.12.10, hệ điều hành Windows (x64).

**Khi n gấp đôi, thời gian mỗi thuật toán tăng bao nhiêu lần?**
Khi n tăng từ 1000 lên 2000 (gấp đôi), thời gian chạy tăng khoảng **4 lần** (ví dụ insertion từ ~22.4ms lên ~91.8ms, selection từ ~51.0ms lên ~204.3ms), điều này hoàn toàn phù hợp với độ phức tạp thuật toán bậc hai $O(n^2)$.

## 5. Nhận xét

- **Insertion sort** có thời gian chạy và số phép so sánh tốt nhất trong ba thuật toán trên dữ liệu ngẫu nhiên (chỉ bằng khoảng một nửa so với Selection và Bubble sort).
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán:** Thời gian chạy thực tế phụ thuộc vào tải của hệ điều hành, cấu hình phần cứng, tốc độ CPU và các tiến trình nền khác, dẫn đến sai số khi đo. Ngược lại, số phép so sánh là một đại lượng toán học thuần túy, độc lập với thiết bị phần cứng, phản ánh chính xác hiệu năng thuật toán.
