#!/usr/bin/env python3
"""Validate a publication receipt; never performs a platform action."""
import argparse
import importlib.util
import json
from datetime import datetime
from pathlib import Path

import importlib.util as _importlib
_profile_path = Path(__file__).resolve().parents[2] / "ai-product-content-distribution/scripts/product_profile.py"
_profile_spec = _importlib.spec_from_file_location("distribution_product_profile", _profile_path)
_profile = _importlib.module_from_spec(_profile_spec)
_profile_spec.loader.exec_module(_profile)


def file_path(root, value):
    if not isinstance(value, str) or not value or "://" in value:
        raise ValueError("local evidence file required")
    path = (root / value).resolve()
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("missing evidence: " + str(path))
    return path


def validate(path, before=False, profile=None):
    d = json.loads(path.read_text())
    root = path.resolve().parent
    if d.get("schema_version") != 2:
        raise ValueError("unsupported receipt schema")
    _profile.check_scope(d, profile)
    _profile.check_target(d, profile)
    for key in ("content_id", "version", "platform", "account_id", "account_name", "observed_account_id", "observed_account_name"):
        if not isinstance(d.get(key), str) or not d[key].strip():
            raise ValueError("missing " + key)
    if d["account_id"] != d["observed_account_id"] or d["account_name"] != d["observed_account_name"]:
        raise ValueError("platform account mismatch")
    file_path(root, d.get("account_evidence"))
    auth = d.get("authorization", {})
    if d.get("action") not in ("draft", "publish", "update", "rollback"):
        raise ValueError("invalid action")
    for key in ("product_id", "content_id", "version", "platform", "account_id", "action"):
        if d[key] != auth.get(key):
            raise ValueError("authorization scope mismatch: " + key)
    if not isinstance(auth.get("evidence"), str) or not auth["evidence"].strip():
        raise ValueError("authorization reference required")
    time = datetime.fromisoformat(d["recorded_at"].replace("Z", "+00:00"))
    if time.utcoffset() is None:
        raise ValueError("recorded_at requires timezone")
    if not isinstance(d.get("notes"), str):
        raise ValueError("notes required")
    state, visual = d.get("state"), d.get("visual_status")
    if state not in ("prepared", "draft_saved", "scheduled", "submitted", "published", "unknown", "failed"):
        raise ValueError("invalid state")
    if visual not in ("pending", "pass", "needs_fix", "blocked"):
        raise ValueError("invalid visual_status")
    if before and (state != "prepared" or visual != "pending"):
        raise ValueError("before-action requires prepared/pending")
    # Package contract is shared by the two adjacent workflow stages.
    helper = Path(__file__).resolve().parents[2] / "ai-product-content-adaptation/scripts/validate_package.py"
    spec = importlib.util.spec_from_file_location("distribution_package", helper)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    package = module.validate(file_path(root, d.get("package")), ready=before, profile=profile)
    if any(package[k] != d[k] for k in ("product_id", "content_id", "version")):
        raise ValueError("receipt/package version mismatch")
    if state != "prepared":
        file_path(root, d.get("state_evidence"))
    if state in ("draft_saved", "scheduled", "submitted", "published"):
        if not isinstance(d.get("platform_post_id"), str) or not d["platform_post_id"].strip():
            raise ValueError("platform post ID required")
        if not isinstance(d.get("url"), str) or not d["url"].startswith(("http://", "https://")):
            raise ValueError("platform URL required")
    if state == "scheduled":
        if d["action"] not in ("publish", "update"):
            raise ValueError("scheduled requires publish/update action")
        if d.get("schedule_confirmed") is not True:
            raise ValueError("scheduled requires native platform confirmation")
        if not isinstance(d.get("mass_notification"), bool):
            raise ValueError("scheduled requires mass_notification boolean")
        planned = datetime.fromisoformat(d["scheduled_for"].replace("Z", "+00:00"))
        if planned.utcoffset() is None:
            raise ValueError("scheduled_for requires timezone")
        if planned <= time:
            raise ValueError("scheduled_for must follow recorded_at")
    if "public_version_verified" in d and not isinstance(d["public_version_verified"], bool):
        raise ValueError("public_version_verified must be boolean")
    if state == "published" and d["action"] in ("update", "rollback") and d.get("public_version_verified") is not True:
        raise ValueError("published revision requires current public version verification")
    if d.get("public_version_verified") is True:
        if state != "published":
            raise ValueError("public version verification requires published state")
        file_path(root, d.get("public_version_evidence"))
    if visual in ("pass", "needs_fix"):
        if state != "published":
            raise ValueError("reader review cannot pass before publication")
        file_path(root, d.get("visual_evidence"))
    return {"valid": True, "state": state, "visual_status": visual,
            "complete": state == "published" and visual == "pass", "before_action_checks": before}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("receipt", type=Path)
    p.add_argument("--before-action", action="store_true")
    p.add_argument("--profile", type=Path, required=True)
    a = p.parse_args()
    try:
        print(json.dumps(validate(a.receipt, a.before_action, _profile.load_profile(a.profile))))
    except (ValueError, KeyError, TypeError, OSError) as error:
        p.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
