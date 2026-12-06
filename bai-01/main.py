"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """In menu chính."""
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """In danh sách hóa đơn, tổng điểm và hạng hiện tại."""
    if not bills:
        print("Chưa có hóa đơn nào.")
    else:
        for index, amount in enumerate(bills, start=1):
            print(f"{index}. {money(amount)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Nhận ngưỡng hợp lệ và in số hóa đơn đạt ngưỡng."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    if not threshold_text or any(character < "0" or character > "9" for character in threshold_text):
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    try:
        threshold = int(threshold_text)
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    if threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    number_of_bills = count_big(bills, threshold)
    print(f"Có {number_of_bills} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Lặp menu đến khi khách chọn thoát; dữ liệu sai không kết thúc chương trình."""
    bills = make_bills()
    first_menu = True

    while True:
        if not first_menu:
            print()
        show_menu()
        first_menu = False

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Dừng gọn nếu đầu vào đã kết thúc.
            return

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amount_text = input("Số tiền hóa đơn (đồng): ")
            try:
                amount = add_bill(bills, amount_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            largest_bill = largest(bills)
            if largest_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(largest_bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
