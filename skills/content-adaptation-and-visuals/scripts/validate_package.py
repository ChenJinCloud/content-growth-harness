#!/usr/bin/env python3
"""Check unified content package assets, editorial gates, and evidence."""
import argparse
import hashlib
import json
from pathlib import Path

import importlib.util as _importlib
_profile_path = Path(__file__).resolve().parents[2] / "content-growth-flow/scripts/product_profile.py"
_profile_spec = _importlib.spec_from_file_location("distribution_product_profile", _profile_path)
_profile = _importlib.module_from_spec(_profile_spec)
_profile_spec.loader.exec_module(_profile)

REQUIRED_ASSET_BY_FORMAT = {
    "screenshot": "image",
    "article": "body",
    "newsletter": "body",
    "social_cards": "image",
    "video": "video",
    "update_article": "body",
    "update_cards": "image",
    "update_video": "video",
}


def local_file(root, value):
    if not isinstance(value, str) or not value or "://" in value:
        raise ValueError("local file path required")
    path = (root / value).resolve()
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("missing/empty file: " + str(path))
    return path


def validate(path, ready=False, profile=None):
    data = json.loads(path.read_text())
    root = path.resolve().parent
    if data.get("schema_version") != 2:
        raise ValueError("unsupported schema")
    _profile.check_scope(data, profile)
    route = data.get("route", "quick_adapt")
    if route not in ("quick_adapt", "deep_original"):
        raise ValueError("invalid route: " + str(route))
    is_internal = data.get("source_id") in _profile.INTERNAL_SOURCE_IDS
    _profile.check_source(data.get("source_id"), profile, allow_internal=is_internal)
    for key in ("content_id", "version", "author"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("missing " + key)
    src_url = data.get("source_url")
    if not is_internal:
        if not isinstance(src_url, str) or not src_url.startswith(("https://", "http://")):
            raise ValueError("source_url requires http(s)")
    elif src_url is not None and (not isinstance(src_url, str) or not src_url.startswith(("https://", "http://"))):
        raise ValueError("optional source_url must be http(s) or null")
    if data.get("content_format") not in REQUIRED_ASSET_BY_FORMAT:
        raise ValueError("invalid content format")
    assets = data.get("assets")
    if not isinstance(assets, list) or not assets:
        raise ValueError("nonempty assets required")
    ids, roles = {}, set()
    for asset in assets:
        if not isinstance(asset.get("id"), str) or not asset["id"] or asset["id"] in ids:
            raise ValueError("asset ID missing/duplicate")
        if asset.get("role") not in ("body", "image", "cover", "video", "caption", "subtitle"):
            raise ValueError("invalid asset role")
        actual = local_file(root, asset.get("path"))
        if hashlib.sha256(actual.read_bytes()).hexdigest() != asset.get("sha256"):
            raise ValueError("asset hash mismatch: " + asset["id"])
        ids[asset["id"]] = asset["role"]
        roles.add(asset["role"])
    if REQUIRED_ASSET_BY_FORMAT[data["content_format"]] not in roles:
        raise ValueError("missing material for content format")
    if not isinstance(data.get("source_visual_ids"), list) or not isinstance(data.get("visual_map"), list):
        raise ValueError("source visual inventory required")
    source_ids = data["source_visual_ids"]
    if not all(isinstance(i, str) and i for i in source_ids) or len(source_ids) != len(set(source_ids)):
        raise ValueError("invalid source visual IDs")
    mapped = set()
    for mapping in data["visual_map"]:
        if mapping.get("source_id") not in source_ids or ids.get(mapping.get("asset_id")) not in ("image", "cover"):
            raise ValueError("invalid visual mapping")
        mapped.add(mapping["source_id"])
    if ready and set(source_ids) != mapped:
        raise ValueError("source images missing from final assets")
    if ("image" in roles or "cover" in roles) and not data.get("board"):
        raise ValueError("independent PNG board required")
    if data.get("board"):
        local_file(root, data["board"])
    if not isinstance(data.get("limitations"), list):
        raise ValueError("limitations must be a list")

    # Unified Stage 3 editorial gate (title, summary, review status, zero blocking issues)
    editorial = data.get("editorial")
    if editorial is not None:
        if not isinstance(editorial, dict):
            raise ValueError("editorial must be an object")
        for key in ("title", "summary"):
            if not isinstance(editorial.get(key), str) or not editorial[key].strip():
                raise ValueError("editorial." + key + " required")
        rev_status = editorial.get("review_status")
        if rev_status not in ("pending", "pass", "needs_fix"):
            raise ValueError("invalid editorial.review_status")
        blocking = editorial.get("blocking_issues", 0)
        if type(blocking) is not int or blocking < 0:
            raise ValueError("editorial.blocking_issues must be a non-negative integer")
        if rev_status != "pending":
            local_file(root, editorial.get("review_evidence"))
        if ready and (rev_status != "pass" or blocking != 0):
            raise ValueError("editorial review not passed or blocking issues remain")
    elif ready and route == "deep_original":
        raise ValueError("deep_original ready package requires editorial review block")

    for key in ("source_compare", "mobile", "png_board"):
        review = data.get("reviews", {}).get(key, {})
        if review.get("status") not in ("pending", "pass", "needs_fix", "source_limited"):
            raise ValueError("invalid review status: " + key)
        if review["status"] != "pending":
            local_file(root, review.get("evidence"))
        if ready and review["status"] != "pass":
            raise ValueError("review not passed: " + key)
    return data


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("package", type=Path)
    p.add_argument("--ready", action="store_true")
    p.add_argument("--profile", type=Path, required=True)
    a = p.parse_args()
    try:
        data = validate(a.package, a.ready, _profile.load_profile(a.profile))
        print(json.dumps({
            "valid": True,
            "ready_checks": a.ready,
            "route": data.get("route", "quick_adapt"),
            "product_id": data["product_id"],
            "content_id": data["content_id"],
            "version": data["version"],
        }))
    except (ValueError, KeyError, TypeError, OSError) as error:
        p.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
