#!/usr/bin/env python3
"""Apply the unofficial Vietnamese localization to a BananaV checkout.

Usage: python3 apply_viet_hoa.py <path-to-BananaV-checkout>
Copies vi.rs (beside this script) into the i18n catalogs and makes the
smallest edits needed: register the language, load system fonts for it
from the first frame, and default a fresh install to Vietnamese.
"""
import shutil
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()


def edit(rel: str, pairs: list[tuple[str, str]]) -> None:
    path = root / rel
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if new in text:
            continue
        if old not in text:
            raise SystemExit(f"pattern not found in {rel}: {old!r}")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    print(f"edited {rel}")


shutil.copyfile(here / "vi.rs", root / "crates/ui-egui/src/i18n/vi.rs")
print("copied vi.rs")

edit(
    "crates/ui-egui/src/i18n/mod.rs",
    [
        ("mod uk;\n", "mod uk;\nmod vi;\n"),
        ("    Arabic => ar::LOCALE,\n", "    Arabic => ar::LOCALE,\n    Vietnamese => vi::LOCALE,\n"),
    ],
)

edit(
    "crates/ui-egui/src/interface_fonts.rs",
    [
        (
            "            | Language::Thai\n            | Language::Arabic\n",
            "            | Language::Thai\n            | Language::Arabic\n            | Language::Vietnamese\n",
        ),
        (
            "        assert!(needs_them(Language::Thai));\n",
            "        assert!(needs_them(Language::Thai));\n        assert!(needs_them(Language::Vietnamese));\n",
        ),
    ],
)

edit(
    "crates/ui-egui/src/settings.rs",
    [
        (
            "fn first_time() -> bool {\n    true\n}\n",
            "fn first_time() -> bool {\n    true\n}\n\n"
            "/// This build's default interface language (the unofficial\n"
            "/// Vietnamese localization); English stays in Preferences.\n"
            "fn vietnamese() -> crate::i18n::Language {\n"
            "    crate::i18n::Language::Vietnamese\n"
            "}\n",
        ),
        (
            "    /// Interface language (English unless the user picked another).\n"
            "    #[serde(default)]\n"
            "    pub language: crate::i18n::Language,\n",
            "    /// Interface language (Vietnamese in this build unless the\n"
            "    /// user picked another).\n"
            "    #[serde(default = \"vietnamese\")]\n"
            "    pub language: crate::i18n::Language,\n",
        ),
        (
            "        let mut s = kept.unwrap_or_else(|| UiSettings {\n"
            "            show_welcome: true,\n"
            "            ..UiSettings::default()\n"
            "        });\n",
            "        let mut s = kept.unwrap_or_else(|| UiSettings {\n"
            "            show_welcome: true,\n"
            "            language: vietnamese(),\n"
            "            ..UiSettings::default()\n"
            "        });\n",
        ),
    ],
)
print("done")
