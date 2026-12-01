#!/usr/bin/env python3
"""Post-process the 3D contribution graph SVG.

1. Removes the auto-generated language pie (`<g transform="translate(40, 520)">`)
   because it misrepresents this profile (upstream PRs and multi-repo work).
2. Replaces that bottom-left slot with a compact, theme-aware Activity Breakdown
   card populated from the live counts already embedded in the SVG's radar
   chart `<title>` elements (Commit, PullReq, Review, Issue, Repo).
3. Removes the `0 ★ 0 ⑂` star/fork counters at the bottom, keeping the total
   contributions count and date range clean.
"""

from __future__ import annotations

import math
import pathlib
import re
import sys

TARGET_DIR = pathlib.Path("profile-3d-contrib")
PIE_MARKER = '<g transform="translate(40, '


def find_target() -> pathlib.Path:
    """Locate the generated SVG."""
    files = sorted(TARGET_DIR.glob("*.svg"))
    if len(files) != 1:
        raise SystemExit(
            f"[strip-lang-pie] expected exactly 1 svg in {TARGET_DIR}/, found {len(files)}"
        )
    return files[0]


def strip_group(svg: str, marker: str) -> tuple[str, int]:
    """Remove a balanced `<g>...</g>` starting at `marker`; return (new_svg, start_idx)."""
    start = svg.find(marker)
    depth = 0
    i = start
    while True:
        next_open = svg.find("<g", i)
        next_close = svg.find("</g>", i)
        if next_close == -1:
            raise ValueError("unbalanced <g> while scanning group")
        if next_open != -1 and next_open < next_close:
            depth += 1
            i = next_open + 2
        else:
            depth -= 1
            i = next_close + 4
            if depth == 0:
                return svg[:start] + svg[i:], start


def extract_radar_counts(svg: str) -> dict[str, int]:
    """Extract live counts from `<text ...>Label<title>N</title></text>`."""
    counts: dict[str, int] = {}
    for label in ("Commit", "PullReq", "Review", "Issue", "Repo"):
        m = re.search(rf">{label}<title>(\d+)</title>", svg)
        counts[label] = int(m.group(1)) if m else 0
    return counts


def build_activity_card(counts: dict[str, int]) -> str:
    """Build a cute rounded Activity Breakdown card for the bottom-left slot."""
    rows = [
        ("Commits", counts.get("Commit", 0), "#4E8A6B"),
        ("Pull Requests", counts.get("PullReq", 0), "#F2D06B"),
        ("Code Reviews", counts.get("Review", 0), "#C9768F"),
        ("Issues", counts.get("Issue", 0), "#9FC29B"),
        ("Repositories", counts.get("Repo", 0), "#8A8478"),
    ]
    max_log = max((math.log10(v + 1) for _, v, _ in rows), default=1.0) or 1.0
    max_bar_w = 152

    lines = [
        '<g transform="translate(46, 526)">',
        '  <rect class="act-card" x="0" y="0" width="430" height="248" rx="18" stroke-width="1.5"/>',
        '  <circle cx="24" cy="27" r="5" fill="#4E8A6B"/>',
        '  <circle cx="40" cy="27" r="5" fill="#F2D06B"/>',
        '  <circle cx="56" cy="27" r="5" fill="#C9768F"/>',
        '  <text x="74" y="32" class="fill-weak" style="font-size: 13px; font-weight: 700; letter-spacing: 1.2px;">ACTIVITY · PAST 12 MONTHS</text>',
    ]

    for idx, (label, val, color) in enumerate(rows):
        y = 70 + idx * 38
        bar_w = max(10, round(max_bar_w * (math.log10(val + 1) / max_log))) if val > 0 else 6
        lines.append(
            f'  <text x="24" y="{y}" class="fill-fg" style="font-size: 16px; font-weight: 600;">{label}</text>'
        )
        lines.append(
            f'  <rect class="act-track" x="180" y="{y - 12}" width="{max_bar_w}" height="12" rx="6"/>'
        )
        lines.append(
            f'  <rect x="180" y="{y - 12}" width="{bar_w}" height="12" rx="6" fill="{color}"/>'
        )
        lines.append(
            f'  <text x="404" y="{y}" text-anchor="end" class="fill-fg" style="font-size: 16px; font-weight: 700;">{val}</text>'
        )

    lines.append("</g>")
    return "\n".join(lines)


def inject_card_styles(svg: str) -> str:
    """Add light/dark card styles right before `</style>`."""
    extra_css = (
        "\n.act-card { fill: #F6EFE1; stroke: #E6DAC4; }"
        "\n.act-track { fill: #EAE1CE; }"
        "\n@media (prefers-color-scheme: dark) {"
        "\n  .act-card { fill: #231F1B; stroke: #38312A; }"
        "\n  .act-track { fill: #312B25; }"
        "\n}\n"
    )
    return svg.replace("</style>", extra_css + "</style>", 1)


def strip_zero_star_fork(svg: str) -> str:
    """Remove the star and fork icons + counters in the bottom footer."""
    # Star icon group at translate(608, 802) and fork icon group at translate(736, 802)
    star_marker = '<g transform="translate(608, 802)'
    if star_marker in svg:
        svg, _ = strip_group(svg, star_marker)
    fork_marker = '<g transform="translate(736, 802)'
    if fork_marker in svg:
        svg, _ = strip_group(svg, fork_marker)
    # Remove the two <text ... x="650" y="830" ...>0<title>0</title></text> and x="772"
    svg = re.sub(r'<text[^>]*x="(?:650|772)" y="830"[^>]*>\d+<title>\d+</title></text>', "", svg)
    # Center the remaining `<num> contributions` text nicely
    svg = svg.replace('x="384" y="830"', 'x="610" y="830"')
    svg = svg.replace('x="394" y="830"', 'x="622" y="830"')
    return svg


def main() -> int:
    target = find_target()
    svg = target.read_text(encoding="utf-8")

    count = svg.count(PIE_MARKER)
    if count != 1:
        print(
            f"[strip-lang-pie] expected exactly 1 pie group, found {count}",
            file=sys.stderr,
        )
        return 1

    counts = extract_radar_counts(svg)
    before = len(svg)
    svg, insert_at = strip_group(svg, PIE_MARKER)
    card = build_activity_card(counts)
    svg = svg[:insert_at] + card + svg[insert_at:]
    svg = inject_card_styles(svg)
    svg = strip_zero_star_fork(svg)

    if PIE_MARKER in svg:
        print("[strip-lang-pie] pie marker still present after strip", file=sys.stderr)
        return 1
    if svg.count("<g") != svg.count("</g>"):
        print("[strip-lang-pie] <g> tags unbalanced after strip", file=sys.stderr)
        return 1

    target.write_text(svg, encoding="utf-8")
    print(
        f"[strip-lang-pie] {target.name}: updated ({before} -> {len(svg)} bytes), "
        f"counts={counts}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
