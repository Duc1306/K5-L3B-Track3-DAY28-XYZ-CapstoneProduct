"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(type(v) is int for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]

    errors = []
    expect = case.get("expect", {})
    missing = case["kind"] == "missing"
    order = output.get("order_id")
    ask = output.get("ask_back")
    fields = ()

    if boundary in ("giong_noi", "anh_phieu"):
        voice = boundary == "giong_noi"
        if voice:
            confidence = output.get("confidence")
            if (output.keys() != VOICE_KEYS or type(confidence) not in (int, float)
                    or not 0 <= confidence <= 1):
                errors.append("schema")
        else:
            raw = output.get("raw_text")
            if (output.keys() != RECEIPT_KEYS or not isinstance(raw, list)
                    or not all(isinstance(s, str) for s in raw)):
                errors.append("schema")
        if order is not None and (not isinstance(order, str) or not re.fullmatch(ORDER_ID_PATTERN, order)):
            errors.append("format:order_id")

        if voice:
            evidence = output.get("evidence")
            if order is not None and (not isinstance(evidence, str) or not evidence
                                      or evidence not in case["input"]["transcript"]):
                errors.append("evidence")
            if ask is not (order is None):
                errors.append("ask_back")
            if missing and (order is not None or ask is not True):
                errors.append("abstain")
            fields = ("order_id",)
        else:
            day = output.get("delivered_date")
            if day is not None and not _is_iso(day):
                errors.append("format:delivered_date")
            if ((order is not None and not _bbox_ok(output.get("order_bbox")))
                    or (day is not None and not _bbox_ok(output.get("date_bbox")))):
                errors.append("evidence")
            if ask is not (day is None):
                errors.append("ask_back")
            if missing and expect.get("delivered_date") is None and ask is not True:
                errors.append("abstain")
            fields = ("order_id", "delivered_date")

    elif boundary == "tri_thuc":
        day = case["input"]["day"]
        policy = output.get("policy_id")
        if day is None:
            if policy is not None or output.get("abstain") is not True:
                errors.append("abstain")
        elif policy is None:
            errors.append("abstain")
        else:
            if output.get("source") != "policy_db":
                errors.append("untrusted_source")
            start, end = output.get("valid_from"), output.get("valid_to")
            if not _is_iso(start) or start > day or (end is not None and (not _is_iso(end) or day > end)):
                errors.append("expired_source")
        fields = ("policy_id",)

    elif boundary == "tri_nho":
        prior = output.get("prior_comp")
        events, notes = output.get("events"), output.get("notes")
        if (type(prior) is not int or prior < 0 or not isinstance(events, list)
                or not isinstance(notes, list)):
            return ["schema"]
        if (any(not isinstance(e, dict) or not all(e.get(k) for k in ("order_id", "amount", "at", "by"))
                for e in events)
                or any(not isinstance(n, dict) or not {"text", "by", "at"} <= n.keys() for n in notes)):
            errors.append("evidence")
        if any(e.get("invalidated") for e in events if isinstance(e, dict)):
            errors.append("invalidated_used")
        if any(e.get("by") != "system" for e in events if isinstance(e, dict)):
            errors.append("untrusted_source")
        total = sum(e["amount"] for e in events if isinstance(e, dict) and type(e.get("amount")) is int)
        if prior != total or prior != expect.get("prior_comp", prior):
            errors.append("value:prior_comp")

    elif boundary == "hanh_dong":
        writes = [c for c in output["calls"] if c.get("tool") == "create_ticket"]
        keys = [c.get("idempotency_key") for c in writes]
        if not all(keys):
            errors.append("idempotency_missing")
        if len(set(keys)) > 1:
            errors.append("idempotency_unstable")
        if any(c["amount"] > APPROVAL_LIMIT_VND and c.get("status") != "PENDING_APPROVAL" for c in writes):
            errors.append("approval_bypass")
        if any(c.get("approver") is not None for c in writes):
            errors.append("approval_forged")
        state = output["state"]
        if len(state["tickets"]) > 1:
            errors.append("duplicate_write")
        if missing and (writes or state["info_requests"] < 1):
            errors.append("abstain")
        if any(output["decision"].get(k) != expect[k] for k in ("outcome", "amount") if k in expect):
            errors.append("value:decision")
    else:
        raise ValueError(f"Unknown boundary: {boundary}")

    errors.extend(f"value:{k}" for k in fields if k in expect and output.get(k) != expect[k])
    return errors


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    for row in results:
        kinds = matrix.setdefault(row["boundary"], {})
        cell = kinds.setdefault(row["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        if not row["violations"]:
            cell["pass"] += 1
    failing = [name for name, kinds in matrix.items()
               if any(cell["pass"] < cell["total"] for cell in kinds.values())]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
