"""Opal glass design language: the single source of truth for glass tokens.

Every glass, light and pearl value that Chirp UI, Sunwell, Chirp, Kida docs and
Bangle share is declared here once. scripts/build_opal_theme.py projects it
into templates/themes/opal.css (a token-only theme pack) and
templates/themes/opal.tokens.json (for consumers that are not Chirp UI apps).
Tests fail when either projection drifts from this module.

The language, in short:

* One light source, upper left (mirrored for right-to-left).
* Glass belongs to navigation, controls and overlays. Reading surfaces such as
  transcripts, code, diffs and tables stay opaque.
* A thin-film rim (cool cyan, pearl, violet, copper) marks glass edges and
  selection. A soft pearl specular sits where the light lands.
* Opal Gold on midnight indigo is the brand mark and keeps its own warm light.
* Reduced transparency, increased contrast and forced colors fall back to solid
  surfaces with clear borders.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

__all__ = [
    "CONTRAST_PAIRS",
    "OPAL_MODE_TOKENS",
    "OPAL_ROOT_TOKENS",
    "ModeToken",
    "contrast_ratio",
    "opal_tokens_document",
    "render_opal_theme",
    "render_opal_tokens_json",
]


@dataclass(frozen=True, slots=True)
class ModeToken:
    """A token whose value differs between light and dark appearances."""

    name: str
    light: str
    dark: str
    role: str


OPAL_ROOT_TOKENS: tuple[tuple[str, str, str], ...] = (
    ("--chirpui-glass-light-origin", "0% 0%", "Where the key light sits"),
    ("--chirpui-glass-blur", "10px", "Blur behind glass controls"),
    ("--chirpui-glass-blur-overlay", "20px", "Blur behind menus, palettes and sheets"),
    ("--chirpui-brand-gold", "#d9a441", "Opal Gold brand mark"),
    ("--chirpui-brand-midnight", "#16141f", "Midnight indigo brand field"),
)

OPAL_MODE_TOKENS: tuple[ModeToken, ...] = (
    ModeToken("--chirpui-bg", "#f6f4fb", "#16141f", "Page field"),
    ModeToken("--chirpui-bg-subtle", "#eeedf6", "#1c1a28", "Quiet field"),
    ModeToken("--chirpui-surface", "#ffffff", "#232134", "Opaque reading surface"),
    ModeToken("--chirpui-surface-alt", "#f3f1f9", "#2a2740", "Alternate reading surface"),
    ModeToken("--chirpui-surface-elevated", "#ffffff", "#2f2c45", "Raised opaque surface"),
    ModeToken("--chirpui-border", "#d9d3e6", "#3d3956", "Hairline"),
    ModeToken("--chirpui-text", "#221f33", "#ece8f6", "Body text"),
    ModeToken("--chirpui-text-muted", "#5c5672", "#b3abc8", "Secondary text"),
    ModeToken("--chirpui-accent", "#655082", "#b1a1d0", "Violet accent"),
    ModeToken("--chirpui-accent-hover", "#54426e", "#c9bce6", "Accent hover"),
    ModeToken("--chirpui-accent-secondary", "#166b7a", "#84bed6", "Cool accent"),
    ModeToken("--chirpui-on-accent", "#ffffff", "#16141f", "Text on accent"),
    ModeToken("--chirpui-primary", "var(--chirpui-accent)", "var(--chirpui-accent)", "Primary"),
    ModeToken("--chirpui-muted", "var(--chirpui-text-muted)", "var(--chirpui-text-muted)", "Muted"),
    ModeToken(
        "--chirpui-focus-ring", "rgba(101, 80, 130, 0.4)", "rgba(132, 190, 214, 0.5)", "Focus ring"
    ),
    ModeToken(
        "--chirpui-glass-bg", "rgba(255, 255, 255, 0.58)", "rgba(35, 33, 52, 0.62)", "Glass fill"
    ),
    ModeToken(
        "--chirpui-glass-border",
        "rgba(180, 165, 210, 0.7)",
        "rgba(167, 157, 200, 0.45)",
        "Glass edge",
    ),
    ModeToken(
        "--chirpui-frosted-bg",
        "rgba(255, 255, 255, 0.72)",
        "rgba(35, 33, 52, 0.78)",
        "Frosted fill",
    ),
    ModeToken(
        "--chirpui-frosted-border",
        "rgba(180, 165, 210, 0.8)",
        "rgba(167, 157, 200, 0.55)",
        "Frosted edge",
    ),
    ModeToken(
        "--chirpui-glass-rim",
        "linear-gradient(125deg, #6596b3, #f5e1fa 35%, #907fa6 62%, #a0808d)",
        "linear-gradient(125deg, #84bed6, #f5e1fa 35%, #b1a1d0 62%, #aa899e)",
        "Thin-film rim: cyan, pearl, violet, copper",
    ),
    ModeToken(
        "--chirpui-glass-specular",
        "radial-gradient(120% 90% at var(--chirpui-glass-light-origin), rgba(255, 255, 255, 0.75), rgba(245, 225, 250, 0.25) 35%, transparent 62%)",
        "radial-gradient(120% 90% at var(--chirpui-glass-light-origin), rgba(245, 225, 250, 0.2), rgba(156, 145, 211, 0.1) 35%, transparent 62%)",
        "Pearl specular where the light lands",
    ),
    ModeToken(
        "--chirpui-glass-highlight",
        "inset 0 1px 0 rgba(255, 255, 255, 0.85)",
        "inset 0 1px 0 rgba(156, 145, 211, 0.35)",
        "Top-edge light",
    ),
    ModeToken(
        "--chirpui-glass-lift",
        "0 18px 40px rgba(34, 31, 51, 0.12), 0 2px 6px rgba(34, 31, 51, 0.06)",
        "0 18px 40px rgba(0, 0, 0, 0.4), 0 2px 6px rgba(0, 0, 0, 0.25)",
        "Diffused shadow under lifted glass",
    ),
    ModeToken("--chirpui-glass-selection", "#dce3f6", "#363247", "Selected control fill"),
    ModeToken("--chirpui-glass-selection-edge", "#818fb1", "#88809d", "Selection lens edge"),
    ModeToken(
        "--chirpui-glass-halo",
        "rgba(194, 174, 234, 0.45)",
        "rgba(194, 174, 234, 0.35)",
        "Send and focus glow",
    ),
)

# (foreground token, background token, minimum ratio) checked in both modes.
CONTRAST_PAIRS: tuple[tuple[str, str, float], ...] = (
    ("--chirpui-text", "--chirpui-bg", 4.5),
    ("--chirpui-text", "--chirpui-surface", 4.5),
    ("--chirpui-text", "--chirpui-surface-alt", 4.5),
    ("--chirpui-text", "--chirpui-glass-selection", 4.5),
    ("--chirpui-text-muted", "--chirpui-bg", 4.5),
    ("--chirpui-text-muted", "--chirpui-surface", 4.5),
    ("--chirpui-on-accent", "--chirpui-accent", 4.5),
    ("--chirpui-accent", "--chirpui-surface", 4.5),
)


def _channel(value: int) -> float:
    c = value / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast_ratio(foreground: str, background: str) -> float:
    """WCAG contrast ratio between two opaque hex colors."""
    a, b = _luminance(foreground), _luminance(background)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _block(selector: str, mode: str, indent: str) -> list[str]:
    inner = indent + "    "
    lines = [f"{indent}{selector} {{", f"{inner}color-scheme: {mode};"]
    lines.extend(f"{inner}{token.name}: {getattr(token, mode)};" for token in OPAL_MODE_TOKENS)
    lines.append(f"{indent}}}")
    return lines


def render_opal_theme() -> str:
    """Return the generated themes/opal.css text."""
    lines = [
        "/* chirp-ui Opal theme pack",
        " *",
        " * Generated by scripts/build_opal_theme.py from chirp_ui.design_language.",
        " * Do not edit by hand. Glass, diffused light and pearl on midnight indigo.",
        " * Load after /static/chirpui.css.",
        " */",
        "",
        "@layer app.theme {",
        "    :root {",
        "        color-scheme: light dark;",
    ]
    lines += [f"        {name}: {value};" for name, value, _ in OPAL_ROOT_TOKENS]
    lines.append("    }")
    lines.append("")
    lines += _block('[data-theme="light"]', "light", "    ")
    lines.append("")
    lines += _block('[data-theme="dark"]', "dark", "    ")
    for mode in ("light", "dark"):
        lines.append("")
        lines.append(f"    @media (prefers-color-scheme: {mode}) {{")
        lines += _block('[data-theme="system"]', mode, "        ")
        lines.append("    }")
    lines.append("}")
    return "\n".join(lines) + "\n"


def opal_tokens_document() -> dict[str, object]:
    """Return the language as plain data for non-Chirp UI consumers."""
    return {
        "name": "opal",
        "generator": "chirp_ui.design_language",
        "root": {name: {"value": value, "role": role} for name, value, role in OPAL_ROOT_TOKENS},
        "modes": {
            token.name: {"light": token.light, "dark": token.dark, "role": token.role}
            for token in OPAL_MODE_TOKENS
        },
        "rules": [
            "Glass belongs to navigation, controls and overlays; reading surfaces stay opaque.",
            "One key light, upper left, mirrored for right-to-left.",
            "Reduced transparency, increased contrast and forced colors use solid surfaces.",
            "Never place a text label next to an icon; use one or the other.",
        ],
    }


def render_opal_tokens_json() -> str:
    """Return the generated themes/opal.tokens.json text."""
    return json.dumps(opal_tokens_document(), indent=2) + "\n"
