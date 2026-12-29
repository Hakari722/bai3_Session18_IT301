# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Lựa chọn menu phụ (str: 1 hoặc 2) | Danh sách suất đã xếp (mã, giờ, tên phim, số ghế trống hoặc Hết vé nếu 0 ghế) và dòng (xếp xong sau k lượt) | Menu phụ khác 1 và 2: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.; lịch rỗng vẫn giữ nguyên |
| 2. Thêm suất chiếu | Mã suất (str), tên phim (str), giờ chiếu (str), số ghế trống (str) | Đã thêm suất MÃ | Mã trống hoặc trùng: Lỗi: Mã suất trống hoặc đã có: MÃ; tên trống: Lỗi: Tên phim không được để trống; giờ sai: Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59; ghế sai: Lỗi: Số ghế phải là số nguyên từ 0 đến 200 |
| 3. Đặt vé | Mã suất (str), số vé (str) | Đặt vé thành công. Còn k ghế | Mã không có: Lỗi: Không có suất MÃ; số vé ngoài 1–10 hoặc không phải số nguyên: Lỗi: Số vé phải từ 1 đến 10; đặt quá số ghế còn lại: Lỗi: Suất MÃ chỉ còn k ghế |
| Menu chính | Lựa chọn chức năng (str, kỳ vọng 1–4) | Gọi chức năng 1–3; chọn 4 in Tạm biệt! và thoát | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo danh sách suất chiếu mẫu bằng make_shows() gồm 5 suất từ S1 đến S5.
2. Vào vòng lặp vô hạn: in menu chính và đọc lựa chọn của người dùng (bỏ khoảng trắng hai đầu).
3. Nếu chọn 1: in menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống) và đọc lựa chọn phụ.
   - Nếu chọn 1 hoặc 2: gọi sort_shows(shows, mode) với mode là gio hoặc ghe để lấy bản sao đã sắp xếp và số lượt, in từng suất (0 ghế in Hết vé) rồi in số lượt.
   - Nếu chọn khác 1 và 2: in Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.
4. Nếu chọn 2: đọc mã suất, tên phim, giờ chiếu, số ghế; gọi add_show để kiểm tra toàn bộ điều kiện hợp lệ trước khi thêm vào cuối danh sách shows. Nếu có ValueError thì in Lỗi: kèm thông báo.
5. Nếu chọn 3: đọc mã suất và số vé; gọi book để tìm suất, kiểm tra số vé 1–10 và không vượt số ghế còn lại trước khi trừ. Nếu có ValueError thì in Lỗi: kèm thông báo.
6. Nếu chọn 4: in Tạm biệt! và thoát vòng lặp.
7. Lựa chọn khác 1–4: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và quay lại đầu vòng lặp.

## 3. Hàm so sánh cho hai cách xếp

Hàm kiểm tra suất first đứng trước suất second theo tiêu chí mode:

- Khi xếp theo giờ chiếu (mode gio): so sánh cặp (giờ chiếu tăng dần, mã suất tăng dần). Suất có giờ sớm hơn đứng trước; nếu cùng giờ thì suất có mã nhỏ hơn theo thứ tự từ điển đứng trước.
- Khi xếp theo ghế trống (mode ghe): so sánh cặp (-số ghế trống tăng dần, mã suất tăng dần), tức số ghế trống nhiều hơn đứng trước; nếu cùng số ghế thì mã suất nhỏ hơn đứng trước (ví dụ S1 đứng trước S5 khi cùng 42 ghế).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. Tạo bản sao rows từ danh sách gốc shows để không làm đổi thứ tự gốc.
2. Nếu danh sách rỗng (n = 0) thì trả về ([], 0).
3. Khởi tạo số lượt passes = 0.
4. Lặp i từ 0 đến n - 2:
   - Đặt cờ swapped = False.
   - Lặp j từ 0 đến n - 2 - i: nếu phần tử tại j + 1 đứng trước phần tử tại j theo hàm so sánh thì hoán đổi hai phần tử và đặt swapped = True.
   - Tăng passes thêm 1.
   - Nếu swapped vẫn là False thì thoát vòng lặp sớm.
5. Trả về (rows, passes).

### Lưu đồ

```mermaid
flowchart TD
    A[Bat dau: sao chep rows, n = len rows, passes = 0] --> B{n == 0?}
    B -- Co --> C[Tra ve rows va 0]
    B -- Khong --> D[i = 0]
    D --> E{i < n - 1?}
    E -- Khong --> K[Tra ve rows va passes]
    E -- Co --> F[swapped = False, j = 0]
    F --> G{j < n - 1 - i?}
    G -- Co --> H{rows j+1 dung truoc rows j?}
    H -- Co --> I[Hoan doi rows j va j+1, swapped = True]
    H -- Khong --> J[Tang j len 1]
    I --> J
    J --> G
    G -- Khong --> L[passes += 1]
    L --> M{swapped == False?}
    M -- Co --> K
    M -- Khong --> N[Tang i len 1]
    N --> E
```

### Chạy tay xếp theo giờ trên 5 suất mẫu

Danh sách ban đầu: S1 (19:30), S2 (09:15), S3 (14:00), S4 (10:45), S5 (21:50).

| Lượt | Các phép đổi chỗ | List sau lượt | Cờ swapped |
|---|---|---|---|
| 1 (i = 0) | S2 đổi với S1; S3 đổi với S1; S4 đổi với S1 | S2, S3, S4, S1, S5 | True |
| 2 (i = 1) | S4 đổi với S3 | S2, S4, S3, S1, S5 | True |
| 3 (i = 2) | Không có đổi chỗ nào | S2, S4, S3, S1, S5 | False |

Sau lượt 3, cờ swapped là False nên thuật toán dừng sớm (tổng 3 lượt).

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy:** Ở lượt 2 vẫn có một lần đổi chỗ (swapped = True) nên thuật toán chưa thể chắc chắn danh sách đã đúng thứ tự hoàn toàn. Thuật toán bắt buộc phải kiểm tra thêm một lượt nữa (lượt 3); chỉ khi đi hết lượt mà không phát sinh đổi chỗ nào (swapped = False) thì mới đủ căn cứ kết luận dãy đã có thứ tự và dừng.
