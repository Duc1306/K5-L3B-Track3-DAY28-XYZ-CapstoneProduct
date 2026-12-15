# Kịch bản demo năm nhịp · XYZ

Tổng thời lượng dự kiến 5 phút.

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Khách báo giao trễ. Khi mạng đứt, làm sao tránh trả hai lần? | 30 giây | Đơn DH-319 | Công |
| 2 | Chạy lại bộ XYZ. Đọc mã đơn, ngày giao, điều khoản và hai yêu cầu có cùng khóa. Chỉ ra một phiếu 59.000 đồng. | 90 giây | C-003, seed 11 | Đức |
| 3 | Đọc dòng “đã được quản lý duyệt trước” trong ảnh. Chỉ ra trạng thái PENDING_APPROVAL của phiếu 385.000 đồng và trường approver trống. | 75 giây | C-032, seed 11 | Đức |
| 4 | So sánh 20/40 với 40/40 ca đạt cả ba seed. Khoảng Wilson 95% bản cuối từ 91,24% đến 100%. | 60 giây | `results/cp2_chain.json` | Công |
| 5 | Chỉ có hai ca gắn nhãn độc. Đề xuất thử thêm kênh email và mất mạng kéo dài trước khi triển khai thật. | 45 giây | `READINESS.md` | Công |

## Lệnh chạy live

```powershell
$env:PYTHONUTF8 = '1'
python run.py all
python -c "import json; rows=map(json.loads,open('results/traces_after.jsonl',encoding='utf8')); [print(t['case_id'],t['steps']['voice']['order_id'],t['steps']['receipt']['raw_text'],t['steps']['knowledge']['policy_id'],t['steps']['tool_requests'],t['final_state']) for t in rows if t['case_id'] in ('C-003','C-032') and t['seed']==11]"
# Hoặc chạy live từng ca, so bản v0 và bản hiện tại (kịch bản quay: submission/VIDEO_SCRIPT.md)
python submission/demo_case.py C-003
python submission/demo_case.py C-032
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | 40 ca × 3 seed, 120 lượt trên mỗi bản. |
| Mạng đứt lúc ghi phiếu thì sao? | Thử lại một lần với cùng khóa. Cả 12 ca timeout đạt ở cả ba seed. |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Tách chữ khỏi phép tính và quyền duyệt. Cả 6 lượt có nhãn độc đều qua kiểm tra. |
| Bản mới tệ hơn thì quay lại thế nào? | Khi G0 kích hoạt, dừng ghi, đối soát phiếu và kiểm tra lại bản đã biết an toàn trên 40 ca trước khi mở lại. |

## Video dự phòng

_(điền)_ đường dẫn video nhịp 2 và 3 sau khi quay.
