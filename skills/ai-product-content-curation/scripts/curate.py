#!/usr/bin/env python3
"""Validate editorial decisions and emit a chronological pool plus a video list."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import importlib.util as _importlib
_profile_path = Path(__file__).resolve().parents[2] / "ai-product-content-distribution/scripts/product_profile.py"
_profile_spec = _importlib.spec_from_file_location("distribution_product_profile", _profile_path)
_profile = _importlib.module_from_spec(_profile_spec)
_profile_spec.loader.exec_module(_profile)


def timestamp(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.utcoffset() is None:
        raise ValueError("timestamp requires timezone")
    return dt


def publication_time(value):
    if len(value) == 10:
        return datetime.strptime(value, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return timestamp(value)


def validate(data, profile=None):
    if data.get("schema_version") != 2 or not isinstance(data.get("coverage"), str) or not data["coverage"].strip():
        raise ValueError("schema_version=2 and coverage required")
    _profile.check_scope(data, profile)
    as_of = timestamp(data["as_of"])
    if not isinstance(data.get("items"), list):
        raise ValueError("items must be a list")
    seen = set()
    for row in data["items"]:
        _profile.check_source(row.get("source_id"), profile)
        for key in ("content_id", "version", "title", "author", "source_url", "reason", "evidence"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError("missing " + key)
        if not row["source_url"].startswith(("https://", "http://")):
            raise ValueError("source_url requires http(s)")
        if row["content_id"] in seen:
            raise ValueError("duplicate content_id: " + row["content_id"])
        seen.add(row["content_id"])
        if any(k in row for k in ("priority", "publishing_account", "target_platform")):
            raise ValueError("selection cannot assign priority/platform/account")
        if row.get("category") not in (profile.get("editorial", {}).get("categories", _profile.DEFAULT_CATEGORIES) if profile else _profile.DEFAULT_CATEGORIES):
            raise ValueError("invalid category")
        if row.get("form") not in ("article", "post", "quote", "video", "release"):
            raise ValueError("invalid form")
        if row.get("decision") not in ("include", "hold", "exclude"):
            raise ValueError("invalid decision")
        if not isinstance(row.get("related_ids"), list) or not all(isinstance(i, str) for i in row["related_ids"]):
            raise ValueError("related_ids must be a string array")
        if type(row.get("media_checked")) is not bool:
            raise ValueError("media_checked must be boolean")
        video = row.get("has_video")
        if video is not None and type(video) is not bool:
            raise ValueError("has_video must be boolean or null")
        if row["media_checked"] and video is None or not row["media_checked"] and video is not None:
            raise ValueError("media evidence and has_video disagree")
        if row["form"] == "video" and video is not True:
            raise ValueError("video form requires has_video=true")
        if video is True:
            if row.get("video_status") not in ("file_acquired", "link_only", "needs_material"):
                raise ValueError("video status required")
        elif row.get("video_status") is not None:
            raise ValueError("non-video cannot have video status")
        published = publication_time(row["published_at"]) if row.get("published_at") else None
        if published and published > as_of:
            raise ValueError("published_at is after inspection time")
        if row["decision"] == "include":
            if not published or not row["media_checked"]:
                raise ValueError("include requires known time and inspected media")
            if row["category"] == "活动":
                start = timestamp(row["event_start"]) if row.get("event_start") else None
                if not start or start <= as_of or row.get("cta_verified") is not True:
                    raise ValueError("included event must be future with verified CTA")
    return sorted([r for r in data["items"] if r["decision"] == "include"],
                  key=lambda r: publication_time(r["published_at"]), reverse=True)


def cell(value):
    # Real newlines become in-cell breaks; literal escaped newlines must never split rows.
    return str(value).replace("|", "&#124;").replace("\\n", "<br>").replace("\n", "<br>")


def table(headers, rows):
    return "| " + " | ".join(headers) + " |\n| " + " | ".join(["---"] * len(headers)) + " |\n" + "".join(
        "| " + " | ".join(cell(v) for v in row) + " |\n" for row in rows)


def emit(data, output, profile=None):
    candidates = validate(data, profile)  # Validate full input before creating any files.
    output.mkdir(parents=True, exist_ok=True)
    (output / "candidates.json").write_text(json.dumps({**data, "items": candidates}, ensure_ascii=False, indent=2) + "\n")
    (output / "candidates.md").write_text("# 分发候选\n\n" + data["coverage"] + "\n\n" + table(
        ["发布时间", "类别", "内容形态", "主题", "来源与作者", "入选理由 / 待核实条件"],
        [[r["published_at"], r["category"], r["form"] + (" · 含视频" if r["has_video"] else ""),
          r["title"], r["author"] + " · " + r["source_url"], r["reason"]] for r in candidates]))
    videos = [r for r in data["items"] if r["has_video"] is True]
    videos.sort(key=lambda r: publication_time(r["published_at"]).timestamp() if r.get("published_at") else float("-inf"), reverse=True)
    (output / "videos.md").write_text("# 独立视频清单\n\n" + table(
        ["内容 ID", "来源帖", "发布时间", "筛选状态", "视频文件状态"],
        [[r["content_id"], r["source_url"], r.get("published_at") or "待核实", r["decision"], r["video_status"]] for r in videos]))
    (output / "review.md").write_text("# 待核实与排除\n\n" + table(
        ["内容 ID", "状态", "原因"], [[r["content_id"], r["decision"], r["reason"]] for r in data["items"] if r["decision"] != "include"]))
    return {"included": len(candidates), "videos": len(videos), "output": str(output)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--profile", type=Path, required=True)
    a = p.parse_args()
    try:
        print(json.dumps(emit(json.loads(a.input.read_text()), a.output, _profile.load_profile(a.profile)), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError) as error:
        p.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
