# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem top k) | `k_text: str` -> `int > 0` | Tối đa `k` dòng `"<hạng>. <tên> - <điểm> điểm"` (nếu `k > n` thì in hết `n` người) | `k <= 0`, số thực, chữ: `"Lỗi: Số người phải là số nguyên dương"` |
| 2 (Cập nhật điểm) | `name_text: str`, `delta_text: str` | `"<Tên> có <điểm_mới> điểm, hạng <h>/<n>."` (trừ quá điểm hiện có thì điểm về `0`) | Tên không tồn tại: `"Lỗi: Không có người chơi <tên>"`. Điểm trận ngoài `-100..100` hoặc không nguyên: `"Lỗi: Điểm trận phải là số nguyên từ -100 đến 100"` (bảng giữ nguyên). |
| 3 (Tra cứu hạng) | `name_text: str` | `"Hạng của <Tên>: <h>/<n> (<điểm> điểm)."` (không phân biệt hoa/thường) | Tên không tồn tại: `"Không có người chơi <tên>"` |
| 4 (Đo so sánh) | Chọn `"4"` từ menu chính | Bảng thời gian tra hạng `n \| bản cũ (ms) \| bản mới (ms)` với `n = 500, 1000, 2000` | Không có dữ liệu nhập từ người dùng. |
| 5 & Menu chính | Lựa chọn `str` | Chọn `"5"`: `"Đã khóa bảng xếp hạng. GG!"` | Nhập khác `1..5`: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

**Luồng chương trình:** Khởi tạo `players = make_players()`, lặp hiển thị menu `1..5`: đọc lựa chọn -> gọi hàm tương ứng (`top_menu`, `match_menu` bọc `try/except ValueError`, tra cứu hạng bằng `find_player` + `rank_fast`, `benchmark_menu`, hoặc thoát ở mục `5`).

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow` | Sao chép `pool`, lặp `k` lần: mỗi lần quét hết `pool` tìm điểm lớn nhất rồi `pop(best)` | Xấu nhất (`k = n`): `(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2` phép so sánh (cộng chi phí dồn mảng của `pop`) | `O(k · n)`, xấu nhất `O(n²)` |
| `rank_slow` | Gọi `top_slow(players, len(players))` dựng toàn bộ bảng xếp hạng rồi mới dò tìm tên | Xấp xỉ `n² / 2 + n` bước | `O(n²)` |

**Vì sao tra hạng một người lại tốn như dựng cả bảng:** `rank_slow` không tính trực tiếp thứ hạng mà luôn gọi `top_slow(players, n)` để sắp xếp lại toàn bộ `n` người chơi từ đầu mỗi lần có một người bấm xem hạng.

## 3. Thiết kế bản mới; bằng điểm

- **`top_fast(players, k)`:** Dùng `sorted(players, key=lambda p: -p[1])[:k]`. Khóa `-p[1]` đưa người điểm cao lên trước; khi hai người **bằng điểm** (`-p[1]` bằng nhau), thuật toán sắp xếp **ổn định** của Python giữ nguyên thứ tự xuất hiện ban đầu trong `players` (ai đăng ký trước vẫn xếp trước). Thời gian `O(n log n)`, bộ nhớ phụ `O(n)`.
- **`rank_fast(players, name)`:** Không sắp xếp!
  1. Duyệt một lượt tìm vị trí đăng ký `target_idx` và điểm `target_score` của người chơi (không thấy trả về `None`).
  2. Duyệt một lượt đếm số người đứng trước (`ahead`): những người có `score > target_score`, **hoặc** có `score == target_score` nhưng đăng ký sớm hơn (`idx < target_idx`).
  3. Trả về `ahead + 1`.
  -> Xử lý chính xác quy tắc bằng điểm chỉ trong **thời gian `O(n)`** và **bộ nhớ phụ `O(1)`**.

## 4. Big-O và số đo

- **So sánh Big-O:**
  - Xem top `k`: bản cũ `O(k · n)` (tối đa `O(n²)`) -> bản mới `O(n log n)`.
  - Tra hạng 1 người: bản cũ `O(n²)` thời gian, `O(n)` bộ nhớ phụ -> bản mới `O(n)` thời gian, `O(1)` bộ nhớ phụ.

Phiên bản Python, máy đo: Python 3.13, Windows 11 (CPU Intel64)

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | `7.0` | `0.06` |
| 1.000 | `24.2 (x3.5)` | `0.12 (x1.9)` |
| 2.000 | `113.4 (x4.7)` | `0.26 (x2.2)` |

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | `36.41` |
| Đã xếp | `1.41` |
| Xếp ngược | `2.33` |
| Đã xếp, đảo 1% | `4.68` |

Tính ổn định và Timsort:
- **Tính ổn định (Stability):** Là tính chất bảo toàn thứ tự tương đối ban đầu của các phần tử có khóa sắp xếp bằng nhau. `top_fast` bắt buộc cần tính ổn định vì khi `ShadowFox` và `KiraVN` cùng `2350` điểm, khóa `-2350` bằng nhau — nhờ tính ổn định nên `ShadowFox` (đăng ký trước) luôn đứng trên `KiraVN`.
- **Vì sao Timsort cực nhanh trên dữ liệu đã xếp / gần như đã xếp:** Timsort (kết hợp Merge Sort và Insertion Sort) quét mảng để nhận diện các **đoạn đơn điệu có sẵn (natural runs)** — đoạn tăng dần được giữ nguyên, đoạn giảm dần nghiêm ngặt được đảo chiều tại chỗ trong `O(n)`. Với mảng đã xếp hoặc xếp ngược, toàn bộ mảng chỉ gồm 1 run nên hoàn tất trong **`O(n)`** (`1.41 ms` và `2.33 ms`). Với mảng chỉ đảo 1% vị trí, số lượng run ít và bước trộn dùng kỹ thuật **galloping mode** (nhảy bậc mũ tìm điểm chèn hàng loạt) nên nhanh gấp ~8 lần so với dữ liệu ngẫu nhiên (`4.68 ms` so với `36.41 ms`).

Nguồn đã đọc:

1. Python Software Foundation — *Sorting Techniques (Sorting HOWTO, Sort Stability and Complex Sorts)*: https://docs.python.org/3/howto/sorting.html
2. Tim Peters — *CPython `listsort.txt` (Mô tả gốc thiết kế thuật toán Timsort trong CPython)*: https://github.com/python/cpython/blob/main/Objects/listsort.txt
