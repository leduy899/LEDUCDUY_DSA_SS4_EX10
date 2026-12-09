Phân tích và thiết kế: định dạng số tiền trên biên lai

1. Input / Output

| Hàm | Đầu vào | Trả về thông thường | Các trường hợp biên |
|---|---|---|---|
| format_money(amount) | Số nguyên amount | Chuỗi số, mỗi nhóm ba chữ số cách nhau bằng dấu chấm | 0 thành "0"; số dưới 1.000 giữ nguyên; số âm đặt - ở đầu; nhóm cuối luôn đủ ba chữ số, ví dụ 1005 thành "1.005" |
| receipt_line(name, amount) | Chuỗi tên và số nguyên amount | Chuỗi Chuyển tiền cho <tên>: <số tiền>đ | Tên được gộp khoảng trắng; tên rỗng sau khi chuẩn hóa thành "Không rõ người nhận"; số âm vẫn được định dạng đúng |

2. Ba câu hỏi kiểm tra cho format_money

1. Trường hợp cơ sở: amount < 1000, khi đó trả về trực tiếp str(amount). Số âm được đổi dấu trước khi đi vào phần đệ quy.
2. Ghép kết quả nhỏ hơn: định dạng amount // 1000 trước, rồi nối dấu chấm và amount % 1000 đã đệm đủ ba chữ số.
3. Tiến về cơ sở: mỗi lần gọi đệ quy thay amount bằng amount // 1000, làm số chữ số giảm ít nhất ba cho tới khi còn dưới 1.000.

3. Chạy tay format_money(1005000)

| Lời gọi | amount | Phần đầu (// 1000) | Ba chữ số cuối (% 1000) | Trả về khi quay lên |
|---|---:|---:|---:|---|
| 1 | 1.005.000 | 1.005 | 000 | 1.005.000 |
| 2 | 1.005 | 1 | 005 | 1.005 |
| 3 | 1 | — | — | 1 |

Khi quay lên, lời gọi 2 ghép "1" với ".005" thành "1.005". Lời gọi 1 ghép "1.005" với ".000" thành "1.005.000".

Cách viết nhanh sai nếu nối trực tiếp str(amount % 1000) mà không đệm số 0: lời gọi với 1005 sẽ nối "1" và "5" thành "1.5"; lời gọi ngoài cùng nối thêm "0" thành "1.5.0". Mỗi nhóm sau nhóm đầu phải luôn có đủ ba chữ số.

4. Xử lý số âm

Xử lý dấu trước khi đệ quy: với số âm, trả về "-" + format_money(-amount). Nhờ đó phép chia và phép lấy dư chỉ làm việc với số không âm, dấu trừ chỉ xuất hiện đúng một lần ở đầu và không làm sai nhóm cuối.

5. Số lời gọi với số có d chữ số

Với số không âm có d chữ số, số lời gọi là ceil(d / 3) (ít nhất một lời gọi). Số âm cần thêm một lời gọi bọc để đặt dấu trừ. Số tiền thực tế có số chữ số nhỏ nên không đáng lo RecursionError; số nguyên có hàng nghìn chữ số vẫn có thể chạm giới hạn đệ quy của Python.

6. Cách chuyển chuỗi và độ phức tạp

Không bắt buộc dùng đệ quy để định dạng chuỗi: có thể chuyển số thành chuỗi rồi nhóm/chèn dấu chấm từ phải sang. Ưu điểm là không phụ thuộc độ sâu call stack; nhược điểm là phải xử lý riêng dấu âm và cẩn thận vị trí nhóm đầu tiên. Bài này dùng chia cho 1.000 để thể hiện đệ quy và giữ đúng nhóm ba chữ số.

Gọi d là số chữ số của số tiền và n là giá trị tuyệt đối của số tiền. Có O(d) lần gọi, nhưng mỗi lần nối chuỗi có thể sao chép phần kết quả đã tạo; tổng thời gian theo số ký tự là O(d²), tương đương O((log n)²) theo giá trị n. Bộ nhớ cực đại cho call stack và chuỗi kết quả là O(d) (tương đương O(log n)).

7. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy |
|---|---|---|
| format_money(0) | "0" | "0" |
| format_money(950) | "950" | "950" |
| format_money(1000) | "1.000" | "1.000" |
| format_money(1005) | "1.005" | "1.005" |
| format_money(45000) | "45.000" | "45.000" |
| format_money(1234567) | "1.234.567" | "1.234.567" |
| format_money(1000005) | "1.000.005" | "1.000.005" |
| format_money(2500000000) | "2.500.000.000" | "2.500.000.000" |
| format_money(-1500000) | "-1.500.000" | "-1.500.000" |
| receipt_line("  Nguyễn   Văn An ", 1005000) | "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ" | "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ" |
| receipt_line("   ", 20000) | "Chuyển tiền cho Không rõ người nhận: 20.000đ" | "Chuyển tiền cho Không rõ người nhận: 20.000đ" |
