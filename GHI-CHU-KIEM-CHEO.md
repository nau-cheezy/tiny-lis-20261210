# Ghi chú kiểm chéo — kèo Tiny LIS

Kèo: `u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817`
— "Tiny LIS: Shortest Python Subsequence", $2, 0 phí, code Python
NGẮN NHẤT đúng thắng (top 10 chia $2), đóng 16/12/2026 07:00 VN,
blind 1 ngày 12/12 07:42 VN. Link kèo:
https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

## Brief (tóm tắt)

- `main.py` đọc stdin: số đầu `T`, mỗi case 1 số `N` rồi `N` số
  nguyên (32-bit, có âm); ghi 1 dòng/case = độ dài dãy con tăng
  nghiêm ngặt dài nhất (LIS).
- Python 3.13, stdlib only, không network. Chấm: code NGẮN NHẤT
  trong số các bài đúng — mỗi byte đều tính điểm.
- **Code đọc stdin / ghi stdout** — theo đúng tiền lệ
  knapsack-blitz đã nộp và qua kiểm server (bài đó cũng đọc stdin,
  ghi stdout, không dùng argv/file).

## Nguồn code

`main.py` lấy NGUYÊN VĂN từ bản chuẩn Codex, lưu tại
`~/workspace/make-fun-keo/codex-ban-chuan/2026-12-10/tiny-lis-codex.txt`
(Codex web, 08:37–08:55 VN 10/12/2026, Môi trường mặc định,
không nối Git). Không sửa bất kỳ byte nào sau khi chốt.

- Bản chốt: **139 byte, không có ký tự xuống dòng cuối file**
  (`wc -c` = 139, byte cuối là `)`). Trình soạn thảo thêm LF sẽ
  thành 140 byte — đã tránh bằng cách ghi file bằng `printf '%s'`.
- Quy trình ghi file theo luật thinking_revised: ghi bản dự phòng
  143 byte trước (lượt viết 1, `wc -c` = 143), rồi sửa thành bản
  chốt 139 byte (lượt viết 2), rồi mới kiểm.
- Ý tưởng: `from bisect import*;b=bisect`, cọc sentinel
  `l=[9e9]*n` (9e9 lớn hơn mọi số 32-bit), `l[b(l,x-1)]=x` đặt mỗi
  `x` sau mọi giá trị nhỏ hơn (số bằng nhau không kéo dài dãy),
  đáp án `b(l,3e9)` = vị trí sentinel đầu tiên.

## Tự kiểm (máy builder, Python 3.12.3; bài nhắm Python 3.13)

### 1. Sample công khai — ĐÚNG

Input: `3 6 10 9 2 5 3 7 5 7 7 7 7 7 8 0 1 0 3 2 3 8 4`
Output: `3`, `1`, `5` — khớp đáp án mẫu.

### 2. Ca biên — ĐÚNG hết

| case | input | ra | đúng? |
| --- | --- | --- | --- |
| N=1, số nhỏ nhất 32-bit | `1 1 -2147483648` | 1 | ✓ |
| dãy giảm dần | `1 5 5 4 3 2 1` | 1 | ✓ |
| toàn số bằng nhau | `1 6 7 7 7 7 7 7` | 1 | ✓ |
| dãy tăng dần | `1 5 1 2 3 4 5` | 5 | ✓ |
| số âm | `1 6 -5 -1 -3 0 -2 4` | 4 | ✓ |
| cả 2 biên 32-bit | `1 2 -2147483648 2147483647` | 2 | ✓ |
| biên lặp + biên nhỏ | `1 3 2147483647 2147483647 -2147483648` | 1 | ✓ |
| N=0 | `1 0` | 0 | ✓ |
| input rỗng | (không có gì) | (không in gì, exit 0) | ✓ |

### 3. Đối chiếu bản tham chiếu rõ ràng — 258/258 KHỚP

Bản tham chiếu: patience sorting viết rõ bằng `bisect_left` cổ
điển (không golf). So trên 258 case trong 1 lần chạy: 250 dãy
ngẫu nhiên nhỏ (N 0–30, giá trị -5..5, -2147483648, 2147483647,
0, 1, -1, nhiều số trùng) + 8 dãy có chủ đích (tăng 50, giảm 50,
toàn 7 ×40, biên xen kẽ, biên lặp, N=1, trùng xen kẽ, âm→dương).
Kết quả: **0 lệch**, chạy hết trong 0.03 s.

### 4. Hiệu năng N=50000 — nhanh

| dãy | LIS | thời gian |
| --- | --- | --- |
| tăng dần 0..49999 | 50000 | 0.07 s |
| giảm dần 50000..1 | 1 | 0.07 s |
| ngẫu nhiên 32-bit | 435 | 0.07 s |

Cả 3 khớp bản tham chiếu. O(N log N), không có nguy cơ timeout.

## Giới hạn cần soi (người kiểm chéo lưu ý)

- File `main.py` PHẢI giữ đúng 139 byte, không LF cuối — đừng mở
  bằng trình soạn thảo rồi lưu lại (sẽ thành 140 byte, mất điểm
  ngắn nhất). Kiểm bằng `wc -c main.py`.
- Sentinel 9e9 chỉ an toàn vì đề giới hạn số nguyên 32-bit
  (tối đa 2147483647 < 9e9). Nếu đề cho số lớn hơn 32-bit thì
  `b(l,3e9)` vẫn đúng chừng nào số < 9e9; trên 9e9 sẽ sai — nhưng
  đề kèo này là số 32-bit.
- Bài KHÔNG đọc argv, KHÔNG đọc file: toàn bộ input qua stdin,
  toàn bộ output qua stdout, đúng tiền lệ knapsack-blitz.
- Repo này CHƯA nộp — chỉ dựng + tự kiểm + zip kiểm chéo.
