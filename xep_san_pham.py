"""Xếp sản phẩm theo giá và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    # Chuẩn hóa mã và kiểm tra trước khi thêm
    code = code.strip().upper()
    if len(code) != 6 or code[:3] != "DMX" or not all("0" <= c <= "9" for c in code[3:]):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for product in products:
        if product[0].upper() == code:
            raise ValueError("Mã đã có: " + code)
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    price_text = str(price_text).strip()
    if not price_text.isdecimal() or not 10 <= int(price_text) <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([code, name, int(price_text)])
    return code


def smaller(a, b):
    # Cùng giá thì so sánh mã
    return (a[2], a[0].upper()) < (b[2], b[0].upper())


def sort_products(products, algorithm):
    # Chỉ xếp bản sao, không thay đổi danh sách gốc
    a = products[:]
    n = len(a)
    count = 0
    if algorithm == "selection":
        for i in range(n - 1):
            pos = i
            for j in range(i + 1, n):
                count += 1
                if smaller(a[j], a[pos]):
                    pos = j
            a[i], a[pos] = a[pos], a[i]
    elif algorithm == "bubble":
        for i in range(n - 1):
            changed = False
            for j in range(n - 1 - i):
                count += 1
                if smaller(a[j + 1], a[j]):
                    a[j], a[j + 1] = a[j + 1], a[j]
                    changed = True
            if not changed:
                break
    elif algorithm == "insertion":
        for i in range(1, n):
            current = a[i]
            j = i - 1
            while j >= 0:
                count += 1
                if not smaller(current, a[j]):
                    break
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = current
    else:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    return a, count


def bench(sizes):
    rng = random.Random(5)
    rows = []
    for n in sizes:
        # Tạo dữ liệu trước khi đo
        products = [[f"DMX{i:03d}", "Sản phẩm", rng.randint(10, 100000)] for i in range(n)]
        row = [n]
        for algorithm in ALGORITHMS:
            # sort_products tự tạo bản sao
            seconds = timeit.timeit(lambda: sort_products(products, algorithm), number=1)
            row.append(seconds * 1000)
        rows.append(tuple(row))
    return rows
