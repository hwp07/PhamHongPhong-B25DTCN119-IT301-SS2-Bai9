# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text: str` | Số nguyên `int` trong `0..23` (vd `"20:15"` -> `20`) | Bẫy 1 (`" 09:05 "`): trả về `9`; Bẫy 2 (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`): trả về `None` |
| `count_by_hour(times)` | `times: list[str]` | Bộ `(counts, invalid)` với `counts` là `list[int]` độ dài 24, `invalid: int` | Có dòng thừa khoảng trắng: đếm bình thường vào giờ tương ứng; có dòng lỗi: không cộng vào `counts`, tăng `invalid`; list rỗng: `([0]*24, 0)` |
| `peak_hour_message(times)` | `times: list[str]` | Chuỗi `"Giờ cao điểm: HH:00 - HH:59 (k đơn). Bỏ qua m dòng lỗi."` | Bẫy 3 (bằng nhau): chọn giờ nhỏ hơn; Bẫy 4 (giờ < 10): định dạng 2 chữ số `00`, `08`; Bẫy 5 (rỗng/toàn lỗi): `"Chưa có đơn hàng hợp lệ. Bỏ qua m dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

- Vì một ngày chỉ có đúng 24 khung giờ tròn (từ `0` đến `23`), và bài toán chỉ cần biết **số lượng đơn** trong mỗi khung giờ để tìm giờ cao điểm, không cần biết chi tiết từng đơn hay phút cụ thể (chỉ dùng phút để kiểm tra tính hợp lệ). Do đó chỉ cần một mảng cố định 24 ô đếm.

Các ô khác 0 sau khi xử lý `times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]` (3 dòng lỗi: `"24:10"`, `"07:60"`, `"9:05"`):

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

(Các ô còn lại từ 0..23 đều bằng 0).

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra `text` có phải `str` không; nếu đúng, xóa khoảng trắng hai đầu bằng `strip()`.
2. Kiểm tra độ dài chuỗi sau khi cắt khoảng trắng phải đúng bằng `5` và ký tự tại vị trí `2` phải là `":"`.
3. Kiểm tra 2 ký tự đầu (`HH`) và 2 ký tự cuối (`MM`) đều là chữ số ASCII (`0`-`9`).
4. Ép kiểu `hour = int(HH)` và `minute = int(MM)`.
5. Kiểm tra `0 <= hour <= 23` và `0 <= minute <= 59`; nếu thỏa thì trả về `hour`, ngược lại trả về `None`.

- **Vì sao phải kiểm tra độ dài, dấu `:` và chữ số trước khi gọi `int()`?** Để tránh `int()` ném ngoại lệ `ValueError` làm dừng chương trình khi gặp chuỗi chữ cái (`"ab:cd"`), chuỗi rỗng (`""`), hoặc dấu `-`/`+` làm `int()` hiểu nhầm số âm/dương; đồng thời bảo đảm đúng định dạng 5 ký tự `"HH:MM"` (loại `"9:05"`, `"123:4"`, `"12-30"`).

## 4. Mã giả của peak_hour_message

```text
HÀM peak_hour_message(times):
    counts, invalid <- count_by_hour(times)
    best_hour <- -1
    best_count <- 0
    VỚI hour TỪ 0 ĐẾN 23:
        NẾU counts[hour] > best_count:   // Dùng dấu > (không dùng >=) để khi bằng nhau vẫn giữ khung giờ sớm hơn
            best_count <- counts[hour]
            best_hour <- hour
    NẾU best_count == 0:
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    TRẢ VỀ "Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({best_count} đơn). Bỏ qua {invalid} dòng lỗi."
```

- Chỗ bảo đảm chọn khung giờ sớm hơn khi bằng nhau: duyệt `hour` tăng dần từ `0` đến `23` và chỉ cập nhật khi `counts[hour] > best_count` (dấu `>` chặt).

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | $O(1)$ | $O(1)$ |
| `count_by_hour` | $O(n)$ | $O(1)$ |
| `peak_hour_message` | $O(n)$ | $O(1)$ |

So với cách lưu tất cả các giờ rồi sắp xếp:
- Cách lưu tất cả vào list rồi sắp xếp tốn thời gian $O(n \log n)$ và bộ nhớ phụ $O(n)$ (với hàng trăm nghìn đơn sẽ tốn nhiều RAM).
- Cách dùng 24 ô đếm chỉ duyệt một lượt nên thời gian là $O(n)$ và bộ nhớ phụ chỉ là 24 phần tử cố định nên là $O(1)$.

## 6. Thêm khung giờ vắng nhất

- Để tìm thêm **khung giờ vắng nhất** (trong các giờ có ít nhất một đơn), **không cần** thay đổi cấu trúc dữ liệu 24 ô đếm: chỉ cần duyệt lại 24 ô `counts[0..23]` (tìm `min` với điều kiện `counts[h] > 0`).
- Độ phức tạp **không thay đổi**: vẫn là thời gian $O(n)$ và bộ nhớ phụ $O(1)$ (vì duyệt thêm 24 ô chỉ tốn $O(24) = O(1)$).
