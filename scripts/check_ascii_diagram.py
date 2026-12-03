#!/usr/bin/env python3
"""CJK-aware ASCII diagram grid verifier for Dojo Forge.

Checks display-column alignment (east_asian_width: CJK = 2 cols, ASCII = 1 col),
bans Unicode box-drawing/arrow glyphs while allowing CJK text, enforces display
width limits (default: 88 cols), and verifies box walls and connectors.

Usage:
  python3 check_ascii_diagram.py diagram.txt [--width 88]
  python3 check_ascii_diagram.py --markdown path/to/lesson.md [--width 88]
  cat diagram.txt | python3 check_ascii_diagram.py [--width 88]

Exit 0 = clean, 1 = problems found.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

WIDE_CONT = "\x00"
CONN = "|+v^-"
BANNED_ARROW_CHARS = set("←↑→↓↔↕⇐⇑⇒⇓⇔⇕➜➔➤►◄▲▼")
SKIP_FENCE_LANGS = {
    "bash", "sh", "zsh", "shell", "console", "python", "py", "javascript", "js",
    "typescript", "ts", "tsx", "jsx", "yaml", "yml", "json", "toml", "ini",
    "diff", "sql", "html", "css", "scss", "xml", "go", "rust", "rs", "java",
    "c", "cpp", "csharp", "cs", "ruby", "rb", "php", "swift", "kotlin",
    "dockerfile", "makefile", "mermaid", "markdown", "md", "graphql", "proto",
}


def char_width(ch: str) -> int:
    if unicodedata.combining(ch):
        return 0
    return 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1


def display_width(s: str) -> int:
    return sum(char_width(c) for c in s)


def to_display_cells(line: str) -> list[str]:
    cells: list[str] = []
    for ch in line:
        w = char_width(ch)
        if w == 0:
            continue
        cells.append(ch)
        if w == 2:
            cells.append(WIDE_CONT)
    return cells


def is_banned_drawing_glyph(ch: str) -> bool:
    code = ord(ch)
    if 0x2500 <= code <= 0x259F:  # Box Drawing + Block Elements
        return True
    if ch in BANNED_ARROW_CHARS:
        return True
    return False


def check_diagram(lines: list[str], limit: int = 88, line_offset: int = 0) -> tuple[list[str], str]:
    cell_rows = [to_display_cells(l.rstrip()) for l in lines]
    max_w = max((len(r) for r in cell_rows), default=0)
    grid = [r + [" "] * (max_w - len(r)) for r in cell_rows]
    H = len(grid)

    def at(r: int, c: int) -> str:
        if 0 <= r < H and 0 <= c < max_w:
            return grid[r][c]
        return " "

    def is_word_cell(r: int, c: int) -> bool:
        ch = at(r, c)
        if ch == WIDE_CONT:
            return True
        return ch.isalnum()

    def isolated(r: int, c: int) -> bool:
        return not (is_word_cell(r, c - 1) or is_word_cell(r, c + 1))

    def lno(r: int) -> int:
        return r + 1 + line_offset

    errs: list[str] = []

    # 1. Ban Unicode box-drawing / Unicode arrows (allow CJK text)
    for r, raw in enumerate(lines):
        for ch in raw:
            if is_banned_drawing_glyph(ch):
                errs.append(
                    f"L{lno(r)}: banned Unicode drawing glyph {ch!r} (U+{ord(ch):04X}) "
                    "-- use plain ASCII + - | > < v ^"
                )
                break

    # 2. Display-width budget
    for r, raw in enumerate(lines):
        w = display_width(raw.rstrip())
        if w > limit:
            errs.append(
                f"L{lno(r)}: display width {w} > {limit} -- may wrap in split terminals or GitHub"
            )

    # 3. Find maximal horizontal borders (+---+) in display-column coordinates
    runs: list[tuple[int, int, int]] = []
    for r in range(H):
        c = 0
        while c < max_w:
            if at(r, c) in "-+":
                e = c
                while e + 1 < max_w and at(r, e + 1) in "-+":
                    e += 1
                seg = "".join(grid[r][c : e + 1])
                if seg[0] == "+" and seg[-1] == "+" and "-" in seg:
                    runs.append((r, c, e))
                c = e + 1
            else:
                c += 1

    # 4. Match closed boxes and detect CJK interior wall misalignment
    boxes: list[tuple[int, int, int, int]] = []
    used: set[tuple[int, int, int]] = set()
    run_set = set(runs)

    for (r, a, b) in runs:
        for y in range(r + 2, min(r + 14, H)):
            if (y, a, b) not in run_set:
                continue
            # Check if every interior row has '|' at column a and b
            left_ok = all(at(k, a) == "|" for k in range(r + 1, y))
            right_ok = all(at(k, b) == "|" for k in range(r + 1, y))
            if left_ok and right_ok:
                boxes.append((r, y, a, b))
                used.add((r, a, b))
                used.add((y, a, b))
                break
            if left_ok and not right_ok:
                # Specifically flag CJK / padding misalignment on interior rows
                misaligned_rows = []
                for k in range(r + 1, y):
                    if at(k, b) != "|":
                        nearby = [
                            col for col in range(max(a + 1, b - 4), min(max_w, b + 5))
                            if at(k, col) == "|"
                        ]
                        if nearby:
                            found = min(nearby, key=lambda col: abs(col - b))
                            misaligned_rows.append((k, found, found - b))
                if misaligned_rows:
                    for k, found, delta in misaligned_rows:
                        errs.append(
                            f"L{lno(k)}: right box wall '|' at display col {found+1}, "
                            f"expected col {b+1} (off by {delta:+d}) -- check CJK double-width padding"
                        )
                    boxes.append((r, y, a, b))
                    used.add((r, a, b))
                    used.add((y, a, b))
                    break

    inside: set[tuple[int, int]] = set()
    for (top, bot, a, b) in boxes:
        for y in range(top, bot + 1):
            for x in range(a, b + 1):
                inside.add((y, x))

    # 5. Borders that never close into a box (edge mismatch)
    for (r, a, b) in runs:
        if (r, a, b) in used:
            continue
        near = [
            (r2, a2, b2)
            for (r2, a2, b2) in runs
            if r2 != r
            and abs(r2 - r) <= 14
            and (a2, b2) != (a, b)
            and abs(a2 - a) <= 4
            and abs(b2 - b) <= 4
        ]
        if near:
            r2, a2, b2 = min(near, key=lambda t: abs(t[0] - r))
            errs.append(
                f"L{lno(r)}: border cols {a+1}-{b+1} vs L{lno(r2)} cols {a2+1}-{b2+1} "
                f"-- edges off by ({a2-a:+d},{b2-b:+d}), box never closes"
            )

    # 6. Connector continuity
    free_pipes = 0
    for r in range(H):
        for c in range(max_w):
            ch = at(r, c)
            if ch == "|":
                if (r, c) not in inside:
                    free_pipes += 1
                    up, dn = at(r - 1, c), at(r + 1, c)
                    if up not in CONN or dn not in CONN:
                        end = "above" if up not in CONN else "below"
                        errs.append(f"L{lno(r)}C{c+1}: '|' dangles -- nothing connected {end}")
            elif (
                ch in "><"
                and isolated(r, c)
                and (r, c) not in inside
                and (
                    at(r, c - 1) == "-" and at(r, c - 2) == "-"
                    if ch == ">"
                    else at(r, c + 1) == "-" and at(r, c + 2) == "-"
                )
            ):
                # Allow side-annotation pointers like "| Box |  <-- label text"
                if ch == "<":
                    e = c + 1
                    while e < max_w and at(r, e) == "-":
                        e += 1
                    is_side_label = (
                        at(r, e) == " "
                        and any(at(r, c - k) in "|+" for k in (1, 2, 3))
                    )
                    if is_side_label:
                        continue
                tgt = at(r, c + 1) if ch == ">" else at(r, c - 1)
                if tgt not in "|+":
                    errs.append(
                        f"L{lno(r)}C{c+1}: '{ch}' stops before {tgt!r} "
                        "-- horizontal arrow must touch '|' or '+'"
                    )
            elif ch in "v^" and isolated(r, c) and (r, c) not in inside:
                tgt = at(r + 1, c) if ch == "v" else at(r - 1, c)
                if tgt == " ":
                    errs.append(f"L{lno(r)}C{c+1}: '{ch}' points at empty space")

    arrows = sum(
        1
        for r in range(H)
        for c in range(max_w)
        if at(r, c) in "v^><" and isolated(r, c) and (r, c) not in inside
    )
    connection_diagram = arrows > 0 or free_pipes > 0

    # 7. Orphan boxes in connection diagrams
    if connection_diagram:
        for (top, bot, a, b) in boxes:
            label = "".join(
                ch for ch in grid[top + 1][a + 1 : b] if ch != WIDE_CONT
            ).strip() or "?"
            touch = 0
            for x in range(a, b + 1):
                touch += at(top - 1, x) in "|v+"
                touch += at(bot + 1, x) in "|^+"
            for y in range(top, bot + 1):
                touch += at(y, a - 1) in "->+"
                touch += at(y, b + 1) in "-<+"
            if touch == 0:
                errs.append(
                    f"L{lno(top)}: box '{label}' has no connector touching it "
                    "-- connect it or move to text notes"
                )
        if len(boxes) >= 2 and arrows == 0:
            errs.append(
                f"L{lno(0)}: no arrowheads (v ^ > <) found between boxes -- direction is unclear"
            )

    kind = "connection" if connection_diagram else "geometry"
    summary = (
        f"OK: {H} lines, max width {max_w}/{limit}, "
        f"{len(boxes)} closed boxes, {arrows} arrowheads, {kind} diagram"
    )
    return errs, summary


def looks_like_diagram(lines: list[str]) -> bool:
    text = "\n".join(lines)
    if re.search(r"\+[-+]+\+", text):
        return True
    if re.search(r"(-->|<-{2,}|^\s*\|[\s|]*$)", text, re.MULTILINE):
        return True
    return False


def extract_markdown_diagrams(md_text: str) -> list[tuple[int, list[str]]]:
    diagrams: list[tuple[int, list[str]]] = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^\s*(`{3,})(\w*)\s*$", lines[i])
        if m:
            fence, lang = m.group(1), m.group(2).lower()
            start_line = i + 1  # 0-based index of first body line
            i += 1
            body: list[str] = []
            while i < len(lines) and not re.match(rf"^\s*{re.escape(fence)}\s*$", lines[i]):
                body.append(lines[i])
                i += 1
            if lang not in SKIP_FENCE_LANGS and looks_like_diagram(body):
                diagrams.append((start_line, body))
        i += 1
    return diagrams


def main() -> int:
    parser = argparse.ArgumentParser(description="CJK-aware ASCII diagram verifier")
    parser.add_argument("path", nargs="?", help="Diagram or Markdown file path (default: stdin)")
    parser.add_argument("--width", type=int, default=88, help="Max display width (default: 88)")
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="Scan all ASCII diagram fenced blocks inside a Markdown file",
    )
    args = parser.parse_args()

    text = Path(args.path).read_text(encoding="utf-8") if args.path else sys.stdin.read()

    if args.markdown:
        blocks = extract_markdown_diagrams(text)
        if not blocks:
            print(f"OK: no ASCII diagrams found in {args.path or 'stdin'}")
            return 0
        all_errs: list[str] = []
        for idx, (offset, block_lines) in enumerate(blocks, 1):
            errs, summary = check_diagram(block_lines, limit=args.width, line_offset=offset)
            if errs:
                all_errs.extend(errs)
            else:
                print(f"[Diagram #{idx} @ L{offset+1}] {summary}")
        for e in all_errs:
            print("ERROR " + e)
        return 1 if all_errs else 0

    lines = text.rstrip("\n").split("\n")
    errs, summary = check_diagram(lines, limit=args.width)
    if errs:
        for e in errs:
            print("ERROR " + e)
        return 1
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
