def loyal_customers_ai(buyers, min_orders):
    """Bản gốc của AI, giữ lại để đối chiếu."""
    result = []
    for b in buyers:
        if buyers.count(b) > min_orders and b not in result:
            result.append(b)
    return result


def _chuan_hoa(buyers):
    # Bản sao đã chuẩn hóa, không đụng vào list đầu vào. O(n) bộ nhớ phụ.
    return [b.strip().upper() for b in buyers]


def loyal_customers(buyers, min_orders):
    codes = _chuan_hoa(buyers)
    result = []
    for code in codes:
        # count() quét cả list mỗi lần gọi -> O(n^2); 'not in' quét result -> thêm O(n*k)
        if codes.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    codes = _chuan_hoa(buyers)
    codes.sort()                      # O(n log n): mã giống nhau nằm liền nhau
    result = []
    i = 0
    while i < len(codes):
        j = i
        while j < len(codes) and codes[j] == codes[i]:
            j += 1                    # j - i = số đơn của khách codes[i]
        if j - i >= min_orders:
            result.append(codes[i])
        i = j
    return result                     # đã tăng dần nhờ sort


if __name__ == "__main__":
    import random, time
    tests = [
        ("1 ngưỡng đúng", ["KH01", "KH01", "KH02"], 2, ["KH01"]),
        ("2a thường+khoảng trắng", ["kh01 ", "KH01", "KH01 ", "kh01"], 3, ["KH01"]),
        ("2b chưa chuẩn hóa đầu ra", ["kh02", "kh02", "kh02"], 2, ["KH02"]),
        ("3 thứ tự", ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2, ["KH02", "KH09"]),
        ("4 ví dụ đề", ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2, ["KH01", "KH03"]),
        ("5 đối chứng", ["KH01", "KH01", "KH01"], 2, ["KH01"]),
        ("6 không ai đủ", ["KH01", "KH02"], 2, []),
        ("7 rỗng", [], 2, []),
    ]
    for ten, d, m, dung in tests:
        goc = list(d)
        a, f, g = loyal_customers_ai(d, m), loyal_customers(d, m), loyal_customers_fast(d, m)
        print(ten, "| đúng", dung, "| AI", a, a == dung, "| sửa", f == dung,
              "| fast", g == dung, "| giữ nguyên", d == goc)
    random.seed(1)
    big = ["KH%05d" % random.randrange(25000) for _ in range(50000)]
    for ten, fn in (("sửa", loyal_customers), ("fast", loyal_customers_fast)):
        t = time.time(); r = fn(big, 2)
        print(ten, "50k:", round(time.time() - t, 2), "s", len(r))