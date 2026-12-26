#!/usr/bin/env python3
"""Validate a Cleanroom App Lens report (JSON). Stdlib only, no network.

Checks: required structure, allowed authorization basis, evidence labels,
secret-looking patterns, and banned goals. Exit 0 = pass, 1 = fail.
"""
import json
import re
import sys

ALLOWED_BASIS = {"own", "written_authorization", "ctf_education", "open_source"}
LABELS = {"OBSERVED", "INFERRED", "UNKNOWN"}
BANNED = [
    r"bypass.{0,20}(drm|licen[cs]e|paywall|anti.?cheat|auth)",
    r"(crack|keygen|pirat)",
    r"(extract|steal|dump).{0,20}(credential|password|token|api.?key)",
    r"clone.{0,20}(app|application)",
]
SECRET_PATTERNS = [
    r"AKIA[0-9A-Z]{16}",                      # AWS access key id
    r"gh[pousr]_[A-Za-z0-9]{20,}",            # GitHub token
    r"sk-[A-Za-z0-9]{20,}",                   # API secret key shape
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?i)(password|passwd|secret|token)\s*[:=]\s*\S+",
]


def fail(errors, msg):
    errors.append(msg)


def main(path):
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    try:
        report = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"FAIL: not valid JSON ({exc})")
        return 1

    errors = []

    auth = report.get("authorization") or {}
    if auth.get("basis") not in ALLOWED_BASIS:
        fail(errors, f"authorization.basis must be one of {sorted(ALLOWED_BASIS)}")
    for field in ("owner", "scope"):
        if not str(auth.get(field, "")).strip():
            fail(errors, f"authorization.{field} is required")

    target = report.get("target") or {}
    for field in ("name", "version"):
        if not str(target.get(field, "")).strip():
            fail(errors, f"target.{field} is required")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", str(target.get("sha256", ""))):
        fail(errors, "target.sha256 must be 64 hex characters")

    if not str(report.get("question", "")).strip():
        fail(errors, "question is required (one exact behaviour)")

    evidence = report.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        fail(errors, "evidence must be a non-empty list")
    else:
        for i, item in enumerate(evidence):
            if item.get("label") not in LABELS:
                fail(errors, f"evidence[{i}].label must be one of {sorted(LABELS)}")
            if not str(item.get("claim", "")).strip():
                fail(errors, f"evidence[{i}].claim is required")
            if item.get("label") == "OBSERVED" and not str(item.get("source", "")).strip():
                fail(errors, f"evidence[{i}] OBSERVED claims need a source")

    if not isinstance(report.get("permissions"), list):
        fail(errors, "permissions must be a list (may be empty only if none exist)")

    spec = report.get("spec") or {}
    for field in ("inputs", "outputs", "states", "edge_cases"):
        if not spec.get(field):
            fail(errors, f"spec.{field} is required")

    rebuild = report.get("rebuild") or {}
    if not rebuild.get("plan"):
        fail(errors, "rebuild.plan is required")
    if not rebuild.get("acceptance_tests"):
        fail(errors, "rebuild.acceptance_tests is required (write tests before code)")

    lowered = raw.lower()
    for pattern in BANNED:
        if re.search(pattern, lowered):
            fail(errors, f"banned goal matched: /{pattern}/")
    for pattern in SECRET_PATTERNS:
        if re.search(pattern, raw):
            fail(errors, f"secret-looking pattern matched: /{pattern}/ — redact before sharing")

    if errors:
        print("FAIL:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("OK: authorized, complete, no secrets, no banned goal")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: validate.py <report.json>")
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
