# Phân tích và thiết kế: thẻ thành viên Highlands Coffee

## 1. Input và output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên hoặc dữ liệu sai |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Lịch sử hóa đơn hiện tại | Mỗi hóa đơn in một dòng theo thứ tự cũ trước, mới sau; cuối cùng in tổng điểm và hạng. Với dữ liệu mẫu: `Điểm: 51 - Hạng: Bạc`. | Lịch sử rỗng: in `Chưa có hóa đơn nào.`, sau đó điểm 0 và hạng `Thành viên`. Hóa đơn dưới 10.000đ đóng góp 0 điểm; hóa đơn 10.000đ đóng góp 1 điểm. |
| 2. Thêm hóa đơn | Chuỗi số tiền từ bàn phím | Thêm số tiền vào cuối lịch sử; in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Chấp nhận số nguyên từ 1.000 đến 5.000.000. Chuỗi không phải chữ số, số ngoài khoảng hoặc chuỗi rỗng: in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử không đổi. |
| 3. Đếm hóa đơn lớn | Ngưỡng từ bàn phím | Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng, rồi in `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng phải là số nguyên dương. Nếu không hợp lệ, in `Lỗi: Ngưỡng phải là số nguyên dương`. Hóa đơn bằng ngưỡng vẫn được tính. Danh sách rỗng cho kết quả 0. |
| 4. Hóa đơn lớn nhất | Lịch sử hóa đơn hiện tại | In `Hóa đơn lớn nhất: <tiền>`. | Danh sách rỗng: hàm `largest` trả `None`, menu in `Chưa có hóa đơn nào.`. Một phần tử thì phần tử đó là lớn nhất. |
| 5. Thoát | Lựa chọn `5` | In `Cảm ơn quý khách. Hẹn gặp lại!` rồi kết thúc chương trình. | Lựa chọn menu không phải số từ 1 đến 5: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. |

Số tiền hiển thị có dấu chấm phân cách hàng nghìn và hậu tố `đ`, ví dụ `120.000đ`. Hàm nghiệp vụ chỉ xử lý dữ liệu; việc nhập và in được thực hiện ở chương trình menu.

## 2. Luồng chương trình

```text
bills = bản sao của lịch sử mẫu
lặp:
    in menu và đọc lựa chọn
    nếu lựa chọn là 1: in lịch sử, tổng điểm và hạng
    nếu lựa chọn là 2:
        đọc số tiền
        thử kiểm tra và thêm hóa đơn
        nếu sai: in thông báo lỗi, giữ nguyên lịch sử
        nếu đúng: tính lại tổng điểm và in kết quả
    nếu lựa chọn là 3:
        đọc ngưỡng
        nếu không phải số nguyên dương: in thông báo lỗi
        nếu đúng: đếm hóa đơn đạt ngưỡng và in kết quả
    nếu lựa chọn là 4: tìm và in hóa đơn lớn nhất hoặc thông báo lịch sử rỗng
    nếu lựa chọn là 5: in lời chào, kết thúc vòng lặp
    nếu lựa chọn khác: in lỗi lựa chọn, quay lại menu
```

## 3. Ba hàm đệ quy

Mỗi bước xử lý phần tử đầu danh sách rồi gọi lại chính hàm đó với `bills[1:]`. Danh sách truyền vào ngắn đi một phần tử trong mỗi lần gọi; do đó sau hữu hạn lần gọi nó trở thành danh sách rỗng.

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `total_points(bills)` | Nếu danh sách rỗng, trả `0`. | Trả `bills[0] // 10000 + total_points(bills[1:])`. | Mỗi lần gọi bỏ một hóa đơn; độ dài giảm đến 0. |
| `count_big(bills, threshold)` | Nếu danh sách rỗng, trả `0`. | Cộng 1 nếu hóa đơn đầu `>= threshold`, ngược lại cộng 0; sau đó cộng `count_big(bills[1:], threshold)`. | Mỗi lần gọi bỏ một hóa đơn; độ dài giảm đến 0. |
| `largest(bills)` | Nếu danh sách rỗng, trả `None`. | Tìm lớn nhất của phần còn lại rồi so sánh với hóa đơn đầu. | Mỗi lần gọi bỏ một hóa đơn; độ dài giảm đến 0. Khi danh sách ban đầu có một phần tử, lời gọi với danh sách rỗng trả `None` để phần tử đó được chọn. |

Chuỗi lời gọi và kết quả của `total_points([45000, 120000, 59000])`:

```text
total_points([45000, 120000, 59000])
= 45000 // 10000 + total_points([120000, 59000])
= 4 + 120000 // 10000 + total_points([59000])
= 4 + 12 + 59000 // 10000 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

Ba hàm chỉ đọc các phần tử và tạo lát cắt danh sách khi gọi đệ quy; chúng không thay đổi lịch sử gốc.

## 4. Hội viên có 5.000 hóa đơn

Với giới hạn đệ quy mặc định thường dùng của Python (xấp xỉ 1.000 mức gọi), các hàm đệ quy này sẽ gọi sâu đến khoảng 5.000 mức và có thể phát sinh `RecursionError` trước khi tính xong. Python không tự tối ưu lời gọi đệ quy đuôi để biến chúng thành vòng lặp. Ngoài độ sâu ngăn xếp O(n), cách tạo `bills[1:]` sao chép phần còn lại ở mỗi bước còn có thể tốn tổng thời gian và bộ nhớ O(n²). Muốn xử lý lịch sử lớn như vậy trong ứng dụng thực tế cần cách tiếp cận khác hoặc thay đổi có kiểm soát giới hạn đệ quy; bài này giữ đệ quy theo yêu cầu luyện tập.
