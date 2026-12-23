# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng                     | Dữ liệu nhập (kiểu)                                                                                               | Kết quả in ra khi hợp lệ                                                                                                                                                                                              | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                                                                         |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem sản phẩm theo giá      | Lựa chọn menu chính `1` (str), sau đó lựa chọn menu phụ `1`, `2` hoặc `3` (str)                                   | In danh sách sản phẩm đã xếp theo giá tăng dần (cùng giá thì mã nhỏ hơn trước), dạng `<mã> \| <tên> \| <giá> nghìn`, và dòng `Số phép so sánh: <k>`. Danh sách gốc không bị thay đổi, không dùng `sort()`/`sorted()`. | Nhập menu phụ ngoài 1-3 hoặc sai kiểu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`<br>Nếu gọi hàm `sort_products` sai tên thuật toán: `ValueError("Thuật toán phải là selection, bubble hoặc insertion")`.                                                                                                                                            |
| 2. Thêm sản phẩm              | Mã sản phẩm (str, không phân biệt hoa thường), tên sản phẩm (str), giá nghìn đồng (str chuyển sang int)           | Chuẩn hóa mã thành chữ in hoa (ví dụ `dmx115` -> `DMX115`), xóa khoảng trắng thừa ở mã và tên, thêm `[mã, tên, giá]` vào danh sách, in `Đã thêm <mã>`.                                                                | Lỗi không làm đổi danh sách:<br>- Mã sai dạng (không phải `DMX` + 3 chữ số): `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>- Mã trùng: `Lỗi: Mã đã có: <mã>`<br>- Tên rỗng/chỉ khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`<br>- Giá không phải số nguyên (ví dụ số thập phân, chữ) hoặc ngoài [10, 100000]: `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian ba thuật toán | Lựa chọn menu chính `3` (str). Dữ liệu đo cố định: n = 500, 1000, 2000 sản phẩm ngẫu nhiên với `random.Random(5)` | In tiêu đề `n \| selection (ms) \| bubble (ms) \| insertion (ms)` và 3 dòng kết quả tương ứng. Dữ liệu được dựng ngoài phần bấm giờ; mỗi thuật toán xếp bản chép độc lập nên cùng đầu vào.                            | Không có lỗi nhập liệu.                                                                                                                                                                                                                                                                                                                                         |
| 4. Thoát                      | Lựa chọn menu chính `4` (str)                                                                                     | In `Tạm biệt!` và kết thúc chương trình.                                                                                                                                                                              | Nhập menu chính ngoài 1-4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`                                                                                                                                                                                                                                                                                |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo danh sách sản phẩm ban đầu bằng hàm `make_products()`.
2. Bắt đầu vòng lặp menu chính `while True`:
   - Gọi `show_menu()` để in menu 4 chức năng.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-4): ").strip()`.
   - **Nếu `choice == "1"` (Xem sản phẩm theo giá):**
     - In menu phụ: `1. Selection sort`, `2. Bubble sort`, `3. Insertion sort`.
     - Đọc lựa chọn `alg_choice = input("Chọn thuật toán (1-3): ").strip()`.
     - Nếu `alg_choice` không nằm trong `{"1", "2", "3"}`:
       - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`
     - Ngược lại:
       - Ánh xạ `"1" -> "selection"`, `"2" -> "bubble"`, `"3" -> "insertion"`.
       - Gọi `rows, count = sort_products(products, alg)`.
       - Lần lượt in từng sản phẩm theo định dạng `<mã> | <tên> | <giá> nghìn`.
       - In `Số phép so sánh: <count>`.
   - **Nếu `choice == "2"` (Thêm sản phẩm):**
     - Đọc lần lượt `code`, `name`, `price_text`.
     - Gọi `add_product(products, code, name, price_text)` trong khối `try...except ValueError as err`.
     - Nếu hợp lệ: in `Đã thêm <mã>`.
     - Nếu có lỗi: in `Lỗi: <err>` (danh sách giữ nguyên).
   - **Nếu `choice == "3"` (Đo thời gian ba thuật toán):**
     - Gọi `rows = bench([500, 1000, 2000])`.
     - In tiêu đề `n | selection (ms) | bubble (ms) | insertion (ms)`.
     - Với mỗi dòng `(n, t_sel, t_bub, t_ins)`, in `<n> | <t_sel:.1f> | <t_bub:.1f> | <t_ins:.1f>`.
   - **Nếu `choice == "4"` (Thoát):**
     - In `Tạm biệt!` và `break` để thoát vòng lặp.
   - **Các trường hợp khác:**
     - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu đầu vào: `[DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190)]` (so theo `(giá, mã)`).

- **Selection sort (10):** 4 lượt so sánh `4 + 3 + 2 + 1 = 10`; đưa `DMX101(690)` rồi `DMX102(690)` về đầu.
- **Bubble sort (9):** Lượt 1 so 4 lần (đổi chỗ), lượt 2 so 3 lần (đổi chỗ), lượt 3 so 2 lần (không đổi -> dừng sớm); tổng `4 + 3 + 2 = 9`.
- **Insertion sort (7):** Chèn lần lượt 4 phần tử sau: `1 + 2 + 3 + 1 = 7` lần so sánh.

Kết quả cuối: `DMX101 | DMX102 | DMX107 | DMX104 | DMX110` (số phép so sánh: `10 / 9 / 7`).

## 4. Bảng số đo trên máy của bạn

| n    | selection (ms) | bubble (ms) | insertion (ms) |
| ---- | -------------- | ----------- | -------------- |
| 500  | 47.3           | 43.6        | 18.3           |
| 1000 | 149.4          | 189.8       | 90.0           |
| 2000 | 637.1          | 733.8       | 340.2          |

Phiên bản Python, máy đo: Python 3.14, Windows 10

## 5. Nhận xét

- **Khi n gấp đôi, thời gian mỗi thuật toán tăng bao nhiêu lần?**
  - Từ `n = 500` lên `1000`: Selection tăng xấp xỉ 3.16 lần (`149.4 / 47.3`), Bubble tăng xấp xỉ 4.35 lần (`189.8 / 43.6`), Insertion tăng xấp xỉ 4.92 lần (`90.0 / 18.3`).
  - Từ `n = 1000` lên `2000`: Selection tăng xấp xỉ 4.26 lần (`637.1 / 149.4`), Bubble tăng xấp xỉ 3.87 lần (`733.8 / 189.8`), Insertion tăng xấp xỉ 3.78 lần (`340.2 / 90.0`).
  - Nhìn chung, cả ba thuật toán đều có độ phức tạp bậc hai `O(n^2)` nên khi `n` gấp đôi, thời gian tăng quanh mức 3–5 lần (xấp xỉ **4 lần**). Insertion sort luôn nhanh nhất ở cả ba mốc; ở `n = 500`, Bubble sort (43.6 ms) nhanh hơn Selection sort (47.3 ms) một chút do dao động đo, nhưng từ `n = 1000` trở lên Selection sort lại nhanh hơn Bubble sort.
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**
  - **Độc lập với phần cứng và môi trường:** Thời gian chạy phụ thuộc vào tốc độ CPU, RAM, phiên bản Python, hệ điều hành và các tiến trình nền đang chạy trên máy, nên mỗi lần đo hoặc mỗi máy khác nhau sẽ ra kết quả khác nhau.
  - **Tính lặp lại và khách quan:** Với cùng một dữ liệu đầu vào và cùng thuật toán, số phép so sánh luôn cho ra đúng một giá trị duy nhất, phản ánh chính xác bản chất thuật toán (ví dụ trên 100 phần tử đã xếp sẵn: Selection luôn là 4950, còn Bubble và Insertion chỉ là 99).
