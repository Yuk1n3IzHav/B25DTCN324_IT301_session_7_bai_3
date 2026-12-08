# PHÂN TÍCH – PHARMACITY ORDER CLEANUP CLI

## 1. Cấu trúc dữ liệu và nguyên tắc

Mỗi đơn là một list gồm ba phần tử: `[mã đơn, trạng thái, số tiền]`. Danh sách `orders` lưu các đơn theo thứ tự nhận. Trạng thái hợp lệ trong dữ liệu mẫu là `MOI` (đang chờ) và `HUY` (đã hủy).

Các hàm dọn dữ liệu sửa trực tiếp danh sách được truyền vào. Không tạo danh sách kết quả mới, không gọi `pop()`, `remove()` hoặc `insert()` trong vòng lặp. `drop_cancelled` được phép dùng `del orders[k:]` một lần sau khi dồn dữ liệu vì đây là thao tác cắt một đoạn đuôi liên tục, không phải xóa lặp từng phần tử.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output / trường hợp lỗi |
|---|---|---|
| Xem danh sách | `orders` | In từng đơn theo thứ tự hiện tại và tổng số đơn. Nếu rỗng: `Chưa có đơn nào.` |
| Nhận đơn | Mã đơn, số tiền dạng văn bản | Chuẩn hóa mã bằng cách bỏ khoảng trắng hai đầu và viết hoa; thêm `[mã, "MOI", số tiền]`. Mã sai: `Mã đơn phải có dạng PC và 4 chữ số`. Tiền không phải số nguyên dương: `Số tiền phải là số nguyên dương`. |
| Hủy đơn | Mã đơn | Chuyển tất cả đơn cùng mã đang `MOI` thành `HUY`, trả về số đơn đã hủy. Nếu không có: `Không có đơn <MÃ> đang chờ`. |
| Bỏ đơn hủy | `orders` | Xóa mọi đơn `HUY` tại chỗ, giữ thứ tự các đơn `MOI`; trả về số đơn bị bỏ. Danh sách rỗng hoặc không có `HUY`: trả về `0`. |
| Gộp đơn trùng liền nhau | `orders` | Giữ đơn đầu tiên trong mỗi nhóm có mã trùng liên tiếp; trả về số đơn bị bỏ. Rỗng trả `0`; một đơn giữ nguyên; `A, B, A` không bị gộp. |
| Đảo thứ tự | `orders` | Đảo tại chỗ; danh sách rỗng hoặc một đơn không đổi. |
| Thoát | Lựa chọn `5` | In `Đã chốt danh sách đơn. Tạm biệt!` và kết thúc vòng lặp. |

Menu chính chỉ chấp nhận `1` đến `5`; dữ liệu menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ chỉ chấp nhận `1` đến `3`; dữ liệu sai in `Lựa chọn không hợp lệ.`. Lỗi nghiệp vụ được in với tiền tố `Lỗi: ` và chương trình tiếp tục chạy.

## 3. Luồng chương trình (mã giả)

```text
orders = make_orders()
LẶP:
    in menu chính
    đọc lựa chọn
    NẾU lựa chọn = 1: in danh sách
    NẾU lựa chọn = 2:
        đọc mã và số tiền
        thử thêm đơn; nếu ValueError thì in lỗi
    NẾU lựa chọn = 3:
        đọc mã
        thử hủy đơn; nếu ValueError thì in lỗi
    NẾU lựa chọn = 4:
        in menu dọn danh sách
        đọc thao tác
        1: bỏ đơn HUY và in số lượng
        2: gộp mã trùng liền nhau và in số lượng
        3: đảo thứ tự
        khác: in lỗi menu phụ
    NẾU lựa chọn = 5: in lời chào tạm biệt và DỪNG
    NẾU khác: in lỗi menu chính
```

## 4. Thuật toán các hàm dọn dữ liệu

### 4.1. `compact(orders)`

Dùng `read_index` quét từ trái sang phải và `write_index` đánh dấu vị trí kế tiếp dành cho đơn `MOI`. Khi gặp `MOI`:

- Nếu `read_index == write_index`, đơn đã ở đúng vị trí, không cần gán.
- Nếu hai chỉ số khác nhau, hoán đổi phần tử tại hai vị trí. Đơn `HUY` bị đẩy về vùng cuối.
- Tăng `write_index`.

Kết thúc: đoạn `orders[0:write_index]` chứa tất cả đơn `MOI` theo đúng thứ tự tương đối ban đầu; đoạn còn lại chứa các đơn `HUY` (thứ tự của nhóm này không được yêu cầu giữ). Hàm trả `(write_index, assignment_count)`. Mỗi lần hoán đổi dùng hai phép gán phần tử list nên cộng `2` vào bộ đếm; vị trí tự thân không tính là phép gán.

### 4.2. `drop_cancelled(orders)`

Gọi `compact` để đưa các đơn `MOI` lên đầu. Gọi `del orders[kept_count:]` đúng một lần để cắt toàn bộ phần đuôi chứa `HUY`. Số đơn bị bỏ bằng độ dài trước khi cắt trừ `kept_count`.

### 4.3. `merge_duplicates(orders)`

Nếu rỗng, trả `0`. Đặt chỉ số ghi ở `1`. Quét từ phần tử thứ hai; so sánh mã hiện tại với mã của phần tử ngay trước nó trong danh sách đang quét. Nếu khác mã, đây là đơn đầu của nhóm mới: chép về vị trí ghi nếu cần rồi tăng chỉ số ghi. Cuối lượt, cắt đuôi một lần. Do so sánh với phần tử liền trước trong dữ liệu gốc, `A, B, A` được giữ nguyên.

### 4.4. `reverse_in_place(orders)`

Đặt `left_index = 0`, `right_index = len(orders) - 1`. Trong khi chỉ số trái nhỏ hơn chỉ số phải, hoán đổi hai phần tử rồi tăng trái, giảm phải. Dừng khi hai chỉ số gặp nhau hoặc vượt qua nhau.

## 5. Chạy tay `compact` trên 9 đơn mẫu

Ký hiệu `M` là `MOI`, `H` là `HUY`; chỉ số bắt đầu từ `0`. Thuật toán hoán đổi khi gặp `MOI` nằm bên phải vị trí ghi. Mỗi hoán đổi có hai phép gán phần tử list.

Danh sách ban đầu:

```text
[PC1001-M, PC1002-H, PC1003-M, PC1003-M, PC1004-H,
 PC1005-M, PC1005-M, PC1005-M, PC1006-M]
```

| Bước | Chỉ số đọc | Chỉ số ghi trước bước | Thao tác | Danh sách sau bước | Gán tích lũy |
|---:|---:|---:|---|---|---:|
| 1 | 0 | 0 | PC1001 là M, đã đúng chỗ | PC1001-M, PC1002-H, PC1003-M, PC1003-M, PC1004-H, PC1005-M, PC1005-M, PC1005-M, PC1006-M | 0 |
| 2 | 1 | 1 | PC1002 là H, bỏ qua | Không đổi | 0 |
| 3 | 2 | 1 | Đổi vị trí 1 và 2 | PC1001-M, PC1003-M, PC1002-H, PC1003-M, PC1004-H, PC1005-M, PC1005-M, PC1005-M, PC1006-M | 2 |
| 4 | 3 | 2 | Đổi vị trí 2 và 3 | PC1001-M, PC1003-M, PC1003-M, PC1002-H, PC1004-H, PC1005-M, PC1005-M, PC1005-M, PC1006-M | 4 |
| 5 | 4 | 3 | PC1004 là H, bỏ qua | Không đổi | 4 |
| 6 | 5 | 3 | Đổi vị trí 3 và 5 | PC1001-M, PC1003-M, PC1003-M, PC1005-M, PC1004-H, PC1002-H, PC1005-M, PC1005-M, PC1006-M | 6 |
| 7 | 6 | 4 | Đổi vị trí 4 và 6 | PC1001-M, PC1003-M, PC1003-M, PC1005-M, PC1005-M, PC1002-H, PC1004-H, PC1005-M, PC1006-M | 8 |
| 8 | 7 | 5 | Đổi vị trí 5 và 7 | PC1001-M, PC1003-M, PC1003-M, PC1005-M, PC1005-M, PC1005-M, PC1004-H, PC1002-H, PC1006-M | 10 |
| 9 | 8 | 6 | Đổi vị trí 6 và 8 | PC1001-M, PC1003-M, PC1003-M, PC1005-M, PC1005-M, PC1005-M, PC1006-M, PC1002-H, PC1004-H | 12 |

Kết quả: `kept_count = 7`, `assignment_count = 12`. Bảy đơn `MOI` giữ thứ tự tương đối: PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006. Hai đơn `HUY` nằm ở cuối. Việc hoán đổi không làm thay đổi thứ tự tương đối của các đơn `MOI` vì mỗi đơn `MOI` được đưa vào vị trí ghi theo thứ tự quét từ trái sang phải.

## 6. So sánh cách xóa bằng `remove` và dồn tại chỗ

Giả sử có `n` đơn và cần xóa `k` đơn hủy. Dùng `remove` trong vòng lặp thường phải tìm phần tử rồi dịch các phần tử phía sau để lấp khoảng trống. Nếu xóa nhiều phần tử ở đầu danh sách, tổng số phần tử bị dịch có thể xấp xỉ:

`(n - 1) + (n - 2) + ... + (n - k) = O(kn)`.

Trường hợp xấu nhất `k` tỷ lệ với `n` dẫn đến `O(n²)`. Mỗi lần xóa còn có thể phải tìm phần tử cần xóa.

Cách dồn tại chỗ quét danh sách một lượt, mỗi đơn được xét số lần hằng định: `O(n)`. Sau đó `del orders[kept_count:]` cắt một đoạn đuôi liên tục một lần. Không phải lặp lại thao tác dịch phần tử cho từng đơn hủy; các phần tử cần giữ đã được đặt đúng ở đầu danh sách. Vì vậy toàn bộ cách làm vẫn là `O(n)` thời gian và `O(1)` bộ nhớ phụ.

## 7. Độ phức tạp tổng quát

| Hàm | Thời gian | Bộ nhớ phụ | Ghi chú |
|---|---:|---:|---|
| `add_order` | `O(1)` trung bình | `O(1)` | Thêm một phần tử cuối list; kiểm tra chuỗi mã có độ dài cố định. |
| `cancel_order` | `O(n)` | `O(1)` | Duyệt một lượt để hủy mọi đơn trùng mã đang chờ. |
| `compact` | `O(n)` | `O(1)` | Một lượt đọc/ghi, hoán đổi tại chỗ. |
| `drop_cancelled` | `O(n)` | `O(1)` | Dồn một lượt và cắt đuôi một lần. |
| `merge_duplicates` | `O(n)` | `O(1)` | Một lượt đọc/ghi và cắt đuôi một lần. |
| `reverse_in_place` | `O(n)` | `O(1)` | Khoảng `n/2` lần hoán đổi. |
| `show_orders` | `O(n)` | `O(1)` | In từng đơn. |

## 8. Các bẫy đã xử lý

- Giữ thứ tự: `compact` giữ thứ tự tương đối của các đơn `MOI`; `drop_cancelled` vì vậy cũng giữ thứ tự nhận.
- Chỉ gộp liền nhau: `merge_duplicates` so sánh mã ở hai vị trí kề nhau, không dùng tập hợp để loại mã lặp toàn cục.
- Rỗng/một đơn: các vòng lặp và điều kiện chỉ số xử lý an toàn.
- Dữ liệu lớn: `drop_cancelled` và `merge_duplicates` đều là `O(n)`, không xóa từng phần tử giữa vòng lặp.
- Nhập sai: kiểm tra mã, số tiền, mã đơn cần hủy và lựa chọn menu; lỗi được thông báo thay vì làm dừng chương trình.
