# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm                 | Đầu vào (kiểu dữ liệu)            | Trả về khi hợp lệ                                              | Trả về trong các bẫy                                                                        |
| -------------------- | --------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| `remove_cancelled` | `orders: list[tuple[ma, trang_thai]]` | Số đơn hủy đã xóa (`int`); list giữ các đơn còn lại | Không có đơn hủy: `0`, list không đổi; toàn bộ hủy: số lượng đơn, list `[]` |
| `keep_last`        | `orders: list`, `k: int`            | Số đơn cũ đã bỏ (`int`); list chỉ còn k đơn cuối     | `k >= len(orders)`: `0`, giữ nguyên; `k <= 0`: bỏ toàn bộ, trả độ dài cũ        |
| `cleanup_message`  | `orders: list`, `k: int`            | Chuỗi mô tả số đơn đã dọn                                 | Chạy `remove_cancelled`, rồi `keep_last` và trả thông báo                             |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Bản cũ dùng vòng lặp và `remove`. Khi gặp hai đơn hủy liền nhau:

```text
[GF1, GF2(hủy), GF3(hủy), GF4]
```

Xóa `GF2` bằng `remove(GF2)`, `GF3` dồn sang vị trí của `GF2`. Chỉ số duyệt tiếp tục tăng nên bỏ qua `GF3`.

Mỗi `remove` còn tìm phần tử và dịch các phần tử phía sau sang trái. Trường hợp nhiều đơn hủy có thể phải dịch và tìm lại nhiều lần, nên độ phức tạp có thể đạt O(n²).

## 3. Cách dọn một lượt; chạy tay ví dụ

Dùng hai chỉ số:

- `read_index`: duyệt từng phần tử.
- `write_index`: ghi phần tử cần giữ.

Nếu phần tử không hủy thì ghi tại `write_index` và tăng `write_index`; nếu hủy thì chỉ tăng biến đếm. Cuối cùng dùng `del orders[write_index:]`.

| Bước | Chỉ số đọc | Chỉ số ghi | List        |
| ------ | -------------: | -----------: | ----------- |
| 1      |              0 |            0 | Ghi `GF1` |
| 2      |              1 |            1 | Bỏ `GF2` |
| 3      |              2 |            1 | Bỏ `GF3` |
| 4      |              3 |            1 | Ghi `GF4` |
| 5      |              4 |            2 | Ghi `GF5` |
| 6      |              5 |            3 | Bỏ `GF6` |
| 7      |              6 |            3 | Ghi `GF7` |

Cuối cùng `write_index = 4`, cắt `orders[4:]`. Kết quả:

[GF1, GF4, GF5, GF7]

Số đơn hủy đã xóa là `3`.

## 4. keep_last có ghi đè không

Không ghi đè phần tử chưa kịp dời.

Với `n = 5`, `k = 2`:

```
Ban đầu: [A, B, C, D, E]
Chỉ số đọc bắt đầu tại 3, chỉ số ghi bắt đầu tại 0.
Đọc D -> ghi vị trí 0
Đọc E -> ghi vị trí 1
Xóa orders[2:]
Kết quả: [D, E]
```

Chỉ số đọc luôn ở phía sau vị trí ghi, nên phần tử nguồn chưa bị ghi đè.

## 5. Có thể dùng list comprehension không?

Một đề xuất:

- `orders = [o for o in orders if not is_cancelled(o[1])]`

Cách này không sửa tại chỗ vì tạo ra một list mới và gán vào biến `orders` bên trong hàm. Biến ngoài hàm vẫn trỏ tới list cũ.

## 6. Bộ dữ liệu thử

| Dữ liệu                                            | Kết quả mong đợi                                         | Kết quả chạy thật           |
| ---------------------------------------------------- | ------------------------------------------------------------ | ------------------------------- |
| `[]`, `remove_cancelled`                         | `0`, `[]`                                                | `0`, `[]`                   |
| `[A/DONE]`, `remove_cancelled`                   | `0`, `[A/DONE]`                                          | `0`, `[A/DONE]`             |
| `[A/CANCELLED, B/cancelled]`, `remove_cancelled` | `2`, `[]`                                                | `2`, `[]`                   |
| Bảy đơn có ba đơn hủy                         | `3`, `[GF1, GF4, GF5, GF7]`                              | `3`, `[GF1, GF4, GF5, GF7]` |
| `[1,2,3]`, `keep_last(...,5)`                    | `0`, `[1,2,3]`                                           | `0`, `[1,2,3]`              |
| `[1,2,3]`, `keep_last(...,1)`                    | `2`, `[3]`                                               | `2`, `[3]`                  |
| `[1,2,3]`, `keep_last(...,0)`                    | `3`, `[]`                                                | `3`, `[]`                   |
| `[1,2]`, `keep_last(...,-4)`                     | `2`, `[]`                                                | `2`, `[]`                   |
| `ORDERS`, `cleanup_message(...,3)`               | `"Đã xóa 3 đơn hủy, bỏ 1 đơn cũ, còn 3 đơn."` | Giống kết quả mong đợi     |
| 200.000 đơn, `k=1000`                            | Xóa `66667` hủy, bỏ `132333` cũ, còn `1000` đơn | Giống kết quả mong đợi     |

## 7. Độ phức tạp

| Cách                     | Thời gian                      | Bộ nhớ phụ |
| ------------------------- | ------------------------------- | ------------- |
| Bản cũ dùng `remove` | O(n²) trong trường hợp xấu | O(1)          |
| `remove_cancelled`      | O(n)                            | O(1)          |
| `keep_last`             | O(n)                            | O(1)          |

Giả sử:
