"""Contracts for the shared Opal glass design language and the design ratchet."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from chirp_ui.design_language import (
    CONTRAST_PAIRS,
    OPAL_MODE_TOKENS,
    contrast_ratio,
    render_opal_theme,
    render_opal_tokens_json,
)
from chirp_ui.design_ratchet import compare, main, measure_css

ROOT = Path(__file__).resolve().parents[1]
THEMES = ROOT / "src/chirp_ui/templates/themes"


def test_generated_opal_outputs_match_source() -> None:
    assert (THEMES / "opal.css").read_text(encoding="utf-8") == render_opal_theme()
    assert (THEMES / "opal.tokens.json").read_text(encoding="utf-8") == render_opal_tokens_json()


@pytest.mark.parametrize("mode", ["light", "dark"])
@pytest.mark.parametrize(("fg", "bg", "minimum"), CONTRAST_PAIRS)
def test_opal_text_contrast(mode: str, fg: str, bg: str, minimum: float) -> None:
    values = {token.name: getattr(token, mode) for token in OPAL_MODE_TOKENS}
    assert contrast_ratio(values[fg], values[bg]) >= minimum


def test_opal_carries_rim_specular_and_lift_in_both_modes() -> None:
    names = {token.name for token in OPAL_MODE_TOKENS}
    assert {"--chirpui-glass-rim", "--chirpui-glass-specular", "--chirpui-glass-lift"} <= names
    doc = json.loads(render_opal_tokens_json())
    assert (
        doc["modes"]["--chirpui-glass-rim"]["light"] != doc["modes"]["--chirpui-glass-rim"]["dark"]
    )


def test_glass_surfaces_have_solid_fallbacks() -> None:
    css = (ROOT / "src/chirp_ui/templates/css/partials/039_surface.css").read_text(encoding="utf-8")
    assert "prefers-reduced-transparency: reduce" in css
    assert "forced-colors: active" in css


def test_repo_css_stays_within_ratchet_baseline() -> None:
    assert (
        main(
            [
                "--baseline",
                str(ROOT / "design-ratchet.baseline.json"),
                "--root",
                str(ROOT),
                str(ROOT / "src/chirp_ui/templates/css/partials"),
                str(ROOT / "src/chirp_ui/templates/themes"),
            ]
        )
        == 0
    )


def test_ratchet_counts_raw_colors_but_not_tokens() -> None:
    css = ":root { --x: #fff; } .a { color: #123456; background: rgb(0 0 0); border-color: var(--x); }"
    assert measure_css(css)["raw_color"] == 2


def test_ratchet_flags_blur_without_reduced_transparency_fallback() -> None:
    css = ".bar { backdrop-filter: blur(10px); }"
    assert measure_css(css)["translucency_without_fallback"] == 1
    fallback = (
        css + " @media (prefers-reduced-transparency: reduce) { .bar { backdrop-filter: none; } }"
    )
    assert measure_css(fallback)["translucency_without_fallback"] == 0


def test_ratchet_flags_glass_on_reading_surfaces() -> None:
    css = ".transcript-turn { background: var(--chirpui-glass-bg); } .rail { background: var(--chirpui-glass-bg); }"
    assert measure_css(css)["glass_on_reading"] == 1


def test_ratchet_fails_on_rise_and_on_new_dirty_files() -> None:
    regressions, _ = compare({"a.css": {"raw_color": 3}}, {"a.css": {"raw_color": 2}})
    assert regressions
    regressions, _ = compare({"new.css": {"raw_color": 1}}, {})
    assert regressions
    regressions, improvements = compare({"a.css": {"raw_color": 1}}, {"a.css": {"raw_color": 2}})
    assert not regressions
    assert improvements


def test_ratchet_update_refuses_to_raise(tmp_path: Path) -> None:
    css = tmp_path / "x.css"
    css.write_text(".a { color: #000; }", encoding="utf-8")
    baseline = tmp_path / "baseline.json"
    baseline.write_text(json.dumps({"files": {}}), encoding="utf-8")
    args = ["--baseline", str(baseline), "--root", str(tmp_path), str(css)]
    assert main([*args, "--update"]) == 1
    assert main([*args, "--update", "--allow-raise"]) == 0
    assert main(args) == 0
