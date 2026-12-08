"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import (
    make_orders,
    money,
    add_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """In từng đơn theo số thứ tự, mã, trạng thái và số tiền."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        code, status, amount = order
        print(f"{index}. {code} | {status} | {money(amount)}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ để bỏ đơn hủy, gộp đơn trùng hoặc đảo thứ tự."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        removed_count = drop_cancelled(orders)
        print(f"Đã bỏ {removed_count} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        merged_count = merge_duplicates(orders)
        print(f"Đã gộp {merged_count} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính; lỗi dữ liệu được báo và chương trình tiếp tục."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            code = input("Mã đơn: ")
            amount_text = input("Số tiền: ")
            try:
                order = add_order(orders, code, amount_text)
                print(f"Đã nhận đơn {order[0]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Mã đơn: ")
            try:
                cancelled_count = cancel_order(orders, code)
                print(f"Đã hủy {cancelled_count} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            clean_menu(orders)
        elif choice == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
