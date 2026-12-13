"""Manifest round-trip and contract tests (Sprint 7).

The manifest is the agent-groundable artifact: AI coding agents read it to
cite real chirp-ui classes/tokens/slots. Drift between the registry and the
manifest makes agents hallucinate. These tests pin the contract:

* ``build_manifest()`` is deterministic (byte-identical across calls).
* Every ``COMPONENTS`` entry and every ``TOKEN_CATALOG`` entry appears.
* Every ``descriptor.emits`` class appears in the manifest.
* Output serializes to valid JSON.

See ``docs/plans/PLAN-css-scope-and-layer.md § Sprint 7``.
"""

import json
import re
import subprocess
import sys

from chirp_ui.components import (
    _AUTO_EXTRAS,
    _AUTO_TRIMS,
    COMPONENT_AUTHORING_LEVELS,
    COMPONENT_MATURITY_LEVELS,
    COMPONENT_ROLES,
    COMPONENTS,
    RUNTIME_REQUIREMENTS,
)
from chirp_ui.manifest import (
    SCHEMA,
    _literal_attribute_names,
    _macro_source,
    _resolve_macro,
    build_manifest,
    to_json,
)
from chirp_ui.theme_packs import THEME_PACKS
from chirp_ui.tokens import TOKEN_CATALOG

TOKEN_CATEGORIES = {
    "color",
    "spacing",
    "typography",
    "radius",
    "elevation",
    "motion",
    "layout",
    "component",
}

NON_COLOR_TOKEN_HINTS = (
    "aspect-ratio",
    "block-size",
    "font-family",
    "font-size",
    "gap",
    "height",
    "icon-size",
    "letter-spacing",
    "line-height",
    "max-width",
    "min-height",
    "padding",
    "radius",
    "size",
    "transition",
    "width",
    "-bp-",
)


def test_manifest_is_deterministic() -> None:
    first = to_json(build_manifest())
    second = to_json(build_manifest())
    assert first == second, "build_manifest must be byte-for-byte deterministic"


def test_manifest_schema_and_version_present() -> None:
    m = build_manifest()
    assert m["schema"] == SCHEMA
    assert isinstance(m["version"], str)
    assert m["version"]


def test_layout_affinity_manifest_projection_waits_for_schema_bump() -> None:
    """Layout affinity is proven in HTML/CSS, but not yet manifest@5 schema."""
    assert SCHEMA == "chirpui-manifest@5"

    forbidden_keys = {"layout_affinity", "layout_resolver", "layout_parts"}
    offenders = {
        name: sorted(forbidden_keys & set(entry))
        for name, entry in build_manifest()["components"].items()
        if forbidden_keys & set(entry)
    }

    assert not offenders, "layout affinity keys require a manifest schema bump: " + ", ".join(
        f"{name}={keys}" for name, keys in offenders.items()
    )


def test_manifest_covers_every_component() -> None:
    m = build_manifest()
    assert set(m["components"]) == set(COMPONENTS)
    for name, desc in COMPONENTS.items():
        entry = m["components"][name]
        assert entry["block"] == desc.block
        assert entry["template"] == desc.template
        assert entry["category"] == desc.category
        assert entry["maturity"] == desc.resolved_maturity
        assert entry["role"] == desc.resolved_role
        assert entry["authoring"] == desc.resolved_authoring
        assert set(entry["requires"]) >= set(desc.requires)
        assert set(entry["requires"]) <= set(RUNTIME_REQUIREMENTS)
        # Lists are sorted in the manifest for stability.
        assert entry["emits"] == sorted(desc.emits)
        assert entry["elements"] == sorted(desc.elements)
        assert entry["variants"] == sorted(desc.variants)
        assert entry["appearances"] == sorted(desc.appearances)
        assert entry["tones"] == sorted(desc.tones)
        assert entry["sizes"] == sorted(desc.sizes)
        assert entry["modifiers"] == sorted(desc.modifiers)
        assert entry["composes"] == sorted(desc.composes)
        assert entry["slot_forwards"] == [
            {"slot": f.slot, "target": f.target, "target_slot": f.target_slot}
            for f in sorted(desc.slot_forwards, key=lambda f: (f.slot, f.target, f.target_slot))
        ]
        # Sprint 2 widened ``slots`` to the union of descriptor + AST-extracted
        # slots. The manifest must always be a superset of the descriptor;
        # parity is enforced separately by ``tests/test_slot_parity.py``.
        assert set(entry["slots"]) >= set(desc.slots)
        assert entry["tokens"] == sorted(desc.tokens)
        assert entry["extra_emits"] == sorted(desc.extra_emits)
        assert entry["trim_emits"] == sorted(desc.trim_emits)


def test_shared_tones_do_not_include_error() -> None:
    """The shared appearance/tone pilot uses danger, not error, as public tone."""
    m = build_manifest()
    offenders = sorted(
        name for name, entry in m["components"].items() if "error" in entry.get("tones", ())
    )
    assert not offenders, "component tones must not include shared `error`: " + ", ".join(offenders)


def test_manifest_covers_every_token() -> None:
    m = build_manifest()
    assert set(m["tokens"]) == set(TOKEN_CATALOG)
    for name, t in TOKEN_CATALOG.items():
        assert m["tokens"][name] == {"category": t.category, "scope": t.scope}


def test_manifest_projects_theme_packs() -> None:
    m = build_manifest()

    assert m["theme_packs"] == [pack.as_mapping() for pack in THEME_PACKS]
    assert [pack["name"] for pack in m["theme_packs"]] == ["atlas", "ember", "opal", "sage"]
    assert all(pack["modes"] == ["light", "dark", "system"] for pack in m["theme_packs"])


def test_token_categories_are_known_and_semantic() -> None:
    invalid_categories = sorted(
        {token.category for token in TOKEN_CATALOG.values()} - TOKEN_CATEGORIES
    )
    assert not invalid_categories, "unknown token categories: " + ", ".join(invalid_categories)

    suspicious_color_tokens = sorted(
        name
        for name, token in TOKEN_CATALOG.items()
        if token.category == "color" and any(hint in name for hint in NON_COLOR_TOKEN_HINTS)
    )
    assert not suspicious_color_tokens, (
        "dimension, motion, layout, or typography tokens categorized as color: "
        + ", ".join(suspicious_color_tokens[:20])
    )


def test_manifest_stats_match_counts() -> None:
    m = build_manifest()
    assert m["stats"]["total_components"] == len(COMPONENTS)
    assert m["stats"]["total_tokens"] == len(TOKEN_CATALOG)
    assert m["stats"]["total_theme_packs"] == len(THEME_PACKS)
    assert sum(m["stats"]["component_maturity"].values()) == len(COMPONENTS)
    assert sum(m["stats"]["component_roles"].values()) == len(COMPONENTS)
    assert sum(m["stats"]["component_authoring"].values()) == len(COMPONENTS)
    assert set(m["stats"]["component_maturity"]) <= set(COMPONENT_MATURITY_LEVELS)
    assert set(m["stats"]["component_roles"]) <= set(COMPONENT_ROLES)
    assert set(m["stats"]["component_authoring"]) <= set(COMPONENT_AUTHORING_LEVELS)
    assert set(m["stats"]["component_requirements"]) <= set(RUNTIME_REQUIREMENTS)


def test_maturity_taxonomy_is_explicit_for_templated_components() -> None:
    """Rendered component descriptors must not rely on fallback maturity."""
    assert COMPONENT_MATURITY_LEVELS == ("stable", "experimental", "legacy", "internal")
    missing = sorted(
        name for name, desc in COMPONENTS.items() if desc.template and not desc.maturity
    )
    assert not missing, "templated components missing explicit maturity: " + ", ".join(missing)


def test_registry_has_no_auto_category_descriptors() -> None:
    """CSS-only classes must be intentionally classified, not left as auto debt."""
    auto = sorted(name for name, desc in COMPONENTS.items() if desc.category == "auto")
    assert not auto, "descriptors still using category='auto': " + ", ".join(auto)


def test_blessed_composition_primitives_stay_stable() -> None:
    """Core composition primitives are the vocabulary agents should prefer."""
    blessed = {
        "actions",
        "block",
        "cluster",
        "container",
        "flow",
        "frame",
        "grid",
        "layer",
        "prose",
        "stack",
    }
    for name in sorted(blessed):
        desc = COMPONENTS[name]
        assert desc.resolved_role == "primitive"
        assert desc.resolved_maturity == "stable"
        assert desc.resolved_authoring == "preferred"
        assert desc.category in {"layout", "typography"}


def test_utility_like_legacy_primitive_set_does_not_grow_silently() -> None:
    """Compatibility helpers are allowed, but should not become a new vocabulary."""
    expected_legacy_primitives = {
        "clamp-2",
        "clamp-3",
        "display",
        "focus-ring",
        "font-2xl",
        "font-base",
        "font-lg",
        "font-medium",
        "font-mono",
        "font-sm",
        "font-xl",
        "font-xs",
        "list-reset",
        "mb-md",
        "measure-lg",
        "measure-md",
        "measure-sm",
        "min-w-0",
        "mt-md",
        "mt-sm",
        "placeholder-inline",
        "prose-lg",
        "prose-sm",
        "scroll-x",
        "text-muted",
        "truncate",
        "ui-base",
        "ui-bold",
        "ui-label",
        "ui-lg",
        "ui-medium",
        "ui-meta",
        "ui-normal",
        "ui-semibold",
        "ui-sm",
        "ui-title",
        "ui-xl",
        "ui-xs",
        "visually-hidden",
    }
    actual = {
        name
        for name, desc in COMPONENTS.items()
        if desc.resolved_role == "primitive" and desc.resolved_maturity == "legacy"
    }
    assert actual == expected_legacy_primitives
    for name in sorted(expected_legacy_primitives):
        assert COMPONENTS[name].resolved_authoring == "compatibility"


def test_manifest_authoring_guidance_marks_only_blessed_primitives_preferred() -> None:
    """Agent-facing authoring hints should point to concepts, not helper strings."""
    expected_preferred = {
        "actions",
        "block",
        "cluster",
        "container",
        "flow",
        "frame",
        "grid",
        "layer",
        "prose",
        "stack",
    }
    m = build_manifest()
    actual_preferred = {
        name for name, entry in m["components"].items() if entry["authoring"] == "preferred"
    }
    assert actual_preferred == expected_preferred
    assert m["stats"]["component_authoring"]["preferred"] == len(expected_preferred)


def test_audit_visible_public_surface_dispositions_are_intentional() -> None:
    """Visual audit evidence should feed explicit pre-1.0 maturity decisions."""
    m = build_manifest()

    promoted_marketing = {
        "logo-cloud",
        "story-card",
        "cta-band",
    }
    for name in sorted(promoted_marketing):
        entry = m["components"][name]
        assert entry["maturity"] == "stable"
        assert entry["role"] == "pattern"
        assert entry["category"] == "marketing"
        assert entry["authoring"] == "available"

    promoted_ascii = {
        "ascii-7seg",
        "ascii-badge",
        "ascii-border",
        "ascii-breaker-panel",
        "ascii-card",
        "ascii-checkbox",
        "ascii-divider",
        "ascii-empty",
        "ascii-error",
        "ascii-fader",
        "ascii-indicator",
        "ascii-knob",
        "ascii-modal",
        "ascii-progress",
        "ascii-radio-group",
        "ascii-skeleton",
        "ascii-sparkline",
        "ascii-spinner",
        "ascii-switch",
        "ascii-tab",
        "ascii-stepper",
        "ascii-table",
        "ascii-tabs",
        "ascii-ticker",
        "ascii-tile-btn",
        "ascii-toggle",
        "ascii-vu",
        "split-flap",
    }
    for name in sorted(promoted_ascii):
        entry = m["components"][name]
        assert entry["maturity"] == "stable"
        assert entry["role"] == "component"
        assert entry["category"] == "ascii"
        assert entry["authoring"] == "available"


def test_manifest_registry_debt_scorecard_matches_registry() -> None:
    """Stats expose the registry/CSS reconciliation burn-down as numbers."""
    debt = build_manifest()["stats"]["registry_debt"]
    assert debt == {
        "auto_category_components": sum(
            1 for desc in COMPONENTS.values() if desc.category == "auto"
        ),
        "auto_extra_blocks": len(_AUTO_EXTRAS),
        "auto_extra_classes": sum(len(classes) for classes in _AUTO_EXTRAS.values()),
        "auto_trim_blocks": len(_AUTO_TRIMS),
        "auto_trim_classes": sum(len(classes) for classes in _AUTO_TRIMS.values()),
        "explicit_extra_blocks": sum(1 for desc in COMPONENTS.values() if desc.extra_emits),
        "explicit_extra_classes": sum(len(desc.extra_emits) for desc in COMPONENTS.values()),
        "explicit_trim_blocks": sum(1 for desc in COMPONENTS.values() if desc.trim_emits),
        "explicit_trim_classes": sum(len(desc.trim_emits) for desc in COMPONENTS.values()),
    }
    assert debt["auto_category_components"] == 0
    assert debt["auto_extra_classes"] == 0
    assert debt["auto_trim_classes"] == 0
    assert debt["explicit_extra_classes"] > 0
    assert debt["explicit_trim_classes"] > 0


def test_manifest_quality_scorecard_has_no_public_metadata_gaps() -> None:
    """Public templated components must be fully groundable for agent consumers."""
    m = build_manifest()
    quality = m["stats"]["manifest_quality"]
    public_templated = [
        name
        for name, entry in m["components"].items()
        if entry["template"] and entry["maturity"] != "internal"
    ]
    assert quality == {
        "public_templated_components": len(public_templated),
        "missing_macro": 0,
        "missing_maturity": 0,
        "missing_role": 0,
        "missing_description": 0,
        "missing_slot_metadata": 0,
    }


def test_public_templated_manifest_entries_have_quality_fields() -> None:
    """Quality gate with precise failure output when one component drifts."""
    m = build_manifest()
    missing: list[str] = []
    for name, entry in m["components"].items():
        if not entry["template"] or entry["maturity"] == "internal":
            continue
        missing.extend(
            f"{name}: {key}"
            for key in ("macro", "maturity", "role", "description")
            if not entry[key]
        )
        if not isinstance(entry["slots"], list):
            missing.append(f"{name}: slots")
        if not isinstance(entry["slots_extracted"], list):
            missing.append(f"{name}: slots_extracted")
    assert not missing, "public templated manifest entries missing quality fields: " + ", ".join(
        missing
    )


def test_dropdown_select_manifest_entry_documents_combobox_boundary() -> None:
    """The combobox-like dropdown macro should be agent-discoverable."""
    m = build_manifest()
    entry = m["components"]["dropdown-select"]

    assert entry["block"] == "dropdown"
    assert entry["template"] == "dropdown_menu.html"
    assert entry["macro"] == "dropdown_select"
    assert entry["maturity"] == "stable"
    assert entry["role"] == "component"
    assert "alpine" in entry["requires"]
    assert "select" in entry["modifiers"]
    assert {"trigger", "selected", "caret", "menu", "item"} <= set(entry["elements"])
    assert "chirpui-dropdown--select" in entry["emits"]
    assert "chirpui-dropdown__trigger--select" in entry["emits"]
    assert "chirpui-dropdown__item--select" in entry["emits"]
    assert "chirpui-dropdown__item--selected" in entry["emits"]


def test_combobox_manifest_entry_documents_typeahead_boundary() -> None:
    """The typeahead combobox macro should be agent-discoverable with form-field contract."""
    m = build_manifest()
    entry = m["components"]["combobox"]

    assert entry["block"] == "combobox"
    assert entry["template"] == "combobox.html"
    assert entry["macro"] == "combobox"
    assert entry["maturity"] == "experimental"
    assert entry["role"] == "component"
    assert entry["category"] == "form"
    assert "alpine" in entry["requires"]
    assert "multiple" in entry["modifiers"]
    assert {"input", "list", "option", "empty", "tokens", "token"} <= set(entry["elements"])
    assert "chirpui-combobox__option--active" in entry["emits"]
    assert "chirpui-combobox__option--disabled" in entry["emits"]
    assert "typeahead" in (entry.get("description") or "").casefold()
    assert "dropdown_select" in (entry.get("description") or "")


def test_layout_descriptor_burndown_stays_explicit() -> None:
    """PR-sized layout descriptor burn-down should not regress into auto extras."""
    migrated_blocks = {
        "app-shell",
        "band",
        "page-header",
        "section-header",
    }
    assert not (migrated_blocks & set(_AUTO_EXTRAS))

    explicit_classes = {
        "app-shell": {
            "chirpui-app-shell__main--fill",
            "chirpui-app-shell__sidebar--glass",
            "chirpui-app-shell__sidebar--muted",
            "chirpui-app-shell__topbar--glass",
            "chirpui-app-shell__topbar--gradient",
        },
        "band": {"chirpui-band--pattern-dots", "chirpui-band--pattern-grid"},
        "page_header": {
            "chirpui-page-header__actions",
            "chirpui-page-header__breadcrumbs",
            "chirpui-page-header__meta",
            "chirpui-page-header__top",
        },
        "section_header": {
            "chirpui-section-header__actions",
            "chirpui-section-header__icon",
            "chirpui-section-header__title-block",
            "chirpui-section-header__title-inline",
            "chirpui-section-header__top",
        },
    }
    for component_name, class_names in explicit_classes.items():
        assert class_names <= COMPONENTS[component_name].emits

    for component_name in (
        "page-fill",
        "search-header",
        "section-collapsible",
        "shell-action-form",
        "shell-section",
    ):
        assert COMPONENTS[component_name].category == "layout"

    m = build_manifest()
    assert m["components"]["search-header"]["macro"] == "search_header"
    assert m["components"]["section-collapsible"]["macro"] == "section_collapsible"


def test_slot_forward_metadata_is_structurally_valid() -> None:
    """Composite slot forwards point from real public slots to real child slots."""
    components = build_manifest()["components"]
    for name, entry in components.items():
        composes = set(entry["composes"])
        source_slots = set(entry["slots"])
        for forward in entry["slot_forwards"]:
            assert forward["slot"] in source_slots, f"{name}: source slot missing"
            assert forward["target"] in components, f"{name}: target component missing"
            assert forward["target"] in composes, f"{name}: target not listed in composes"
            target_slots = set(components[forward["target"]]["slots"])
            assert forward["target_slot"] in target_slots, f"{name}: target slot missing"


def test_composite_slot_forward_manifest_examples() -> None:
    components = build_manifest()["components"]

    assert components["document-header"]["composes"] == ["page_header"]
    assert components["document-header"]["slot_forwards"] == [
        {"slot": "actions", "target": "page_header", "target_slot": "actions"}
    ]

    workspace = components["workspace-shell"]
    assert workspace["composes"] == ["panel", "split-layout"]
    assert set(workspace["slots"]) >= {"", "toolbar", "sidebar", "inspector"}
    assert workspace["slots_yielded"] == ["", "inspector", "sidebar"]
    assert workspace["slot_forwards"] == [
        {"slot": "inspector", "target": "panel", "target_slot": ""},
        {"slot": "sidebar", "target": "panel", "target_slot": ""},
    ]

    assert components["empty-panel-state"]["slot_forwards"] == [
        {"slot": "", "target": "empty-state", "target_slot": ""},
        {"slot": "action", "target": "empty-state", "target_slot": "action"},
        {"slot": "actions", "target": "empty-state", "target_slot": "actions"},
    ]
    assert components["file-tree"]["slot_forwards"] == [
        {"slot": "actions", "target": "panel", "target_slot": "actions"},
        {"slot": "footer", "target": "panel", "target_slot": "footer"},
        {"slot": "header", "target": "nav-tree", "target_slot": "header"},
    ]


def test_manifest_runtime_requirements_include_known_alpine_macros() -> None:
    m = build_manifest()
    assert "alpine" in m["components"]["theme-toggle"]["requires"]
    assert "alpine" in m["components"]["dropdown__item"]["requires"]
    assert "alpine" in m["components"]["copy-btn"]["requires"]
    assert "alpine" in m["components"]["ripple-btn"]["requires"]
    assert "alpine" in m["components"]["split-panel"]["requires"]


def test_manifest_runtime_requirements_include_known_htmx_macros() -> None:
    m = build_manifest()
    assert "htmx" in m["components"]["btn"]["requires"]
    assert "htmx" in m["components"]["pagination"]["requires"]
    assert "htmx" in m["components"]["infinite-scroll"]["requires"]
    assert "htmx" in m["components"]["streaming_bubble"]["requires"]
    assert "htmx" in m["components"]["fragment-island"]["requires"]


def test_manifest_runtime_detection_uses_literal_attributes() -> None:
    htmx_macro = _resolve_macro(COMPONENTS["infinite-scroll"])
    alpine_macro = _resolve_macro(COMPONENTS["theme-toggle"])
    assert htmx_macro is not None
    assert alpine_macro is not None

    assert "hx-indicator" in _literal_attribute_names(htmx_macro)
    assert "x-data" in _literal_attribute_names(alpine_macro)


def test_manifest_runtime_requirements_cover_template_runtime_markers() -> None:
    """Alpine/HTMX marker drift should surface in the manifest."""
    alpine_pattern = re.compile(
        r"""(?<![\w-])(?:x-data|x-show|x-ref|x-cloak|x-transition|x-on:|x-bind:|:aria-[\w-]+|:class|:id|@(?:click|keydown|keyup|submit|input|change|focus|blur|mouseenter|mouseleave)[\w:.-]*)\b"""
    )
    htmx_pattern = re.compile(r"""\b(?:hx-[\w:-]+|sse-[\w:-]+|hx_[A-Za-z]\w*)\b""")
    manifest_components = build_manifest()["components"]
    missing: list[str] = []
    for name, desc in COMPONENTS.items():
        macro_info = _resolve_macro(desc)
        if macro_info is None:
            continue
        source = _macro_source(macro_info)
        requirements = set(manifest_components[name]["requires"])
        if alpine_pattern.search(source) and "alpine" not in requirements:
            missing.append(f"{name}: alpine")
        if htmx_pattern.search(source) and "htmx" not in requirements:
            missing.append(f"{name}: htmx")
    assert not missing, "runtime markers missing from manifest requirements: " + ", ".join(missing)


def test_manifest_serializes_to_valid_json() -> None:
    text = to_json(build_manifest())
    reloaded = json.loads(text)
    assert reloaded["schema"] == SCHEMA
    assert set(reloaded["components"]) == set(COMPONENTS)


def test_cli_emits_same_manifest() -> None:
    """`python -m chirp_ui.manifest --json` matches build_manifest()."""
    result = subprocess.run(
        [sys.executable, "-m", "chirp_ui.manifest", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    cli_manifest = json.loads(result.stdout)
    direct_manifest = build_manifest()
    # Compare parsed dicts (JSON-string compare would diff on trailing newline).
    assert cli_manifest == direct_manifest
