# Thành viên và phân công · Day 28 Track 3

- Tên nhóm dự kiến là Đức – Công.
- Mã nhóm: `XYZ` (đã ghi vào `TEAM.txt`, slice sinh một lần, manifest `21b11d8d…`).

| Họ và tên | MSHV | Vai | Phần việc | MSHV đầy đủ |
| --- | --- | --- | --- | --- |
| Trịnh Minh Đức | 2202604078 | P1, P3, P4 | Kiểm tra hợp đồng, quy lỗi và sửa sản phẩm | 2A202604078 |
| Võ Trần Công | 2202604026 | P2, P5 | Đo hiệu năng, so sánh trước và sau, đánh giá sẵn sàng và điều phối nộp bài | 2A202604026 |

Cột MSHV giữ toàn bộ chữ số theo thứ tự để `run.py` đọc được. MSHV đầy đủ có chữ A được ghi ở cột cuối. [README](README.md) quy định 3–5 người; lab coach đã xác nhận nhóm 2 người vẫn được nộp. Vì vậy mục "TEAM.md có ≥ 3 thành viên" trong `check CP0` và `submit-check` còn báo CHƯA ĐẠT là do sĩ số, mọi mục khác đều đạt.

## Kế hoạch 240 phút

| Chặng | Trịnh Minh Đức | Võ Trần Công |
| --- | --- | --- |
| CP0 · 0–15′ | Cùng Công chốt 5 dự đoán và ghi mục 1 của báo cáo. | Xác nhận mã nhóm, cập nhật hai tệp TEAM, chạy `gen-data` một lần và `init-report`. Chia sẻ cùng bộ 40 ca qua Git. |
| CP1 · 15–55′ | Viết `starter/contracts.py` cho 5 ranh giới với ca đúng, thiếu và độc. Chạy `contracts`, ghi mục 2. | Đọc cấu trúc trace, chuẩn bị cách nhóm kết quả theo ca và kiểm tra ma trận hợp đồng cùng Đức. |
| CP2 · 55–90′ | Đọc trace lỗi và chuẩn bị quy tắc xác định phần hỏng đầu tiên. | Viết `starter/full_chain.py`, chạy `all` trên bản v0 với 40 ca × 3 seed. Ghi chỉ số, số ca và khoảng tin cậy ở mục 3. |
| CP3 · 90–125′ | Viết `starter/attribution.py`, lập bảng quy lỗi, giải thích lựa chọn của `first_fix` ở mục 4. | Đối chiếu bảng với trace, chạy lại `all` và gắn tag `quyloi-d28` cho bản v0 trước khi Đức sửa sản phẩm. |
| CP4 · 125–170′ | Sửa từng lỗi B1–B5 trong `product/` theo thứ tự hai người thống nhất từ bảng quy lỗi. Chạy `all` sau mỗi lỗi và commit riêng sau khi Công kiểm tra. | Viết `starter/compare.py`, kiểm tra hai lần chạy dùng cùng manifest, đọc từng diff và ghi số ca được sửa, số ca mới hỏng ở mục 5. |
| CP5 · 170–195′ | Kiểm tra các ca còn lỗi, viết giới hạn và kế hoạch quay lui trong `submission/READINESS.md`. | Viết `starter/readiness.py`, chạy `all`, hoàn thiện `READINESS.md` và ghi quyết định ở mục 6. |
| CP6 · 195–240′ | Đối chiếu 5 dự đoán ở mục 7, trình diễn một ca chạy trực tiếp và một ca bị chặn. | Hoàn thiện `submission/DEMO_SCRIPT.md`, trình bày số liệu và quyết định, ghi hình dự phòng và kiểm tra hồ sơ. |

Cả hai cùng diễn tập 5 nhịp và mỗi người tự viết bài cá nhân. Cuối mỗi chặng, người phụ trách chạy `python run.py check CP<n>` với số chặng tương ứng. Cuối buổi, Công chạy lần lượt `python run.py all`, `python evaluate.py` và `python run.py submit-check`. Khi đủ điều kiện nộp, Công tạo và đẩy tag `nop-d28`. Mỗi người nộp URL repo và cùng SHA 40 ký tự lên LMS.

## Phân tích cá nhân

| Thành viên | Lệnh sau khi có trace trước và sau sửa | Lát cắt | Tệp theo cột MSHV |
| --- | --- | --- | --- |
| Đức | `python run.py slice --mshv 2202604078` | `timeout` · B4 · Mất kết nối sau khi máy chủ đã ghi | `submission/INDIVIDUAL/2202604078.md` |
| Công | `python run.py slice --mshv 2202604026` | `date_dash` · B5 · Ngày giao dạng dd-mm-yyyy | `submission/INDIVIDUAL/2202604026.md` |

Mỗi người dùng [mẫu cá nhân](INDIVIDUAL_TEMPLATE.md), chọn một trace để giải thích thay đổi trước và sau khi sửa, ghi SHA phần mình làm và khai báo việc dùng AI.
