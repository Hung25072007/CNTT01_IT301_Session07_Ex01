# PHÂN TÍCH LỖI PLAYLIST

## 1. Chạy tay phương thức count()

Danh sách ban đầu:

`ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`

Giá trị ban đầu:
- `current = ZM001`
- `total = 0`

| Vòng lặp | current trước vòng lặp | total sau khi tăng | current sau khi di chuyển |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp dừng khi `current` đang ở node `ZM004`, vì `current.next` bằng `None`.

Node `ZM004` chưa được đếm nên kết quả chỉ là 3 thay vì 4.

## 2. Sửa điều kiện vòng lặp count()

Cần đổi:

`while current.next is not None:`

Thành:

`while current is not None:`

Điều kiện mới giúp xử lý cả node cuối cùng và tự động dừng khi danh sách đã duyệt hết.

## 3. Lỗi khi gọi empty.count()

Danh sách mới tạo có `head = None`, do đó `current = None`.

Khi chạy `current.next`, chương trình cố truy cập thuộc tính `next` của `None`, gây lỗi:

`AttributeError: 'NoneType' object has no attribute 'next'`

Sau khi đổi điều kiện thành `while current is not None`, vòng lặp không chạy khi danh sách rỗng và trả về `total = 0`. Vì vậy lỗi được khắc phục.

## 4. Phân tích lỗi phương thức find()

Trong code cũ, biến `head` đang bị dời đi sau mỗi vòng lặp:

`self.head = self.head.next`

Sau khi gọi `find("ZM003")`, `head` trỏ tới node `ZM003`.

Hai node `ZM001` và `ZM002` vẫn còn nằm trong bộ nhớ nếu chưa bị giải phóng, nhưng không còn đường truy cập từ `head` hiện tại. Vì vậy danh sách bị mất liên kết tới hai node đầu.

## 5. Vì sao find("ZM999") trả về 2?

Khi tìm `ZM999`, chương trình duyệt đến hết danh sách nhưng không tìm thấy mã bài.

Do code cũ trả về biến `position`, nên kết quả là 2 thay vì `None`.

Khi không tìm thấy bài hát, phương thức `find` phải trả về `None`.

## 6. Viết lại vòng lặp find()

Sử dụng biến riêng `current` để duyệt danh sách, không thay đổi `self.head`.

```python
def find(self, code):
    position = 0
    current = self.head

    while current is not None:
        if current.value == code:
            return position

        current = current.next
        position += 1

    return None
```

## 7. Phân tích độ phức tạp Big-O

- `count()`: O(n), vì phải duyệt qua toàn bộ n node để đếm số bài hát.
- `find()`: O(n), vì trong trường hợp xấu nhất phải duyệt toàn bộ n node mới tìm thấy hoặc kết luận không tìm thấy.

Cả hai phương thức đều có độ phức tạp thời gian tuyến tính O(n). Chúng chỉ sử dụng một số biến phụ như `current`, `total`, `position`, không tạo thêm danh sách nên độ phức tạp bộ nhớ phụ trợ là O(1).
