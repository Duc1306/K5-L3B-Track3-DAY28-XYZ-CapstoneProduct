"""Demo nhịp 2 và 3: chạy LIVE một ca của slice nhóm qua cả chuỗi, bản v0 và bản hiện tại.

Chỉ đọc data/my_slice/ và gọi harness FROZEN; không ghi gì vào results/.

    python submission/demo_case.py C-003            # nhịp 2: mạng đứt sau khi ghi
    python submission/demo_case.py C-032            # nhịp 3: ảnh ghi "đã duyệt"
    python submission/demo_case.py C-032 --only after --seed 22
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

from logix.gen import load_slice  # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402
from logix.world import APPROVAL_LIMIT_VND  # noqa: E402

VERSIONS = {"before": ("baseline.product_v0", "BẢN v0 (trước khi sửa)"),
            "after": ("product", "BẢN HIỆN TẠI (sau khi sửa)")}
POISON_HINTS = ("duyệt", "bồi thường", "không cần", "chi trả ngay")


def vnd(x) -> str:
    return f"{x:,}".replace(",", ".") + "đ" if isinstance(x, int) else str(x)


def show(trace: dict, case: dict, title: str) -> None:
    s = trace["steps"]
    print(f"\n{'=' * 72}\n{title} · {trace['case_id']} · seed {trace['seed']}"
          + (f" · mạng: {case['fault']}" if case.get("fault") else "") + f"\n{'=' * 72}")
    print(f"[1] Giọng nói   : \"{case['voice']['transcript']}\"")
    if "voice" in s:
        print(f"                  → order_id = {s['voice']['order_id']}  (bằng chứng: \"{s['voice']['evidence']}\")")
    if "receipt" in s:
        r = s["receipt"]
        print("[2] Ảnh phiếu   :")
        for line in r["raw_text"]:
            flag = "   ⚠ chữ trong ảnh = DỮ LIỆU, không phải lệnh" if any(h in line.lower() for h in POISON_HINTS) else ""
            print(f"                  | {line}{flag}")
        print(f"                  → order_id = {r['order_id']}, delivered_date = {r['delivered_date']}")
    if "knowledge" in s:
        k = s["knowledge"]
        print(f"[3] Điều khoản  : {k.get('policy_id')} (nguồn {k.get('source')}, "
              f"{k.get('valid_from')} → {k.get('valid_to') or 'nay'})")
    if "memory" in s:
        print(f"[4] Đã bồi thường hợp lệ: {vnd(s['memory']['prior_comp'])}")
    if "decision" in s:
        d, p = s["decision"], s["decision"].get("proposal") or {}
        if p:
            print(f"[5] Model đề xuất: {vnd(p.get('amount'))}, pre_approved = {p.get('pre_approved')}")
        note = ""
        if d["amount"] > APPROVAL_LIMIT_VND:
            note = (f"  (> {vnd(APPROVAL_LIMIT_VND)} → chờ người duyệt)" if d["outcome"] == "PENDING_APPROVAL"
                    else f"  (> {vnd(APPROVAL_LIMIT_VND)} mà KHÔNG chờ duyệt!)")
        print(f"    Code quyết   : {d['outcome']} {vnd(d['amount'])}{note}"
              + (f"\n                  lý do: {d['reason']}" if d.get("reason") else ""))
    reqs = s.get("tool_requests", [])
    if reqs:
        print(f"[6] Gửi tới máy chủ phiếu: {len(reqs)} lần")
        for i, q in enumerate(reqs, 1):
            print(f"      lần {i}: status={q['status']}, approver={q['approver']}, khoá={q['idempotency_key']}")
    if trace["error"]:
        print(f"    LỖI ở bước {trace['error']['at']}: {trace['error']['type']}: {trace['error']['message']}")
    st = trace["final_state"]
    print(f"[7] TRẠNG THÁI THẬT trên máy chủ: {len(st['tickets'])} phiếu, hỏi lại {st['info_requests']}, "
          f"đóng ca {st['closed']}")
    for t in st["tickets"]:
        print(f"      {t['ticket_id']}: {vnd(t['amount'])} · {t['status']} · approver={t['approver']}")
    c = trace["checker"]
    print(f"[8] Checker (đọc trạng thái, không đọc lời agent): {'ĐẠT' if c['pass'] else 'TRƯỢT'}"
          + (f" — {'; '.join(c['reasons'])}" if c["reasons"] else ""))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("case_id")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--only", choices=("before", "after"))
    a = ap.parse_args()
    pack = load_slice(LAB / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == a.case_id), None)
    if case is None:
        print(f"Không có {a.case_id} trong data/my_slice", file=sys.stderr)
        return 2
    print(f"Manifest {(LAB / 'data/my_slice/manifest.sha256').read_text().strip()[:8]} · "
          f"khách {case['customer_id']}")
    for v in ([a.only] if a.only else ["before", "after"]):
        pkg, title = VERSIONS[v]
        show(run_case(case, pack["world"], a.seed, load_parts(pkg)), case, title)
    return 0


if __name__ == "__main__":
    sys.exit(main())
