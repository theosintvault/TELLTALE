from pathlib import Path


def test_global_stylesheet_has_balanced_blocks():
    css = Path("app/globals.css").read_text(encoding="utf-8")
    assert css.strip()
    assert css.count("{") == css.count("}")
