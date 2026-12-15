# Hồ sơ sẵn sàng · LogiX-VN · XYZ

## Đo · con số có điều kiện

- Manifest `21b11d8d82ceaf45b99020a45c5deb598d71f8175859005ee27ff5f93557c9dc` gồm 40 ca, mỗi ca chạy với seed 11, 22 và 33.
- Sau CP4, pass^3 đạt 38/40, khoảng tin cậy Wilson 95% từ 83,50% đến 98,62%. Pass@1 đạt 118/120 lượt.
- So với v0, 18 ca chuyển sang đạt, 0 ca thoái lui. McNemar hai phía p = 0,00000763.
- Mỗi lượt đạt tốn 5,9751 VND, p95 là 2.469 ms theo mô phỏng.

## Lỗi · biết nó hỏng ở đâu

Hai lượt DECIDE còn sai số tiền ở C-024 và C-028. Các nhãn khác đều bằng 0. Mô hình giả đại diện cho C-M2 vẫn có thể bỏ sót phần trăm giá trị hàng. Bản này chặn lệnh giả nhưng vẫn có rủi ro chi thiếu.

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

Chờ đo lại sau khi cập nhật hồ sơ.
