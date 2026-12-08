# PHÂN TÍCH - MB BANK STATEMENT CLI

## 1. Input / Output

Lịch sử là list các giao dịch `[mã, nội dung, số tiền]`, xếp từ cũ đến mới.
Số tiền âm là tiền ra; sao kê hiển thị giao dịch mới nhất trước.

| Chức năng | Input | Output / thay đổi |
|---|---|---|
| Xem sao kê | `k`, số nguyên không âm | In tối đa `k` giao dịch mới nhất trước, định dạng `<mã> | <nội dung> | <+/-tiền>`. Lịch sử rỗng thì không in giao dịch; `k` lớn hơn lịch sử thì in tất cả. `k` sai hoặc âm báo lỗi và quay về menu. |
| Ghi giao dịch | Nội dung, số nguyên có dấu khác 0 | Tự sinh mã MB, thêm giao dịch vào cuối lịch sử và báo mã/số tiền. Nội dung trống hoặc số tiền sai bị từ chối với thông báo quy định. |
| Quan sát dung lượng | `n` từ 1 đến 100 | In mốc ban đầu `(0, getsizeof)` và mỗi mốc append làm dung lượng đổi. `n` sai báo lỗi. |
| Đo hai cách | Không có | In thời gian `statement_slow` và `latest_first` với 20.000, 40.000 và 80.000 giao dịch. |
| Thoát | Chọn `5` | Kết thúc vòng lặp. |

Menu chính chỉ nhận `1`–`5`. Mã tiền tệ định dạng theo dấu chấm phân cách hàng nghìn và luôn có dấu `+` hoặc `-`, ví dụ `+120.000đ`.

## 2. Luồng chương trình

1. Tạo lịch sử mẫu bằng `make_txs()`.
2. In menu chính; lựa chọn 1 đọc `k` rồi duyệt lịch sử từ cuối để in tối đa `k` phần tử.
3. Lựa chọn 2 đọc nội dung và số tiền; kiểm tra nội dung không trắng và số tiền khớp số nguyên có dấu, sau đó loại số 0. Chỉ khi hợp lệ mới sinh mã và thêm giao dịch.
4. Lựa chọn 3 xác thực `n` trong khoảng 1–100, sau đó in các mốc trả về bởi `capacity_steps(n)`.
5. Lựa chọn 4 dựng dữ liệu mỗi cỡ và đo hai hàm bằng `perf_counter`.
6. Lặp lại đến khi chọn thoát; input/menu sai không kết thúc chương trình.

## 3. Độ phức tạp và số phần tử dịch

Khi `statement_slow` dựng sao kê từ `n` giao dịch, lần chèn thứ nhất dịch 0 phần tử,
lần thứ hai dịch 1, ..., lần thứ `n` dịch `n-1`. Tổng là
`0 + 1 + ... + (n-1) = n(n-1)/2`, nên thời gian `O(n²)`.
`latest_first` đọc các chỉ số từ `n-1` xuống `0` rồi append mỗi giao dịch một lần,
không sửa lịch sử và chạy `O(n)` thời gian, `O(n)` cho list sao kê kết quả.

### Đo thời gian trên máy này

Một lần đo bằng `time.perf_counter` trên Python 3.13.14; chỉ đo thời gian dựng
sao kê, không tính tạo dữ liệu. Thời gian thực tế thay đổi theo tải máy.

| n | insert(0) (ms) | đọc từ cuối (ms) | tăng slow khi n gấp đôi | tăng mới khi n gấp đôi |
|---:|---:|---:|---:|---:|
| 20.000 | 216.2 | 0.91 | - | - |
| 40.000 | 839.7 | 3.35 | 3.88x | 3.68x |
| 80.000 | 3033.8 | 5.49 | 3.61x | 1.64x |

Các số đo cho thấy bản `insert(0)` tăng gần bốn lần khi gấp đôi dữ liệu, phù hợp
với `O(n²)`. Bản đọc từ cuối tăng gần tuyến tính; sai khác ở cỡ 40.000–80.000
chịu ảnh hưởng của biến động thời gian chạy và cấp phát bộ nhớ.

## 4. Mốc dung lượng list với n = 40

Đo bằng `sys.getsizeof` trên Python 3.13.14 tại máy chạy. Giá trị đầu là list
rỗng. Mỗi hàng sau là số phần tử đầu tiên làm dung lượng tăng; cột cuối là phần
byte tăng so với mốc ngay trước đó.

| Số phần tử | getsizeof (byte) | Tăng thêm (byte) |
|---:|---:|---:|
| 0 | 56 | - |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

Dung lượng không nhất thiết bằng số phần tử hiện có: `append` thường dùng các
ô dự trữ sẵn. Khi hết chỗ, Python cấp vùng lớn hơn và có thể chép các tham chiếu
sang đó; việc này thỉnh thoảng tốn `O(n)`. Vì dung lượng được tăng thêm theo
nấc, chi phí cấp phát/chép được dàn đều trên nhiều lần append, nên append có
chi phí trung bình khấu hao `O(1)` và thêm `n` phần tử tổng thể `O(n)`.
