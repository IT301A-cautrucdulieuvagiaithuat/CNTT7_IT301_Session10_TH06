# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem màn hình | Chọn `1` | Danh sách đơn theo dạng `Mã | Món`, rồi `Đang hiện N/6 đơn` | Không có |
| Thêm đơn | Chọn `2`, nhập tên món (`str`) | `Đã thêm JBxxx: Tên món.`; nếu đủ 6 đơn thì thêm `JBxxx rời màn hình.` | `Lỗi: Tên món phải có từ 1 đến 40 ký tự` |
| Bếp làm xong | Chọn `3`, nhập mã đơn (`str`) | `Đã xong JBxxx: Tên món.` | `Lỗi: Đơn JBxxx không có trên màn hình` |
| Đo ba cách | Chọn `4` | Bảng thời gian cho N = 1000, 2000, 4000 | Không có |
| Thoát | Chọn `5` | `Bếp đóng ca. Tạm biệt!` | Không có |
| Chọn sai | Nhập khác `1`-`5` | Không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. `main()` tạo màn hình mẫu bằng `make_board()` với 5 đơn và mã từ `JB001` đến `JB005`.
2. Chương trình in menu, đọc lựa chọn và bỏ khoảng trắng hai đầu.
3. Với lựa chọn `1`, duyệt `board.orders` và in từng đơn cùng số đơn đang hiện.
4. Với lựa chọn `2`, gọi `add_order()`; hàm bỏ khoảng trắng tên món, kiểm tra độ dài, cấp mã mới và thêm vào deque.
5. Khi màn hình đã đủ 6 đơn, `add_order()` lấy đơn đầu tiên làm đơn bị đẩy ra rồi `append()` tự loại đơn đó; menu thông báo đơn rời màn hình.
6. Với lựa chọn `3`, chuẩn hóa mã thành chữ hoa và gọi `finish()`; nếu không tìm thấy thì báo lỗi đúng mẫu.
7. Với lựa chọn `4`, `bench_window(SIZES)` đo ba cách và in bảng kết quả.
8. Với lựa chọn `5`, in lời tạm biệt và kết thúc vòng lặp. Lựa chọn khác thì báo lỗi và quay lại menu.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | O(N) | O(mN) |
| cắt lát | O(N) | O(mN) |
| deque(maxlen) | O(1) | O(m) |

`del items[0]` phải dịch toàn bộ phần tử còn lại sang trái nên tốn O(N). Cắt lát `items[-n:]` phải tạo danh sách mới có N phần tử nên cũng tốn O(N). `deque(maxlen=n)` giữ tối đa N phần tử và `append()` tự loại đầu deque với chi phí O(1), nên phù hợp nhất cho màn hình bếp.

Phiên bản Python, máy đo:

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 8.913 | 39.099 | 0.623 |
| 2.000 | 12.389 | 69.956 | 0.592 |
| 4.000 | 21.780 | 130.813 | 0.601 |

Phiên bản Python: 3.14.5 (64-bit). Máy đo: Windows 11, `Windows-11-10.0.26100-SP0`. Các số là thời gian một lần đo với `m = 20.000`, lấy từ `bench_window((1000, 2000, 4000))`.

## 4. finish và kết luận

`finish(board, text)` bỏ khoảng trắng hai đầu và đổi mã về chữ hoa. Nó duyệt các đơn trên màn hình, tìm đúng mã, dùng `remove()` để bỏ đơn và trả về tuple `(mã, món)`. Nếu không thấy mã, hàm báo `ValueError("Đơn <mã> không có trên màn hình")` với mã đã chuẩn hóa.

Kết luận: `deque(maxlen=SCREEN_SIZE)` là cấu trúc phù hợp cho màn hình bếp vì tự giữ N đơn gần nhất, không cần tự xóa và thao tác thêm là O(1). Kết quả đo cho thấy thời gian deque gần như không đổi khi N tăng, trong khi hai cách dùng list tăng theo N. Với bài này, `deque(maxlen=6)` vừa đáp ứng giới hạn màn hình vừa giữ được thứ tự đơn từ cũ đến mới.
