"""Generate the Opal theme pack and token JSON from chirp_ui.design_language.

python scripts/build_opal_theme.py          # write
python scripts/build_opal_theme.py --check  # fail if stale
"""

from __future__ import annotations

import sys
from pathlib import Path

from chirp_ui.design_language import render_opal_theme, render_opal_tokens_json

THEMES = Path(__file__).resolve().parents[1] / "src/chirp_ui/templates/themes"
OUTPUTS = {
    THEMES / "opal.css": render_opal_theme,
    THEMES / "opal.tokens.json": render_opal_tokens_json,
}


def main(argv: list[str]) -> int:
    check = "--check" in argv
    stale = []
    for path, render in OUTPUTS.items():
        text = render()
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.name)
        else:
            path.write_text(text, encoding="utf-8")
    if stale:
        print("Stale Opal outputs, run scripts/build_opal_theme.py: " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
