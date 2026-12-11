#!/usr/bin/env python3
"""Validate post-publish analytics, anonymized lead handoffs, and base writebacks linked to a receipt."""
import argparse
import importlib.util
import json
import re
from datetime import datetime
from pathlib import Path

_profile_path = Path(__file__).resolve().parents[2] / "content-growth-flow/scripts/product_profile.py"
_profile_spec = importlib.util.spec_from_file_location("distribution_product_profile", _profile_path)
_profile = importlib.util.module_from_spec(_profile_spec)
_profile_spec.loader.exec_module(_profile)

_receipt_path = Path(__file__).resolve().parent / "check_receipt.py"
_receipt_spec = importlib.util.spec_from_file_location("distribution_receipt", _receipt_path)
_receipt = importlib.util.module_from_spec(_receipt_spec)
_receipt_spec.loader.exec_module(_receipt)

VALID_LEAD_STATUSES = ("new", "qualified", "scheduled", "closed", "archived")
VALID_FEEDBACK_MODULES = (
    "01-goals-and-metrics",
    "02-audience-and-icp",
    "03-brand-context",
    "04-reference-assets",
    "06-content-production",
)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?:\+?\d[\d\s-]{8,}\d)")


def local_file(root, value):
    if not isinstance(value, str) or not value or "://" in value:
        raise ValueError("local file path required")
    path = (root / value).resolve()
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("missing/empty file: " + str(path))
    return path


def reject_pii(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            reject_pii(v)
    elif isinstance(obj, list):
        for v in obj:
            reject_pii(v)
    elif isinstance(obj, str):
        if EMAIL_RE.search(obj) or PHONE_RE.search(obj):
            raise ValueError("inline PII (email or phone) is forbidden in loop ledger; keep PII in private CRM")


def validate(path, profile=None):
    data = json.loads(path.read_text(encoding="utf-8"))
    root = path.resolve().parent
    if data.get("schema_version") != 2:
        raise ValueError("unsupported loop schema")
    _profile.check_scope(data, profile)
    for key in ("content_id", "version"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("missing " + key)

    # Link strictly to verified publication receipt on same product_id/content_id/version
    receipt_path = local_file(root, data.get("receipt"))
    receipt_raw = json.loads(receipt_path.read_text(encoding="utf-8"))
    _receipt.validate(receipt_path, before=False, profile=profile)
    if any(receipt_raw.get(k) != data.get(k) for k in ("product_id", "content_id", "version")):
        raise ValueError("loop/receipt identity mismatch")

    obs_time = datetime.fromisoformat(data["observed_at"].replace("Z", "+00:00"))
    if obs_time.utcoffset() is None:
        raise ValueError("observed_at requires timezone")
    local_file(root, data.get("baseline_ref"))

    metrics = data.get("metrics")
    if not isinstance(metrics, dict) or not metrics:
        raise ValueError("metrics object required")
    for k, v in metrics.items():
        if v == "missing":
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0:
            raise ValueError(f"metric {k} must be non-negative number or 'missing'")

    leads = data.get("leads", [])
    if not isinstance(leads, list):
        raise ValueError("leads must be a list")
    reject_pii(leads)
    seen_leads = set()
    for lead in leads:
        if not isinstance(lead, dict):
            raise ValueError("lead must be an object")
        lid = lead.get("lead_id")
        if not isinstance(lid, str) or not lid.strip() or lid in seen_leads:
            raise ValueError("lead_id missing or duplicate")
        seen_leads.add(lid)
        if lead.get("status") not in VALID_LEAD_STATUSES:
            raise ValueError("invalid lead status: " + str(lead.get("status")))
        for fkey in ("channel", "owner_role", "stated_need"):
            if not isinstance(lead.get(fkey), str) or not lead[fkey].strip():
                raise ValueError("lead missing " + fkey)

    feedback = data.get("feedback_actions", [])
    if not isinstance(feedback, list):
        raise ValueError("feedback_actions must be a list")
    reject_pii(feedback)
    for act in feedback:
        if not isinstance(act, dict):
            raise ValueError("feedback action must be an object")
        if act.get("target_module") not in VALID_FEEDBACK_MODULES:
            raise ValueError("invalid feedback target_module: " + str(act.get("target_module")))
        if not isinstance(act.get("summary"), str) or not act["summary"].strip():
            raise ValueError("feedback action missing summary")
        if act.get("status") not in ("planned", "applied"):
            raise ValueError("invalid feedback action status")

    return {
        "valid": True,
        "product_id": data["product_id"],
        "content_id": data["content_id"],
        "version": data["version"],
        "metrics_observed": sum(1 for v in metrics.values() if v != "missing"),
        "metrics_missing": sum(1 for v in metrics.values() if v == "missing"),
        "leads": len(leads),
        "feedback_actions": len(feedback),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("loop", type=Path)
    p.add_argument("--profile", type=Path, required=True)
    a = p.parse_args()
    try:
        print(json.dumps(validate(a.loop, _profile.load_profile(a.profile))))
    except (ValueError, KeyError, TypeError, OSError) as error:
        p.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
