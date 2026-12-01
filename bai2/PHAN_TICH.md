# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1\. Công thức số trang

| Số đơn | n\_orders // size | Số trang đúng |
| :---- | :---- | :---- |
| 6 | (6 \+ 3 \- 1\) // \= 8 // 3 | 2 |
| 7 | (7 \+ 3 \- 1\) // \= 9 // 3 | 3 |
| 0 | (0 \+ 3 \- 1\) // \= 2 // 3 | 0 |

Công thức làm tròn lên: (n\_orders \+ size \- 1\) // size

## 2\. start của trang 1 và công thức đúng

mã cũ: start \= page \* size  
với trang 1 và size \= 3 thì start \= 1 \* 3 \= 3  
sửa công thức thành đúng: start \= (page \- 1\) \* size

## 3\. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra

vì page \= 0 \=\> start \= 0 với mã cũ. vì vậy lát cắt lấy ba phần tử đầu tiên của newest\_first, chính là ba đơn mới nhất  
điều kiện cần kiểm tra:  
if page \< 1 or page \> total\_pages(len(orders), size):  
	return \[\]

## 4\. Bộ nhớ phụ của orders\[::-1\]

tạo 1 list mới chứa toàn bộ phần tử. Với 50000 đơn orders\[::-1\] tạo thêm 50000 phần tử tham chiếu  
vì vậy bộ nhớ phụ của get\_page cũ là O(n)

## 5\. Vị trí đơn mới nhất của trang page; chạy tay trang 2

Viết lại `get_page: len(orders) - 1 - (page - 1) * size`

| Lượt | i | Đơn thêm vào kết quả |
| :---- | :---- | :---- |
| 1 | 3 | DH8004 |

| 2 | 2 | DH8003 |
| :---- | :---- | :---- |

## 

| 3 | 1 | DH8002 |
| :---- | :---- | :---- |

## 6\. Bảng độ phức tạp

|  | Thời gian | Bộ nhớ phụ |
| :---- | :---- | :---- |
| Trước khi sửa | O(n) | O(n) |
| Sau khi sửa | O(size) | O(size) |

