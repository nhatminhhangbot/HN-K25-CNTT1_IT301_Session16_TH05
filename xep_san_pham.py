"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def _product_key(item):
    """Khóa so sánh sản phẩm: giá tăng dần, cùng giá thì mã nhỏ hơn trước."""
    return (item[2], item[0])


def _is_valid_code(code):
    """Kiểm tra mã có đúng dạng DMX và 3 chữ số hay không."""
    return len(code) == 6 and code.startswith("DMX") and code[3:].isdigit()


def _is_valid_int_text(text):
    """Kiểm tra chuỗi có phải số nguyên (có thể có dấu +/-) hay không."""
    if not text:
        return False
    digits = text[1:] if text[0] in "+-" else text
    return digits.isdigit()


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    normalized_code = (code or "").strip().upper()
    if not _is_valid_code(normalized_code):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for item in products:
        if str(item[0]).strip().upper() == normalized_code:
            raise ValueError(f"Mã đã có: {normalized_code}")

    cleaned_name = (name or "").strip()
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")

    raw_price = "" if price_text is None else str(price_text).strip()
    if not _is_valid_int_text(raw_price):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    price = int(raw_price)
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([normalized_code, cleaned_name, price])
    return normalized_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    arr = [row[:] for row in products]
    n = len(arr)
    comparisons = 0

    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if _product_key(arr[j]) < _product_key(arr[min_idx]):
                    min_idx = j
            if min_idx != i:
                arr[i], arr[min_idx] = arr[min_idx], arr[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                if _product_key(arr[j]) > _product_key(arr[j + 1]):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

    elif algorithm == "insertion":
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if _product_key(arr[j]) > _product_key(key):
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = key

    return arr, comparisons


def _make_random_products(n, seed=5):
    """Dựng n sản phẩm ngẫu nhiên với hạt giống cố định (ngoài phần bấm giờ)."""
    rng = random.Random(seed)
    items = []
    for idx in range(n):
        code = f"DMX{(idx % 900) + 100:03d}"
        price = rng.randint(10, 100000)
        items.append([code, f"Sản phẩm {idx}", price])
    rng.shuffle(items)
    return items


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    results = []
    for n in sizes:
        dataset = _make_random_products(n, seed=5)
        times_ms = []
        for alg in ALGORITHMS:
            sample = [row[:] for row in dataset]
            start = timeit.default_timer()
            sort_products(sample, alg)
            elapsed_ms = (timeit.default_timer() - start) * 1000.0
            times_ms.append(elapsed_ms)
        results.append((n, times_ms[0], times_ms[1], times_ms[2]))
    return results
