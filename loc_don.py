"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    read_index = 0
    write_index = 0
    removed = 0

    # Duyệt từng phần tử một lần; ghi các đơn còn lại đè lên phần trước.
    while read_index < len(orders):
        order = orders[read_index]
        if is_cancelled(order[1]):
            removed += 1
        else:
            orders[write_index] = order
            write_index += 1
        read_index += 1

    del orders[write_index:]
    return removed


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    old_length = len(orders)
    if k <= 0:
        removed = old_length
        del orders[:]
        return removed
    if k >= old_length:
        return 0

    removed = old_length - k
    read_index = removed
    write_index = 0

    # Dời k phần tử cuối về đầu; vị trí đọc luôn ở phía sau vị trí ghi.
    while read_index < old_length:
        orders[write_index] = orders[read_index]
        read_index += 1
        write_index += 1

    del orders[write_index:]
    return removed


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    cancelled_count = remove_cancelled(orders)
    old_count = keep_last(orders, k)
    return f"Đã xóa {cancelled_count} đơn hủy, bỏ {old_count} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
