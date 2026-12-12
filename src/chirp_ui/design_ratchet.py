"""Design ratchet: counts design-language regressions in CSS and only lets them fall.

Usage:

    python -m chirp_ui.design_ratchet --baseline design-ratchet.baseline.json PATH...
    python -m chirp_ui.design_ratchet --baseline design-ratchet.baseline.json --update PATH...

Each CSS file gets three counts:

* raw_color: color literals (hex, rgb, hsl, oklch...) in ordinary declarations.
  Colors belong in custom properties that come from the token source, so
  component rules should only read var(...).
* translucency_without_fallback: backdrop-filter declarations in a file that
  has no prefers-reduced-transparency branch.
* glass_on_reading: glass treatments (backdrop blur or glass tokens) on
  selectors for reading surfaces such as code, tables, transcripts and diffs.

The check fails when any count rises above the baseline, or when a file that
is not in the baseline has a nonzero count. --update lowers the baseline to
the current counts and refuses to raise it unless --allow-raise is passed.
The module has no third-party dependencies so other repos can run it too.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterator, Sequence
from pathlib import Path

__all__ = ["METRICS", "compare", "iter_declarations", "main", "measure_css", "measure_paths"]

METRICS: tuple[str, ...] = ("raw_color", "translucency_without_fallback", "glass_on_reading")

_COMMENT = re.compile(r"/\*.*?\*/", re.S)
_COLOR = re.compile(
    r"(?<![\w-])#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb)\(",
)
_GLASS_VALUE = re.compile(r"--chirpui-(?:glass|frosted)-|--glass-")
_PROPERTY = re.compile(r"-{0,2}[A-Za-z][\w-]*")
DEFAULT_READING = (
    r"(?<![\w-])(?:pre|code|kbd|samp|table|td|th)(?![\w-])"
    r"|transcript|diff|prose|markdown|reader|receipt"
)


def iter_declarations(css: str) -> Iterator[tuple[tuple[str, ...], str, str]]:
    """Yield (prelude stack, property, value) for every declaration."""
    text = _COMMENT.sub("", css)
    stack: list[str] = []
    buf: list[str] = []
    quote = ""
    parens = 0

    def flush() -> tuple[tuple[str, ...], str, str] | None:
        chunk = "".join(buf).strip()
        buf.clear()
        if not stack or ":" not in chunk or chunk.startswith("@"):
            return None
        name, value = chunk.split(":", 1)
        name = name.strip()
        if not _PROPERTY.fullmatch(name):
            return None
        return tuple(stack), (name if name.startswith("--") else name.lower()), value.strip()

    for ch in text:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = ""
            continue
        if ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == "(":
            parens += 1
            buf.append(ch)
        elif ch == ")":
            parens = max(0, parens - 1)
            buf.append(ch)
        elif parens:
            buf.append(ch)
        elif ch == "{":
            stack.append(" ".join("".join(buf).split()))
            buf.clear()
        elif ch == "}":
            item = flush()
            if item:
                yield item
            if stack:
                stack.pop()
        elif ch == ";":
            item = flush()
            if item:
                yield item
        else:
            buf.append(ch)


def measure_css(css: str, reading: str = DEFAULT_READING) -> dict[str, int]:
    """Return the ratchet counts for one stylesheet."""
    reading_re = re.compile(reading, re.I)
    has_fallback = "prefers-reduced-transparency" in css
    counts = dict.fromkeys(METRICS, 0)
    for stack, name, value in iter_declarations(css):
        if name.startswith("--"):
            continue
        if name not in {"content", "font-family"}:
            counts["raw_color"] += len(_COLOR.findall(value))
        is_blur = name in {"backdrop-filter", "-webkit-backdrop-filter"} and value.strip() != "none"
        if is_blur and not has_fallback and name == "backdrop-filter":
            counts["translucency_without_fallback"] += 1
        selectors = " ".join(p for p in stack if not p.startswith("@"))
        if (is_blur or _GLASS_VALUE.search(value)) and reading_re.search(selectors):
            counts["glass_on_reading"] += 1
    return counts


def measure_paths(
    paths: Sequence[Path], root: Path, reading: str = DEFAULT_READING
) -> dict[str, dict[str, int]]:
    """Measure every .css file under paths, keyed by path relative to root."""
    files: list[Path] = []
    for path in paths:
        files += sorted(path.rglob("*.css")) if path.is_dir() else [path]
    result: dict[str, dict[str, int]] = {}
    for file in files:
        key = file.resolve().relative_to(root.resolve()).as_posix()
        result[key] = measure_css(file.read_text(encoding="utf-8"), reading)
    return result


def compare(
    current: dict[str, dict[str, int]], baseline: dict[str, dict[str, int]]
) -> tuple[list[str], list[str]]:
    """Return (regressions, improvements) as readable lines."""
    regressions: list[str] = []
    improvements: list[str] = []
    for file, counts in sorted(current.items()):
        allowed = baseline.get(file, {})
        for metric in METRICS:
            now = counts.get(metric, 0)
            was = allowed.get(metric, 0)
            if now > was:
                regressions.append(f"{file}: {metric} rose from {was} to {now}")
            elif now < was:
                improvements.append(f"{file}: {metric} fell from {was} to {now}")
    return regressions, improvements


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Design ratchet for CSS")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--reading", default=DEFAULT_READING, help="Regex for reading-surface selectors"
    )
    parser.add_argument(
        "--update", action="store_true", help="Lower the baseline to the current counts"
    )
    parser.add_argument(
        "--allow-raise", action="store_true", help="With --update, accept higher counts"
    )
    args = parser.parse_args(argv)

    current = measure_paths(args.paths, args.root, args.reading)
    baseline: dict[str, dict[str, int]] = {}
    if args.baseline.exists():
        baseline = json.loads(args.baseline.read_text(encoding="utf-8")).get("files", {})
    regressions, improvements = compare(current, baseline)

    if args.update:
        if regressions and not args.allow_raise:
            print("Refusing to raise the design ratchet baseline:", file=sys.stderr)
            for line in regressions:
                print(f"  {line}", file=sys.stderr)
            return 1
        kept = {f: c for f, c in sorted(current.items()) if any(c.values())}
        doc = {"metrics": list(METRICS), "files": kept}
        args.baseline.write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"Design ratchet baseline written to {args.baseline}")
        return 0

    if regressions:
        print(
            "Design ratchet: counts went up. Use tokens, add a fallback, or keep glass off reading surfaces."
        )
        for line in regressions:
            print(f"  {line}")
        return 1
    if improvements:
        print("Design ratchet passed and some counts fell. Run with --update to lock them in:")
        for line in improvements:
            print(f"  {line}")
    else:
        print("Design ratchet passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
