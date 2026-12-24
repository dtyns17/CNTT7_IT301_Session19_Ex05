# PHÂN TÍCH – Session 19 Ex05: Tìm kiếm nhị phân mã tuyến GHN

## 1. Hai lỗi trong phiên bản cũ

Vòng lặp sử dụng đoạn tìm kiếm đóng `[lo, hi]`. Sau khi kiểm tra `mid`, nếu phần tử không khớp thì phải loại bỏ cả vị trí `mid` khỏi phạm vi tìm kiếm tiếp theo.

- **Lỗi 1 – `lo = mid`:** Khi `routes[mid] < route`, vị trí `mid` đã được kiểm tra và không thể là kết quả. Tuy nhiên, giữ `lo` bằng `mid` có thể khiến đoạn tìm kiếm không thu hẹp. Cách sửa: `lo = mid + 1`.
- **Lỗi 2 – `hi = mid`:** Khi `routes[mid] > route`, vị trí `mid` cũng đã bị loại. Giữ `hi` bằng `mid` có thể khiến vòng lặp lặp lại cùng một `mid`. Cách sửa: `hi = mid - 1`.

## 2. Truy vết trường hợp không tìm thấy

Với danh sách:

`["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]`

và khóa tìm kiếm `AA-00`, phiên bản chỉ sửa lỗi 1 nhưng vẫn giữ `hi = mid` sẽ có diễn biến:

| Lần | lo | hi | mid | routes[mid] | Cập nhật |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 5 | 2 | Q1-07 | `hi = 2` |
| 2 | 0 | 2 | 1 | Q1-01 | `hi = 1` |
| 3 | 0 | 1 | 0 | BT-02 | `hi = 0` |
| 4 | 0 | 0 | 0 | BT-02 | `hi = 0` – không thu hẹp |
| 5 | 0 | 0 | 0 | BT-02 | Lặp lại vô hạn |

Vì vậy, lỗi thứ hai làm thuật toán không kết thúc khi tìm một khóa nhỏ hơn phần tử đầu tiên nếu chỉ sửa lỗi cập nhật `lo`.

**Lưu ý về dữ liệu đề bài:** Với đúng danh sách trên và mã cũ, tìm `TD-11` thực tế sẽ trả về chỉ số `5`, không bị treo, vì thuật toán gặp phần tử cần tìm trước khi nhánh cập nhật biên lỗi được thực hiện. Trường hợp `AA-00` mới là ví dụ tái hiện được vòng lặp vô hạn của nhánh `hi = mid`. Phân tích cần dựa trên diễn biến thực tế của mã và dữ liệu.

## 3. Vì sao bản sửa chắc chắn kết thúc?

Mỗi vòng lặp đều tính `mid` nằm trong đoạn `[lo, hi]`. Nếu chưa tìm thấy:
- Khi khóa lớn hơn `routes[mid]`, đặt `lo = mid + 1`, loại bỏ `mid` và toàn bộ nửa trái.
- Khi khóa nhỏ hơn `routes[mid]`, đặt `hi = mid - 1`, loại bỏ `mid` và toàn bộ nửa phải.

Do đó, số phần tử trong đoạn tìm kiếm giảm ít nhất một sau mỗi vòng. Đoạn tìm kiếm cuối cùng trở thành rỗng (`lo > hi`), vòng lặp dừng và hàm trả về `None`.

## 4. Độ phức tạp

- **Thời gian:** `O(log n)` vì mỗi lần lặp loại bỏ khoảng một nửa phạm vi tìm kiếm.
- **Bộ nhớ phụ:** `O(1)` vì thuật toán lặp chỉ sử dụng một số biến (`lo`, `hi`, `mid`).

Với 500 tuyến, số lần so sánh tối đa xấp xỉ `log2(500)`, tức không quá 9 lần lặp.

## 5. Các trường hợp kiểm thử

1. Danh sách rỗng.
2. Danh sách có một phần tử: tìm thấy và không tìm thấy.
3. Danh sách có hai phần tử: tìm từng phần tử ở hai đầu.
4. Danh sách nhiều phần tử: tìm phần tử đầu, phần tử cuối và khóa không tồn tại.

Chạy kiểm thử bằng lệnh:

```bash
pytest -q
```

Chạy chương trình minh họa:

```bash
python gom_tuyen.py
```

Kết quả mong đợi:

```text
Tuyến Q1-07 -> 2
Tuyến BT-02 -> 0
Tuyến Q1-01 -> 1
Tuyến TD-11 -> 5
Tuyến Q2-04 -> None
Tuyến AA-00 -> None
```
