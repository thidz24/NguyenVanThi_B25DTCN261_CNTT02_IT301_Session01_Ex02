from phan_trang import total_pages, get_page


def check(name, actual, expected):
    assert actual == expected, f"{name}: nhận {actual!r}, mong đợi {expected!r}"
    print(f"[ĐẠT] {name}")


def main():
    orders = [
        "DH8001", "DH8002", "DH8003", "DH8004",
        "DH8005", "DH8006", "DH8007"
    ]
    original = orders.copy()

    # 1. Tính số trang, gồm trường hợp chia hết, còn dư và rỗng.
    check("Tổng số trang của 7 đơn", total_pages(7, 3), 3)
    check("Tổng số trang của 6 đơn", total_pages(6, 3), 2)
    check("Tổng số trang của 0 đơn", total_pages(0, 3), 0)

    # 2. Lấy trang đầu theo thứ tự mới nhất trước.
    check("Trang 1", get_page(orders, 1, 3),
          ["DH8007", "DH8006", "DH8005"])

    # 3. Lấy trang giữa và trang cuối thiếu phần tử.
    check("Trang 2", get_page(orders, 2, 3),
          ["DH8004", "DH8003", "DH8002"])
    check("Trang 3", get_page(orders, 3, 3), ["DH8001"])

    # 4. Trang không hợp lệ phải trả về list rỗng.
    check("Trang 0", get_page(orders, 0, 3), [])
    check("Trang âm", get_page(orders, -1, 3), [])
    check("Trang vượt giới hạn", get_page(orders, 4, 3), [])

    # 5. Không làm thay đổi list gốc; list rỗng cũng xử lý đúng.
    check("Danh sách rỗng", get_page([], 1, 3), [])
    check("Không sửa list gốc", orders, original)

    print("\nHoàn thành: tất cả kiểm thử đều đạt.")


if __name__ == "__main__":
    main()
