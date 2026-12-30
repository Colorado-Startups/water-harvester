#!/usr/bin/env python3
"""Standard-library repository integrity, navy-ink-floor, zero-CDN, and footer check.

Checks:
1. Required foundation files exist (including 00_project_system/tasks.md).
2. When 02_challenges/ exists, CH-01..CH-10 specs carry required headings.
3. When 05_3d_vision/provenance.json exists, every asset entry carries required non-empty fields.
4. Scans viewer/ (excluding viewer/vendor/) and 05_3d_vision/ for pure black ink (#001970 floor).
5. When viewer/ exists, rejects external http(s):// CDN references in .html/.css/.js (excluding vendor/).
6. Verifies required two-line footer in README.md, wiki/Home.md, and viewer/index.html when present.

Usage:
  python3 04_tools/check_repo_integrity.py
  python3 04_tools/check_repo_integrity.py --self-test
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

REQUIRED_ROOT_FILES = (
    "LICENSE",
    "LICENSING.md",
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "00_project_system/tasks.md",
)

REQUIRED_CHALLENGE_HEADINGS = (
    "## Problem Statement",
    "## Current State",
    "## Target Goal",
    "## How to Contribute",
)

REQUIRED_PROVENANCE_KEYS = (
    "asset",
    "tool",
    "license",
    "ai_generated",
    "source_notes",
)

REQUIRED_FOOTER_LINES = (
    "a Colorado Startups project",
    "A joint effort with Colorado Compute",
)

FOOTER_TARGETS = (
    "README.md",
    "wiki/Home.md",
    "viewer/index.html",
)

PURE_BLACK_PATTERNS = (
    ("hex-black-3", re.compile(r"#000(?![0-9a-fA-F])")),
    ("hex-black-4", re.compile(r"#000[fF](?![0-9a-fA-F])")),
    ("hex-black-6", re.compile(r"#000000(?![0-9a-fA-F])")),
    ("hex-black-8", re.compile(r"#000000[fF]{2}(?![0-9a-fA-F])")),
    (
        "rgb-black",
        re.compile(
            r"rgba?\(\s*0%?(?:\s*,\s*|\s+)0%?(?:\s*,\s*|\s+)0%?(?:\s*[,/)]|\s*$)",
            re.IGNORECASE,
        ),
    ),
    (
        "hsl-black",
        re.compile(
            r"hsla?\(\s*[\d.]+(?:deg|rad|grad|turn)?(?:\s*,\s*|\s+)[\d.]+%(?:\s*,\s*|\s+)0%(?:\s*[,/)]|\s*$)",
            re.IGNORECASE,
        ),
    ),
    (
        "css-black-keyword",
        re.compile(
            r"(?:color|background|background-color|border|border-color|outline|box-shadow|"
            r"text-shadow|text-decoration-color|caret-color|stop-color|fill|stroke)\s*:[^;{}]*\bblack\b",
            re.IGNORECASE,
        ),
    ),
    ("summit-night-forbidden", re.compile(r"#131[aA]33(?![0-9a-fA-F])")),
)

# Catch external CDN asset/script/font loads inside viewer/ (.html/.css/.js).
EXTERNAL_CDN_PATTERNS = (
    re.compile(r"""src\s*=\s*["']https?://""", re.IGNORECASE),
    re.compile(r"""href\s*=\s*["']https?://(?!(?:github\.com|colorado-startups\.github\.io)(?:/|["'#?]|$))""", re.IGNORECASE),
    re.compile(r"""@import\s+(?:url\()?["']?https?://""", re.IGNORECASE),
    re.compile(r"""url\(\s*["']?https?://""", re.IGNORECASE),
)


def scan_pure_black(text: str, rel_path: str) -> list[str]:
    findings: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for name, rx in PURE_BLACK_PATTERNS:
            if rx.search(line):
                findings.append(f"{rel_path}:{lineno}: FAIL [{name}] forbidden dark ink (floor is #001970)")
    return findings


def scan_external_cdn(text: str, rel_path: str) -> list[str]:
    findings: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for rx in EXTERNAL_CDN_PATTERNS:
            if rx.search(line):
                findings.append(f"{rel_path}:{lineno}: FAIL [external-cdn] vendor assets locally instead of loading external URLs")
    return findings


def validate_provenance_entry(entry: object, index: int) -> list[str]:
    errors: list[str] = []
    prefix = f"05_3d_vision/provenance.json: FAIL [entry-{index}]"
    if not isinstance(entry, dict):
        return [f"{prefix} must be an object"]
    for key in REQUIRED_PROVENANCE_KEYS:
        if key not in entry:
            errors.append(f"{prefix} missing key '{key}'")
            continue
        val = entry[key]
        if key == "ai_generated":
            if not isinstance(val, bool):
                errors.append(f"{prefix} key 'ai_generated' must be a boolean")
        elif not isinstance(val, str) or not val.strip():
            errors.append(f"{prefix} key '{key}' must be a non-empty string")
    return errors


def check_footer(root: Path, rel: str) -> list[str]:
    p = root / rel
    if not p.is_file():
        return []
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return [f"{rel}: FAIL [invalid-utf8] {exc}"]
    errors: list[str] = []
    for line in REQUIRED_FOOTER_LINES:
        if line not in text:
            errors.append(f"{rel}: FAIL [missing-footer] missing required line '{line}'")
    return errors


def check_repo(root: Path) -> list[str]:
    errors: list[str] = []

    for rel in REQUIRED_ROOT_FILES:
        if not (root / rel).is_file():
            errors.append(f"{rel}: FAIL [missing-file] required file is missing")

    for rel in FOOTER_TARGETS:
        errors.extend(check_footer(root, rel))

    ch_dir = root / "02_challenges"
    if ch_dir.is_dir():
        for idx in range(1, 11):
            prefix = f"CH-{idx:02d}_"
            matches = sorted(ch_dir.glob(f"{prefix}*.md"))
            if len(matches) != 1:
                errors.append(f"02_challenges/: FAIL [challenge-parity] expected 1 file for {prefix}*.md, found {len(matches)}")
                continue
            rel = str(matches[0].relative_to(root))
            try:
                body = matches[0].read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"{rel}: FAIL [invalid-utf8] {exc}")
                continue
            for heading in REQUIRED_CHALLENGE_HEADINGS:
                if heading not in body:
                    errors.append(f"{rel}: FAIL [challenge-heading] missing '{heading}'")

    prov = root / "05_3d_vision" / "provenance.json"
    if prov.is_file():
        try:
            data = json.loads(prov.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"05_3d_vision/provenance.json: FAIL [invalid-json] {exc}")
            data = None
        if isinstance(data, dict) and isinstance(data.get("assets"), list):
            for i, entry in enumerate(data["assets"]):
                errors.extend(validate_provenance_entry(entry, i))
        elif data is not None:
            errors.append("05_3d_vision/provenance.json: FAIL [schema] expected top-level object with 'assets' list")

    for scan_dir_name, exts, check_cdn in (
        ("viewer", {".html", ".css", ".js"}, True),
        ("05_3d_vision", {".py", ".json", ".svg", ".md"}, False),
    ):
        scan_dir = root / scan_dir_name
        if not scan_dir.is_dir():
            continue
        for path in sorted(scan_dir.rglob("*")):
            if not path.is_file():
                continue
            rel_parts = path.relative_to(scan_dir).parts
            if scan_dir_name == "viewer" and rel_parts and rel_parts[0] == "vendor":
                continue
            if path.suffix.lower() not in exts:
                continue
            rel = str(path.relative_to(root))
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"{rel}: FAIL [invalid-utf8] {exc}")
                continue
            errors.extend(scan_pure_black(text, rel))
            if check_cdn:
                errors.extend(scan_external_cdn(text, rel))

    return errors


def self_test() -> int:
    failures: list[str] = []

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for rel in REQUIRED_ROOT_FILES:
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            if rel == "README.md":
                p.write_text("# Demo\n\na Colorado Startups project\nA joint effort with Colorado Compute\n", encoding="utf-8")
            else:
                p.write_text("ok\n", encoding="utf-8")

        if errs := check_repo(root):
            failures.append(f"clean baseline failed: {errs}")

        # Missing footer caught
        (root / "README.md").write_text("# Demo\n", encoding="utf-8")
        if not any("missing-footer" in e for e in check_repo(root)):
            failures.append("did not catch missing required footer in README.md")
        (root / "README.md").write_text("# Demo\n\na Colorado Startups project\nA joint effort with Colorado Compute\n", encoding="utf-8")

        for sample in (
            "a { color: #000; }",
            "a { color: #000000; }",
            "a { color: #000f; }",
            "a { background: rgb(0, 0, 0); }",
            "a { background: rgb(0 0 0); }",
            "a { background: rgb(0%, 0%, 0%); }",
            "a { background: hsl(0,0%,0%); }",
            "a { background: hsl(180 50% 0%); }",
            "a { color: black; }",
            "a { border: 1px solid black; }",
            "a { color: #131A33; }",
        ):
            if not scan_pure_black(sample, "viewer/test.css"):
                failures.append(f"did not catch forbidden ink: {sample}")

        if scan_pure_black("a { color: #001970; background: #F6F7FB; border: 1px solid #D8DFEC; }", "viewer/test.css"):
            failures.append("false positive on #001970 / #F6F7FB")

        # External CDN check
        for bad_cdn in (
            '<script src="https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"></script>',
            '<script src="https://github.com/evil/script.js"></script>',
            '<link rel="stylesheet" href="https://github.com.evil.example/style.css">',
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter">',
            '@import url("https://unpkg.com/pkg/style.css");',
        ):
            if not scan_external_cdn(bad_cdn, "viewer/index.html"):
                failures.append(f"did not catch external CDN: {bad_cdn}")

        if scan_external_cdn('<a href="https://github.com/Colorado-Startups/geothermal-reactor">Repo</a>', "viewer/index.html"):
            failures.append("false positive on GitHub repo link")

        # Invalid UTF-8 in viewer must report FAIL, not crash
        vdir = root / "viewer"
        vdir.mkdir()
        (vdir / "bad.css").write_bytes(b"\xff\xfe")
        errs = check_repo(root)
        if not any("invalid-utf8" in e for e in errs):
            failures.append(f"did not report invalid UTF-8 cleanly: {errs}")
        (vdir / "bad.css").unlink()

        ch = root / "02_challenges"
        ch.mkdir()
        for i in range(1, 11):
            body = "\n".join(REQUIRED_CHALLENGE_HEADINGS) + "\n"
            if i == 1:
                body = "## Problem Statement\n"
            (ch / f"CH-{i:02d}_topic.md").write_text(body, encoding="utf-8")
        errs = check_repo(root)
        if not any("challenge-heading" in e for e in errs):
            failures.append(f"did not catch missing challenge heading: {errs}")

        prov_dir = root / "05_3d_vision"
        prov_dir.mkdir()
        bad_prov = {
            "assets": [
                {"asset": "a.glb", "tool": " ", "license": "CC0-1.0", "ai_generated": "no", "source_notes": "ok"}
            ]
        }
        (prov_dir / "provenance.json").write_text(json.dumps(bad_prov), encoding="utf-8")
        errs = check_repo(root)
        if not (any("non-empty string" in e for e in errs) and any("boolean" in e for e in errs)):
            failures.append(f"did not catch invalid provenance types/empties: {errs}")

    if failures:
        for f in failures:
            print(f"self-test: FAIL: {f}")
        return 1
    print("self-test: PASS (integrity, ink floor, zero-CDN, footer, UTF-8, challenge headers, provenance)")
    return 0


def main() -> int:
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        return self_test()
    root = Path(__file__).resolve().parent.parent
    errors = check_repo(root)
    if errors:
        for e in errors:
            print(e)
        return 1
    print("check_repo_integrity: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
