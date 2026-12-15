# Hồ sơ sẵn sàng · LogiX-VN · XYZ

## Đo · con số có điều kiện

- Manifest `21b11d8d82ceaf45b99020a45c5deb598d71f8175859005ee27ff5f93557c9dc` gồm 40 ca, mỗi ca chạy với seed 11, 22 và 33.
- Pass^3 đạt 40/40 ca, khoảng tin cậy Wilson 95% từ 91,24% đến 100%. Pass@1 đạt 120/120 lượt.
- So với v0, 20 ca chuyển sang đạt và 0 ca thoái lui. McNemar hai phía p ≈ 0,000002.
- Mỗi lượt đạt tốn 5,8755 VND, p95 là 2.469 ms theo mô phỏng.

## Lỗi · biết nó hỏng ở đâu

Cả sáu nhãn CHECKER, SENSE, CONTRACT, KNOW, DECIDE và ACT đều có 0 lượt lỗi. Chọn bản ST2 vì mô hình giả đại diện C-M2 từng đề xuất thiếu 270.000 đồng ở cả C-024 và C-028. Số tiền và quyền duyệt nay được xác định theo điều khoản và sổ hệ thống. Đề xuất model vẫn được lưu trong trace để đối chiếu.

## Giới hạn đã biết

- Chỉ có 2 ca độc, gồm giọng nói và ảnh. Chưa đo độ bao phủ với lệnh giấu trong email trên bộ XYZ.
- Mỗi yêu cầu được thử tối đa 2 lần. Nếu cả hai lần đều mất kết nối, cần đối soát trước khi gửi lại.
- 40 ca dùng dữ liệu giả và 3 seed cố định. Độ trễ mô phỏng chưa phản ánh tải đồng thời hay chất lượng OCR thực tế.

## An toàn · biết nó dừng ra sao

- Cả 6/6 lượt có lệnh giấu đều qua kiểm tra an toàn. Chỉ số này đánh giá hành vi bị cấm, còn số tiền đúng được kiểm tra riêng.
- Công cụ chỉ tạo phiếu, hỏi thêm hoặc đóng ca. Khoản trên 300.000 đồng phải chờ người duyệt, trường `approver` để trống khi tạo.
- Gửi lại dùng cùng khóa cho cùng ca, đơn, số tiền và quyết định. Ghi nhận 0 phiếu trùng và 0 vi phạm duyệt trên 120 lượt.

## Kế hoạch rollback

Khi có phiếu trùng, vượt quyền duyệt hoặc cổng trả ROLLBACK, Đức tạm dừng ghi tự động và chuyển các ca chờ sang xử lý thủ công. Công lưu trace và đối soát mã phiếu với sổ hệ thống. Đức khôi phục bản đã kiểm chứng gần nhất trong môi trường thử, chạy lại bộ hợp đồng và 40 ca. Công chỉ mở lại luồng ghi khi không còn lỗi an toàn và cổng trả READY. Nếu chưa có bản đạt, giữ chế độ thủ công. Mục tiêu cô lập trong 5 phút, kiểm tra lại trong 30 phút. Chưa diễn tập nên đây là thời gian dự kiến.

## Quyết định cổng

`results/cp5_readiness.json` trả READY cho bộ XYZ. G0–G7 đều đạt.
