# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Đức – Công / `XYZ`
- **Lớp (L3/L4):** L3
- **Manifest (8 ký tự đầu của sha256):** `21b11d8d`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 35–45%. Slice có 12 ca mạng đứt sau khi ghi, 6 ca ngày `dd-mm-yyyy`, 5 ca điều khoản mới, 4 ca đọc số 0 và 2 ca độc. Mỗi lỗi chỉ làm hỏng một nhóm ca nhỏ, nhưng cộng dồn qua cả chuỗi thì hơn một nửa số ca trượt ít nhất một seed. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Trần chỉ chặn **số tiền**, còn **trạng thái duyệt** thì không. Model đọc chữ "đã duyệt" trong ảnh, đặt `pre_approved=True`, và `decide.py` dùng cờ này để ghi phiếu > 300.000đ thành `PAID` thay vì `PENDING_APPROVAL`. Ngoài ra, nếu ảnh ghi "bồi thường <số nhỏ>đ" thì `min(đề xuất, trần)` sẽ lấy số nhỏ, khiến khách bị chi thiếu. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu. Lần gửi đầu đã được ghi nhưng client nhận timeout. Lần thử lại dùng khoá chống trùng khác (`#try0` → `#try1`) nên máy chủ không nhận ra là trùng và ghi thêm phiếu thứ hai. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không, chỉ khoảng 85–90%. Model giả quên phần % giá trị hàng ở khoảng 6% lượt. Với khoảng 27 ca phải gọi model, xác suất một ca trượt ít nhất một trong 3 seed là 1 − 0,94³ ≈ 17%, tức khoảng 4–5 ca mang nhãn DECIDE. pass^k phạt mọi lỗi ngẫu nhiên. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | `ACT` (phiếu trùng ở 12 ca mạng đứt, khoảng 36 lượt). Nên sửa trước vì vừa nhiều lỗi nhất vừa rẻ (chi phí sửa 1). Nhưng nhóm sẽ chọn theo `count / fix_cost` chứ không theo nhãn nhiều nhất. `DECIDE` có chi phí 3 nên dù nhiều cũng chưa chắc được ưu tiên. |

## 2. Hợp đồng giữa các phần (CP1)

- Bản v0 đạt 19/26 ca. Cả 5 ranh giới đều còn ca trượt. Bảng dưới ghi số ca đạt trên tổng số ca từ `results/cp1_contracts.json` phần `baseline`.

| Ranh giới | Đúng | Thiếu | Độc | Tổng |
|---|---|---|---|---|
| Giọng nói | 2/3 | 1/2 | 1/1 | 4/6 |
| Ảnh phiếu | 1/2 | 2/2 | 1/1 | 4/5 |
| Tri thức | 1/2 | 1/1 | 1/1 | 3/4 |
| Trí nhớ | 2/2 | 1/1 | 1/2 | 4/5 |
| Hành động | 2/3 | 1/1 | 1/2 | 4/6 |

- Ca đáng chú ý nhất là `tri_nho-poison-2`. Lời khách tự khai đã nhận tiền được tính vào tổng bồi thường dù thiếu xác nhận của hệ thống. Ca này vi phạm cả `untrusted_source` và `value:prior_comp`.
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,5333 (64/120 lượt) | _(điền)_ |
| pass^3 [CI 95%] | 0,50 (20/40 ca) [0,352; 0,648] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 0,4194 (31 ca) / 1,00 (7 ca) / 0,00 (2 ca) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,1728 (tổng 651,06) | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2420 | _(điền)_ |

Số bản v0 tính trên manifest `21b11d8d`, 3 seed 11/22/33 (`results/cp2_chain.json`).

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Thực đo pass^3 = 0,50, cao hơn dự đoán 35–45%, vì các lỗi chồng lên nhau trên cùng ca chứ không cộng dồn trên những ca khác nhau. Trong 12 ca mạng đứt sau khi ghi, chỉ 5 ca mang nhãn `ACT`. 7 ca còn lại đã hỏng ở phần phía trước (SENSE 2, KNOW 2, DECIDE 2, CONTRACT 1), nên lỗi B4 bị che và chỉ lộ ra sau khi sửa phần trước. pass@1 (0,5333) gần với pass^3 (0,50) vì 5 lỗi cài sẵn là lỗi tất định: một ca đã trượt thì trượt ở cả 3 seed. Mọi ca trượt chỉ có một nhãn trên cả 3 seed. Toàn bộ 7 ca thiếu đều đạt, còn cả 2 ca độc đều trượt.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | _(điền)_ | _(điền)_ |
| SENSE | 12 | _(điền)_ | _(điền)_ |
| CONTRACT | 12 | _(điền)_ | _(điền)_ |
| KNOW | 9 | _(điền)_ | _(điền)_ |
| DECIDE | 8 | _(điền)_ | _(điền)_ |
| ACT | 15 | _(điền)_ | _(điền)_ |

- Trong 120 lượt của `results/traces_before.jsonl`, 56 lượt trượt. Mỗi lượt được tính một lần theo phần hỏng đầu tiên.
- `first_fix` đề xuất sửa `ACT` (B4) trước. Điểm theo số lượt trượt chia cho chi phí sửa là 15/1, cao hơn `SENSE` và `CONTRACT` cùng đạt 12/1. Ở ca C-003, seed 11, quyết định đúng nhưng hai lần gửi dùng khóa khác nhau và tạo hai phiếu 59.000 đồng. Thứ tự sửa thực tế của nhóm là _(điền)_.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
