"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền].
Các thao tác dọn danh sách sửa trực tiếp list, không tạo list kết quả.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn MOI; chuẩn hóa mã và kiểm tra mã/số tiền trước khi thêm."""
    import re

    normalized_code = str(code).strip().upper()
    if re.fullmatch(r"PC[0-9]{4}", normalized_code) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount = int(str(amount_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [normalized_code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Hủy tất cả đơn cùng mã đang MOI; báo lỗi nếu không tìm thấy."""
    normalized_code = str(code).strip().upper()
    cancelled = 0

    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")
    return cancelled


def compact(orders):
    """Đưa MOI lên đầu ổn định, HUY về cuối; một lượt, tại chỗ.

    Dùng hai chỉ số đọc/ghi. Khi gặp MOI ở vị trí khác vị trí ghi,
    hoán đổi hai phần tử để đơn HUY bị đẩy về vùng cuối. Số gán đếm
    số phép gán phần tử list (mỗi lần hoán đổi tính hai phép gán).
    Trả về (số đơn MOI, số lần gán phần tử vào list).
    """
    write_index = 0
    assignment_count = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                # Hoán đổi tại chỗ; thứ tự tương đối của nhóm MOI được giữ.
                orders[write_index], orders[read_index] = orders[read_index], orders[write_index]
                assignment_count += 2
            write_index += 1

    return write_index, assignment_count


def drop_cancelled(orders):
    """Bỏ HUY tại chỗ: dồn MOI rồi cắt phần đuôi đúng một lần."""
    kept_count, _ = compact(orders)
    removed_count = len(orders) - kept_count
    del orders[kept_count:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các mã trùng liền nhau, giữ đơn đầu mỗi nhóm; tại chỗ, một lượt."""
    if not orders:
        return 0

    write_index = 1
    for read_index in range(1, len(orders)):
        # So sánh với phần tử ngay trước trong dữ liệu gốc.
        if orders[read_index][0] != orders[read_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed_count = len(orders) - write_index
    del orders[write_index:]
    return removed_count


def reverse_in_place(orders):
    """Đảo list tại chỗ bằng hai chỉ số tiến từ hai đầu vào giữa."""
    left_index = 0
    right_index = len(orders) - 1

    while left_index < right_index:
        orders[left_index], orders[right_index] = orders[right_index], orders[left_index]
        left_index += 1
        right_index -= 1
