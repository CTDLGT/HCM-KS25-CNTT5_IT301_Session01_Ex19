# Phân tích và thiết kế công cụ tra cứu đơn hàng

> Tài liệu tham khảo do Codex tạo. Đề quy định AI-0 cho phần chính và AI-1 cho phần nghiên cứu mở rộng. Người học tự viết phần chính và tự kiểm chứng phần nghiên cứu trước khi nộp.

## 1. Input và Output

`orders` là danh sách đơn. Mỗi đơn có các trường chuỗi `code`, `buyer` và `status`. Các hàm giữ nguyên bản ghi và thứ tự của danh sách.

| Hàm | Đầu vào | Kết quả | Trường hợp biên |
|---|---|---|---|
| `find_order` | `orders` và mã đơn | Cặp vị trí tính từ 1 và số đơn đã xét | Không thấy trả về `(None, n)`. Danh sách rỗng trả về `(None, 0)`. |
| `count_status` | `orders` và trạng thái | Số nguyên đếm số đơn cùng trạng thái, bỏ qua hoa thường | Không có đơn khớp thì trả về `0`. |
| `orders_of` | `orders` và mã khách | Danh sách mã đơn theo thứ tự gốc | Khách chưa có đơn thì trả về `[]`. |
| `duplicate_codes` | `orders` | Danh sách mã trùng theo thứ tự tăng dần | Mã gặp từ ba lần trở lên vẫn chỉ vào kết quả một lần. Không có mã trùng thì trả về `[]`. |
| `handle` | `orders` và dòng lệnh | Chuỗi thông báo | Khoảng trắng dư và hoa thường của tên lệnh được xử lý. Dòng rỗng, lệnh lạ và tham số thiếu cho thông báo riêng. |

## 2. Cách làm

- `find_order` duyệt từ đầu, đếm vị trí bằng `enumerate` và dừng khi tìm thấy. Gặp ở đầu là tốt nhất. Gặp cuối hoặc không có phải duyệt hết.
- `count_status` chuẩn hóa hoa thường rồi đếm mọi đơn khớp. Với danh sách không rỗng, hàm luôn duyệt hết.
- `orders_of` duyệt theo thứ tự gốc và thêm mã của khách đúng vào kết quả. Hàm luôn duyệt hết. Số mã thu được từ 0 đến `n`.
- `duplicate_codes` sắp xếp bản sao danh sách mã rồi so các cặp kề nhau. Python có thể sắp xếp trong thời gian tuyến tính khi đầu vào đã có thứ tự thuận hoặc nghịch. Trường hợp xấu nhất tốn O(n log n).
- `handle` tách theo khoảng trắng, chuẩn hóa tên lệnh và mã đơn hoặc mã khách, rồi gọi hàm tương ứng. Trạng thái nhiều từ được ghép bằng một dấu cách.

## 3. Hai cách tìm mã trùng

So từng cặp cần đến `200.000 × 199.999 / 2 = 19.999.900.000` cặp trong trường hợp xấu nhất. Sau đó vẫn cần bảo đảm mỗi mã chỉ ghi một lần và kết quả có thứ tự.

Khi sắp xếp bản sao, các mã giống nhau đứng cạnh nhau. Chỉ cần duyệt 199.999 cặp kề nhau sau khi sắp xếp. Nếu mã hiện tại giống mã trước, chỉ ghi khi nó khác mã cuối cùng đã ghi. Cách này dùng thêm bộ nhớ O(n), chạy dưới 3 giây trong bộ kiểm tra và giữ nguyên dữ liệu nguồn.

```text
mã_đã_xếp ← sắp xếp bản sao các mã đơn
kết_quả ← danh sách rỗng
Với mỗi vị trí i từ vị trí thứ hai đến hết
    mã ← mã_đã_xếp[i]
    Nếu mã bằng mã_đã_xếp[i − 1]
        Nếu kết_quả rỗng hoặc mã khác phần tử cuối của kết_quả
            Thêm mã vào kết_quả
Trả về kết_quả
```

Ví dụ `[DH3, DH1, DH3, DH3]` thành `[DH1, DH3, DH3, DH3]`. Cặp `DH3` đầu tiên thêm mã vào kết quả. Cặp kế tiếp gặp đúng mã cuối đã ghi nên bỏ qua.

## 4. Độ phức tạp

`n` là số đơn. Bảng xem độ dài mỗi trường chuỗi là hữu hạn cố định và tính bộ nhớ giữ kết quả.

| Hàm | Thời gian tốt nhất | Thời gian xấu nhất | Bộ nhớ phụ |
|---|---|---|---|
| `find_order` | O(1) | O(n) | O(1) |
| `count_status` | O(n) | O(n) | O(1) |
| `orders_of` | O(n) | O(n) | O(k) với `k` là số đơn của khách, tối đa O(n) |
| `duplicate_codes` | O(n) | O(n log n) | O(n) |

## Nghiên cứu mở rộng

CPython dùng bảng băm cho `dict`. Hàm băm cho vị trí để bắt đầu tìm khóa, nên một lần tra cứu thường chỉ kiểm tra một vài vị trí. Khi các khóa va chạm, Python dò thêm vị trí và kiểm tra khóa. Chi phí tra cứu trung bình thường là O(1) khi hàm băm phân bố tốt. `Counter` kế thừa `dict` và lưu tần suất của từng mã.

Bản `Counter` đếm rồi giữ các mã có tần suất ít nhất hai. Khi duyệt bộ đếm, các mã xuất hiện theo thứ tự được gặp lần đầu. Gọi `sorted` trên các mã trùng để kết quả tăng dần. Nếu có `u` mã khác nhau và `d` mã trùng, cách này dùng O(u + d) bộ nhớ và O(n + d log d) thời gian trung bình.

`python nghien_cuu.py` tạo 200.000 đơn với 150.000 mã khác nhau, trộn bằng `Random(19)` rồi kiểm tra hai cách trả về cùng 50.000 mã trùng. Mỗi phép đo lấy đợt nhanh nhất trong 5 đợt, mỗi đợt 3 lượt. Máy chạy Python 3.12.9 trên Windows 11 với bộ xử lý Intel64 Family 6 Model 186 Stepping 3.

| Cách làm | Giây mỗi lượt |
|---|---:|
| Sắp xếp bản sao | 0,139418 |
| Counter và sắp xếp kết quả | 0,276242 |

Sắp xếp bản sao nhanh hơn trên lần đo và bộ dữ liệu này. Thời gian thực tế còn phụ thuộc vào số mã phân biệt, số mã trùng và thứ tự đầu vào.

- Cách CPython cài đặt bảng băm. [Python Design FAQ](https://docs.python.org/3.12/faq/design.html#how-are-dictionaries-implemented-in-cpython)
- Bộ đếm và thứ tự các khóa. [Python collections.Counter](https://docs.python.org/3.12/library/collections.html#collections.Counter)
- Cách đo lặp lại. [Python timeit](https://docs.python.org/3.12/library/timeit.html)
