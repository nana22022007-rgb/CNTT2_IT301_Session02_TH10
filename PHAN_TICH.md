# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output & Luồng chương trình

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem top k** | `k_text` (`str` chuyển sang `int > 0`) | `k` dòng dạng `<hạng>. <tên> - <điểm> điểm` (điểm cao trước; bằng điểm xếp theo thứ tự đăng ký trước) | - **Bẫy 1** (bằng điểm): người đăng ký trước (chỉ số nhỏ hơn) xếp trên.<br>- **Bẫy 2** (`k > len(players)`): in tất cả người chơi; danh sách rỗng: in `Danh sách người chơi trống.`<br>- **Bẫy 3**: không làm đổi danh sách đăng ký gốc; 200.000 người < 2 giây.<br>- **Bẫy 5** (`k <= 0`, số thực, chữ, rỗng): `Lỗi: Số người phải là số nguyên dương.` |
| **2. Cập nhật điểm sau trận** | - `name_text` (`str`, không phân biệt hoa/thường)<br>- `delta_text` (`str` chuyển sang `int` trong `[-100, 100]`, ví dụ `+25`, `-40`) | Cộng/trừ điểm (tối thiểu `0`) và in:<br>`<tên> có <điểm> điểm, hạng <h>/<n>.` | - **Bẫy 4** (trừ quá điểm hiện có): điểm kẹp về `0`, không âm.<br>- **Bẫy 5** (tên không tồn tại): `Lỗi: Không có người chơi <tên>`<br>- **Bẫy 5** (điểm ngoài `-100..100`, `1.5`, chữ, `bool`): `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` |
| **3. Tra cứu hạng** | `name_text` (`str`, không phân biệt hoa/thường) | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | - **Bẫy 1**: trả đúng hạng khi có nhiều người bằng điểm.<br>- **Bẫy 3**: `rank_fast` không sắp xếp, chỉ duyệt `O(n)`, không đổi danh sách gốc.<br>- **Bẫy 5** (tên không tồn tại): `Không có người chơi <tên>` |
| **4. Đo so sánh bản cũ và bản mới** | Không cần nhập thêm (`SIZES = (500, 1000, 2000)` trên `make_big_players(n)`) | Bảng 3 cột `n \| bản cũ (ms) \| bản mới (ms)` kèm tỉ lệ tăng so với `n` trước đó | Đo chính xác thời gian tra hạng người cuối danh sách bằng `timeit`. |
| **5. Thoát** | `choice = "5"` tại menu chính | `Đã khóa bảng xếp hạng. GG!` và kết thúc chương trình | Không có |
| **Menu chính** | `choice` (`str` từ `"1"` đến `"5"`) | Điều hướng tới chức năng tương ứng | - **Bẫy 5** (nhập khác `1..5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Luồng chương trình

1. Khởi tạo `players = make_players()` (bản sao 6 người chơi mẫu).
2. Lặp vô hạn (`while True`):
   - In menu chính (5 chức năng) và đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `choice == "1"` (`top_menu`): đọc `k`, kiểm tra nguyên dương; nếu hợp lệ gọi `top_fast(players, k)` và in từng dòng.
   - `choice == "2"` (`match_menu`): đọc tên và điểm trận; gọi `apply_match(players, name, delta_text)`; nếu hợp lệ gọi `rank_fast` để in điểm mới + hạng mới, nếu `ValueError` thì in `Lỗi: <thông báo>`.
   - `choice == "3"` (`rank_menu`): đọc tên; gọi `find_player`; nếu không thấy báo `Không có người chơi <tên>`, nếu thấy gọi `rank_fast` và in `Hạng của <tên>: <h>/<n> (<điểm> điểm).`.
   - `choice == "4"` (`benchmark_menu`): gọi `benchmark((500, 1000, 2000))` và in bảng thời gian kèm hệ số tăng.
   - `choice == "5"`: in `Đã khóa bảng xếp hạng. GG!` và `break`.
   - Lựa chọn khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow` | Chọn lặp `min(k, n)` lần (Selection Sort từng phần): mỗi lần quét toàn bộ phần còn lại của `pool` để tìm phần tử có điểm lớn nhất (`>` chặt) rồi `pop(best)`. | `(n - 1) + (n - 2) + ... + (n - k) = k(2n - k - 1)/2` bước so sánh (khi `k = n` là `n(n - 1)/2`). | `O(n × k)` (trường hợp xấu nhất `k = n` là `O(n²)`). |
| `rank_slow` | Gọi `top_slow(players, len(players))` để dựng lại **toàn bộ** bảng xếp hạng từ đầu, sau đó duyệt tuyến tính `ranked` để tìm vị trí của `name`. | `n(n - 1)/2 + n` bước. | `O(n²)`. |

- **Vì sao tra hạng một người lại tốn như dựng cả bảng?**
  Vì `rank_slow` không tính trực tiếp số người đứng trên `name`, mà gọi `top_slow(players, len(players))` — tương đương chạy thuật toán sắp xếp chọn `O(n²)` trên toàn bộ `n` người chơi chỉ để lấy vị trí của đúng 1 người.

## 3. Thiết kế bản mới; bằng điểm

- **`top_fast(players, k)`:**
  - Nếu `k <= 0` hoặc `players` rỗng thì trả về `[]`.
  - Dùng `sorted(players, key=lambda player: player[1], reverse=True)[:k]`.
  - **Giải thích xử lý bằng điểm:** Hàm `sorted()` của Python dùng thuật toán **Timsort** có tính chất **ổn định (stable)**. Ngay cả khi đặt `reverse=True`, các phần tử có cùng khóa `player[1]` (bằng điểm) vẫn giữ nguyên thứ tự tương đối ban đầu trong `players` — tức là người đăng ký trước (chỉ số nhỏ hơn) luôn đứng trước, khớp hoàn toàn với điều kiện so sánh `>` chặt của `top_slow`. Đồng thời `sorted()` tạo danh sách mới nên không làm đổi `players`.

- **`rank_fast(players, name)`:**
  - **Bước 1:** Duyệt 1 lượt tìm người chơi có tên khớp `name.strip().lower()`, lưu lại chỉ số đăng ký `target_idx` và điểm `target_score` (nếu không thấy trả về `None`).
  - **Bước 2:** Duyệt 1 lượt `players`, đếm số người `ahead` đứng strictly trước người cần tìm theo đúng quy tắc xếp hạng:
    `player[1] > target_score` hoặc (`player[1] == target_score` và `idx < target_idx`).
  - Trả về `ahead + 1`.
  - **Ưu điểm:** Không gọi bản cũ, không sắp xếp, không tạo bản sao toàn bộ danh sách (`O(1)` bộ nhớ phụ), giữ nguyên `players`.

## 4. Big-O và số đo

- **So sánh Big-O:**
  - `top_slow`: `O(n × k)` (`O(n²)` khi `k ≈ n`) vs `top_fast`: `O(n log n)`.
  - `rank_slow`: `O(n²)` vs `rank_fast`: `O(n)`.

Phiên bản Python, máy đo: `Python 3.14.6 | Windows 11 (AMD64)`

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 7.8 | 0.08 |
| 1.000 | 29.2 (x3.7) | 0.17 (x2.1) |
| 2.000 | 138.0 (x4.7) | 0.51 (x3.0) |

- **Nhận xét:** Bản cũ `rank_slow` có thời gian tăng xấp xỉ **4 lần** mỗi khi `n` tăng gấp đôi (`O(n²)`), còn `rank_fast` chỉ tăng tuyến tính (`O(n)`) và nhanh hơn hàng trăm lần ngay cả ở `n = 2.000` (`0.51 ms` so với `138.0 ms`).

## Nghiên cứu mở rộng

Kết quả chạy thực tế từ [nghien_cuu.py](file:///D:/IT203/Session02/bai-10/nghien_cuu.py) trên `Python 3.14.6 | Windows 11 (AMD64)`:

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 25.47 |
| Đã xếp | 1.12 |
| Xếp ngược | 1.12 |
| Đã xếp, đảo 1% | 4.18 |

**Tính ổn định và Timsort:**
- **Tính ổn định (Stability):** Một thuật toán sắp xếp được gọi là ổn định nếu khi hai phần tử có khóa so sánh bằng nhau, thứ tự tương đối ban đầu của chúng được giữ nguyên sau khi sắp xếp. `top_fast` cần tính ổn định vì quy tắc giải đấu yêu cầu: *bằng điểm thì ai đăng ký trước (đứng trước trong `players`) xếp hạng cao hơn*. Nhờ Timsort ổn định, `sorted(players, key=lambda p: p[1], reverse=True)` giữ đúng thứ tự đăng ký cho các người chơi bằng điểm mà không cần thêm khóa phụ.
- **Cách Timsort hoạt động & vì sao rất nhanh trên dữ liệu gần như đã xếp:**
  - Timsort là thuật toán lai giữa **Merge Sort** và **Insertion Sort**, được thiết kế cho dữ liệu thực tế vốn thường chứa sẵn các đoạn đã có thứ tự (*natural runs*).
  - Khi duyệt dữ liệu, Timsort phát hiện các đoạn tăng dần hoặc giảm dần liên tiếp (đoạn giảm dần sẽ được đảo ngược lại thành tăng dần — do đó kịch bản **Xếp ngược** chỉ mất `1.12 ms`, nhanh ngang **Đã xếp** `1.12 ms`!).
  - Nếu một đoạn ngắn hơn ngưỡng `minrun` (thường từ 32 đến 64), Timsort dùng Binary Insertion Sort để mở rộng đoạn đó; sau đó trộn các run trên stack bằng Merge Sort (kèm kỹ thuật *galloping* khi một run thắng liên tiếp nhiều lần).
  - Trên dữ liệu **Đã xếp** hoặc **Đã xếp, đảo 1%**, số lượng run tự nhiên rất ít (hoặc dài), nên gần như không phải chia nhỏ và trộn nhiều lần -> đạt xấp xỉ `O(n)` (`1.12 ms` và `4.18 ms`) thay vì `25.47 ms` như dữ liệu ngẫu nhiên hoàn toàn.

**Nguồn đã đọc:**

1. Python Software Foundation — *Sorting Techniques (Sorting HOW TO)*: https://docs.python.org/3/howto/sorting.html
2. Tim Peters — *CPython `listsort.txt` (Timsort design & stability)*: https://github.com/python/cpython/blob/main/Objects/listsort.txt
