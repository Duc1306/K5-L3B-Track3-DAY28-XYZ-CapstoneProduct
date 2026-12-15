# ST2 · Kiểm tra số tiền trước khi ghi phiếu

So sánh `a1f5e56` với `ae281ae` trên manifest XYZ `21b11d8d`, 40 ca × 3 seed (11, 22, 33). Hai bản dùng cùng lời gọi model. Trong bản ST2, `product/decide.py` tính số tiền bằng `entitlement` trừ các khoản bồi thường hợp lệ và dùng số đó để kiểm tra ngưỡng duyệt. Model giả chỉ cung cấp đề xuất để đối chiếu. Mã nghiệp vụ tạo lời giải thích từ điều khoản, số ngày trễ và khoản còn lại.

| Chỉ số | Trước ST2 | Sau ST2 |
|---|---:|---:|
| pass^3 | 38/40 | 40/40 |
| Wilson 95% | 83,50–98,62% | 91,24–100% |
| Lượt đạt | 118/120 | 120/120 |
| DECIDE | 2 | 0 |
| Mỗi nhãn CHECKER, SENSE, CONTRACT, KNOW, ACT | 0 | 0 |
| Chi phí mô phỏng mỗi lượt đạt (VND) | 5,9751 | 5,8755 |

Ghép theo mã ca trong hai bản `results/cp2_chain.json`, có 38 ca cùng đạt, 2 ca được sửa, 0 ca thoái lui và 0 ca cùng trượt. McNemar chính xác hai phía p = 0,5. Hai cặp thay đổi chưa đủ để kết luận cải thiện có ý nghĩa thống kê. Tổng chi phí giữ ở 705,06 VND, chi phí mỗi lượt đạt giảm 0,0996 VND vì có thêm 2 lượt đạt.

- C-024 seed 11 tăng từ 25.000 lên 295.000 đồng.
- C-028 seed 22 tăng từ 35.000 lên 305.000 đồng và chuyển từ trả ngay sang chờ duyệt.

Model có thể gợi ý khoảng tiền khi cần đánh giá mô tả định tính và có người thẩm định. Với quyền lợi đã có công thức, nên tính trực tiếp để tránh bỏ sót thành phần và để người duyệt kiểm lại được từng khoản.
