def total_pages(n_orders, size):
    # Số trang cần để hiển thị n_orders đơn, mỗi trang size đơn.
    # Dùng phép chia nguyên làm tròn lên.
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # orders xếp từ cũ đến mới.
    # Chỉ tạo list chứa các đơn thuộc trang được yêu cầu,
    # theo thứ tự mới nhất trước; không sao chép hoặc sửa orders.
    if page < 1 or page > total_pages(len(orders), size):
        return []

    result = []
    n_orders = len(orders)

    # Số đơn mới hơn đã nằm ở các trang trước.
    skipped = (page - 1) * size

    for offset in range(size):
        # Tính chỉ số từ cuối danh sách đi ngược về đầu.
        index = n_orders - 1 - skipped - offset

        if index < 0:
            break

        result.append(orders[index])

    return result


if __name__ == "__main__":
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
    print("Trang 1:", get_page(orders, 1, 3))
    print("Trang 2:", get_page(orders, 2, 3))
    print("Trang 3:", get_page(orders, 3, 3))
    print("Trang 0:", get_page(orders, 0, 3))
    print("Trang 4:", get_page(orders, 4, 3))
    print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))
