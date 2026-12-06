"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tính tổng điểm bằng cách xử lý hóa đơn đầu rồi đệ quy phần còn lại."""
    # Danh sách rỗng không còn hóa đơn nào để cộng.
    if not bills:
        return 0

    # Điểm của hóa đơn đầu cộng với tổng điểm của các hóa đơn còn lại.
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn đạt ngưỡng bằng cách đệ quy phần còn lại."""
    # Danh sách rỗng có 0 hóa đơn đạt ngưỡng.
    if not bills:
        return 0

    # Tính đóng góp của hóa đơn đầu rồi cộng số hóa đơn đạt ngưỡng ở phần còn lại.
    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


def largest(bills):
    """Trả hóa đơn lớn nhất bằng cách so sánh đầu danh sách với phần còn lại."""
    # Danh sách rỗng không có hóa đơn lớn nhất.
    if not bills:
        return None

    # Tìm lớn nhất trong phần còn lại trước.
    largest_in_rest = largest(bills[1:])
    if largest_in_rest is None or bills[0] > largest_in_rest:
        return bills[0]
    return largest_in_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"

    # Chỉ chấp nhận chuỗi chữ số, cho phép khoảng trắng ở hai đầu.
    cleaned_text = str(amount_text).strip()
    if not cleaned_text or any(character < "0" or character > "9" for character in cleaned_text):
        raise ValueError(error_message)

    try:
        amount = int(cleaned_text)
    except ValueError:
        raise ValueError(error_message) from None
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)

    # Chỉ cập nhật lịch sử sau khi dữ liệu đã vượt qua mọi kiểm tra.
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
