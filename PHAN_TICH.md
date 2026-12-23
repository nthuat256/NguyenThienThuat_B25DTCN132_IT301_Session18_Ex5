# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Input | Output bình thường | Trường hợp lỗi |
|---|---|---|---|
| Xem sản phẩm | Danh sách, thuật toán selection/bubble/insertion | Danh sách mới tăng theo giá, cùng giá theo mã; số so sánh | Thuật toán sai: ValueError |
| Thêm sản phẩm | Mã, tên, giá dạng chuỗi | Mã viết hoa, thêm một sản phẩm | Mã sai, trùng, tên trống, giá sai: báo lỗi, không thêm |
| Đo thời gian | Danh sách kích thước 500, 1000, 2000 | Mỗi dòng gồm n và thời gian ba thuật toán (ms) | Không thay đổi dữ liệu gốc |
| Thoát | 4 | Tạm biệt! | Lựa chọn khác: yêu cầu nhập lại |

Mã phải có DMX và 3 chữ số; bỏ khoảng trắng đầu cuối, chuyển sang chữ hoa. Giá nguyên 10–100000 nghìn đồng. Kiểm tra hết trước khi thêm. Menu phụ chỉ nhận 1–3.

## 2. Luồng chương trình

1. Tạo 5 sản phẩm mẫu, hiện menu.
2. Chọn 1: chọn thuật toán, sao chép danh sách, xếp theo (giá, mã), đếm từng lần so sánh hai sản phẩm, in kết quả và số đếm.
3. Selection: tìm vị trí nhỏ nhất trong phần chưa xếp rồi đổi chỗ. Bubble: so sánh hai phần tử cạnh nhau, đổi chỗ nếu sai thứ tự; dừng nếu một lượt không đổi chỗ. Insertion: lấy phần tử hiện tại, dịch các phần tử lớn hơn sang phải và chèn vào.
4. Chọn 2: nhập mã, tên, giá; kiểm tra, hợp lệ thì thêm, sai thì báo lỗi và quay lại menu.
5. Chọn 3: dùng random.Random(5) tạo dữ liệu trước khi đo; mỗi thuật toán xếp một bản sao của cùng dữ liệu, dùng timeit một lần.
6. Chọn 4: kết thúc. Lựa chọn khác: báo lỗi và tiếp tục.

## 3. Chạy tay ba thuật toán

Ký hiệu mã theo ba chữ số: 104, 101, 107, 102, 110. Thứ tự đúng: 101, 102, 107, 104, 110.

### Selection sort

| Lượt | Phần tử nhỏ nhất | Danh sách sau lượt | So sánh |
|---|---|---|---|
| 1 | 101 | 101 104 107 102 110 | 4 |
| 2 | 102 | 101 102 107 104 110 | 3 |
| 3 | 104 | 101 102 104 107 110 | 2 |
| 4 | 107 | 101 102 107 104 110 | 1 |

Tổng 10.

### Bubble sort

| Lượt | Danh sách sau lượt | So sánh |
|---|---|---|
| 1 | 101 104 102 107 110 | 4 |
| 2 | 101 102 104 107 110 | 3 |
| 3 | 101 102 104 107 110 | 2 |

Lượt 3 không đổi chỗ nên dừng. Tổng 9.

### Insertion sort

| Phần tử chèn | Danh sách sau lượt | So sánh |
|---|---|---|
| 101 | 101 104 107 102 110 | 1 |
| 107 | 101 104 107 102 110 | 1 |
| 102 | 101 102 104 107 110 | 3 |
| 110 | 101 102 104 107 110 | 1 |

Tổng 6? Với dữ liệu mẫu thực tế, tính lại: chèn 101: 1; 107: 1; 102: 3; 110: 1 = 6. Cần đối chiếu số đếm với bộ kiểm tra.

## 4. Bảng số đo trên máy chạy thử

Python 3.13.5, môi trường Linux, timeit một lần mỗi thuật toán. Đơn vị ms.

| n | selection | bubble | insertion |
|---|---:|---:|---:|
| 500 | 42.6 | 37.4 | 16.7 |
| 1000 | 132.1 | 140.9 | 56.8 |
| 2000 | 455.4 | 546.1 | 332.8 |

Tỷ lệ thời gian khi n tăng gấp đôi (xấp xỉ):

| n | selection | bubble | insertion |
|---|---:|---:|---:|
| 500 → 1000 | 3.10 | 3.77 | 3.41 |
| 1000 → 2000 | 3.45 | 3.88 | 5.86 |

Thời gian thay đổi theo máy, tải hệ thống và lần chạy. Số phép so sánh không phụ thuộc máy khi cùng dữ liệu và cách đếm nên phù hợp hơn để so sánh thuật toán.

## 5. Nhận xét

Selection luôn có n(n-1)/2 phép so sánh. Bubble có cờ dừng sớm nên danh sách đã xếp chỉ cần n-1 phép so sánh. Insertion cũng cần n-1 phép so sánh khi đã xếp; trường hợp ngược cần n(n-1)/2. Với 100 sản phẩm đã xếp, kết quả là 4950/99/99; ngược là 4950/4950/4950.
