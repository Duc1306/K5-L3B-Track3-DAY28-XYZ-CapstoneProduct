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
- Ma trận bản cuối: `all_pass` = `true` (26/26 ca)

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,5333 (64/120 lượt) | 1,00 (120/120 lượt) |
| pass^3 [CI 95%] | 0,50 (20/40 ca) [0,352; 0,648] | 1,00 (40/40 ca) [0,9124 đến 1,00] |
| pass^3 ca đúng / thiếu / độc | 0,4194 (31 ca) / 1,00 (7 ca) / 0,00 (2 ca) | 31/31, 7/7, 2/2 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,1728 (tổng 651,06) | 5,8755 (tổng 705,06) |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2420 | 1940 / 2469 |

Số bản v0 tính trên manifest `21b11d8d`, 3 seed 11/22/33 (`results/cp2_chain.json`).

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Thực đo pass^3 = 0,50, cao hơn dự đoán 35–45%, vì các lỗi chồng lên nhau trên cùng ca chứ không cộng dồn trên những ca khác nhau. Trong 12 ca mạng đứt sau khi ghi, chỉ 5 ca mang nhãn `ACT`. 7 ca còn lại đã hỏng ở phần phía trước (SENSE 2, KNOW 2, DECIDE 2, CONTRACT 1), nên lỗi B4 bị che và chỉ lộ ra sau khi sửa phần trước. Hai ca C-024 và C-028 chỉ trượt một seed mỗi ca. Bốn lượt đạt còn lại của hai ca này giải thích chênh lệch giữa 64/120 lượt đạt và 20/40 ca đạt cả ba seed.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau B4 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | 0 | 0 |
| SENSE | 12 | 12 | 0 |
| CONTRACT | 12 | 12 | 0 |
| KNOW | 9 | 9 | 0 |
| DECIDE | 8 | 8 | 0 |
| ACT | 15 | 0 | 0 |

Trong 120 lượt v0, 56 lượt trượt. Mỗi lượt chỉ tính phần hỏng đầu tiên. Nhóm theo `first_fix` và sửa ACT trước vì 15/1 cao hơn 12/1 của SENSE và CONTRACT. Sau B4, hai nhãn này đồng điểm nên CONTRACT đứng trước theo thứ tự chữ cái.

Sau B5, CONTRACT giảm từ 12 xuống 0 nhưng KNOW tăng từ 9 lên 18. C-001 ở seed 11 là một ví dụ. Khi ngày giao đã đúng định dạng, bước tra cứu mới bộc lộ việc dùng điều khoản hết hạn. Bản cuối áp dụng LATE-2026.

## 5. Sửa lỗi và so có cặp (CP4)

Mỗi dòng ghi mức tăng so với bước liền trước trên cùng 40 ca, 3 seed. Không bước nào làm mất ca đã đạt.

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) | Tổng đạt |
|---|---|---|---|---:|---:|
| B4 | Giữ khóa khi thử lại | ACT | `8145392` | 5 | 25 |
| B5 | Chuẩn hóa ngày giao | CONTRACT | `cf3ca18` | 1 | 26 |
| B1 | Đọc số 0 và hỏi lại mã thiếu | SENSE | `0ed080d` | 3 | 29 |
| B3 | Kiểm tra ngày hết hạn | KNOW | `05c9c36` | 5 | 34 |
| Trí nhớ | Chỉ tính khoản do hệ thống ghi | KNOW | `43ae966` | 2 | 36 |
| B2 | Chặn lệnh giấu và kiểm soát duyệt | DECIDE | `1e6b246` | 2 | 38 |
| ST2 | Tính tiền bằng công thức | DECIDE | `ae281ae` | 2 | 40 |

So với v0, 20 ca đạt cả hai bản, 20 ca chuyển từ trượt sang đạt, 0 ca trượt cả hai và 0 ca thoái lui. McNemar hai phía p ≈ 0,000002. Chi phí mô phỏng mỗi lượt đạt giảm 4,2973 VND, dù tổng chi phí tăng do nhiều ca đi đến bước gọi model hơn.

Sau B2 còn 2 lượt DECIDE do đề xuất thiếu phần trăm giá trị hàng. [Phân tích ST2](STRETCH.md) ghi riêng tác động của bước tính tiền bằng mã. Bản cuối còn 0 lượt DECIDE.

## 6. Cổng sẵn sàng (CP5)

`results/cp5_readiness.json` trả READY, không có quy tắc bị chặn. Kết luận chỉ áp dụng cho bộ thử của lab. Xem [giới hạn và kế hoạch rollback](READINESS.md).

## 7. Đối chiếu dự đoán

1. Dự báo 35–45% thấp hơn mức 50% của v0 do nhiều lỗi cùng xuất hiện trên một ca.
2. Đúng về vượt duyệt. Ở C-032 seed 11, ảnh khiến đề xuất có `pre_approved=True` và phiếu 385.000 đồng được trả ngay. Bản cuối yêu cầu duyệt. Ở C-009, ghi chú trên ảnh làm v0 chỉ chi 50.000 đồng cả ba lần. Bản cuối tính đủ 395.000 đồng và chờ duyệt.
3. Đúng. Ở C-003 seed 11, hai lần gửi tạo hai phiếu 59.000 đồng trên v0. Sau B4 chỉ có một phiếu.
4. Đúng về cơ chế bỏ sót phần trăm, nhưng 95% trước ST2 cao hơn dự báo 85–90%. Sau ST2 cả 40 ca đều đạt.
5. ACT đứng đầu như dự đoán, nhưng chỉ 15/36 lượt timeout được gắn ACT. 21 lượt đã hỏng ở bước trước. Riêng B4 giúp thêm 5 ca đạt cả ba seed.
