#!/usr/bin/env python3
"""Validate an Elementor V4 design-system blueprint JSON (and optional _elementor_data tree).

Zero external dependencies (Python 3 stdlib only).

Checks performed:
  1. Required semantic variables (colors, fonts, sizes) exist.
  2. WCAG contrast ratio validation for every defined contrast pair.
  3. Global class naming hygiene (kebab-case / BEM, no duplicates, <= 1000 cap warning).
  4. Default styles sanity (no missing div/p/h1/img/a/button basics).
  5. Optional Elementor page JSON tree check: unique 7-8 char hex IDs, H1 count,
     alt text on e-image widgets, shallow nesting warning.

Usage:
  python3 validate_elementor_plan.py design-system.json
  python3 validate_elementor_plan.py design-system.json --page page-export.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


HEX_COLOR_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
CLASS_NAME_RE = re.compile(r"^[a-z][a-z0-9]*(?:[-_]{1,2}[a-z0-9]+)*$")
ELEMENT_ID_RE = re.compile(r"^[0-9a-fA-F]{7,8}$")

REQUIRED_COLOR_TOKENS = [
    "color-primary",
    "color-bg",
    "color-surface",
    "color-text",
    "color-text-muted",
    "color-border",
]
REQUIRED_FONT_TOKENS = ["font-display", "font-body"]
REQUIRED_DEFAULT_TAGS = ["div", "p", "h1", "h2", "a", "img", "button"]


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    v = value.lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(c1: str, c2: str) -> float:
    l1 = relative_luminance(hex_to_rgb(c1))
    l2 = relative_luminance(hex_to_rgb(c2))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def validate_design_system(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    variables = data.get("variables", {})
    colors = variables.get("colors", {})
    fonts = variables.get("fonts", {})
    sizes = variables.get("sizes", {})

    if not isinstance(colors, dict) or not colors:
        errors.append("Missing or empty 'variables.colors'.")
        colors = {}
    if not isinstance(fonts, dict) or not fonts:
        errors.append("Missing or empty 'variables.fonts'.")
        fonts = {}
    if not isinstance(sizes, dict) or not sizes:
        warnings.append("No 'variables.sizes' defined (recommended for consistent spacing/radii).")

    for tok in REQUIRED_COLOR_TOKENS:
        if tok not in colors:
            errors.append(f"Missing required color token: '{tok}'.")
    for tok in REQUIRED_FONT_TOKENS:
        if tok not in fonts:
            errors.append(f"Missing required font token: '{tok}'.")

    for name, val in colors.items():
        if not isinstance(val, str) or not HEX_COLOR_RE.match(val):
            errors.append(f"Color token '{name}' has invalid hex value: {val!r}.")

    # Contrast verification
    for pair in data.get("contrast_pairs", []):
        fg_key = pair.get("fg")
        bg_key = pair.get("bg")
        min_ratio = float(pair.get("min_ratio", 4.5))
        label = pair.get("label", f"{fg_key} on {bg_key}")
        fg = colors.get(fg_key, fg_key)
        bg = colors.get(bg_key, bg_key)
        if not (isinstance(fg, str) and HEX_COLOR_RE.match(fg) and isinstance(bg, str) and HEX_COLOR_RE.match(bg)):
            warnings.append(f"Skipped contrast check '{label}': unresolved hex values ({fg!r}, {bg!r}).")
            continue
        ratio = contrast_ratio(fg, bg)
        if ratio < min_ratio:
            errors.append(
                f"WCAG FAIL [{label}]: {fg} on {bg} = {ratio:.2f}:1 (required >= {min_ratio:.1f}:1)."
            )

    # Default styles check
    defaults = data.get("default_styles", {})
    if not isinstance(defaults, dict):
        errors.append("'default_styles' must be an object.")
    else:
        for tag in REQUIRED_DEFAULT_TAGS:
            if tag not in defaults:
                warnings.append(f"Default style missing recommended HTML tag: <{tag}>.")

    # Class naming & count check
    classes = data.get("global_classes_order", [])
    if not isinstance(classes, list):
        errors.append("'global_classes_order' must be an array.")
    else:
        if len(classes) > 1000:
            errors.append(f"Global classes count ({len(classes)}) exceeds Elementor hard cap of 1000.")
        elif len(classes) > 150:
            warnings.append(f"Global classes count ({len(classes)}) is high; target 40-120 cohesive classes.")
        seen: set[str] = set()
        for cls in classes:
            if cls in seen:
                errors.append(f"Duplicate class name in 'global_classes_order': '{cls}'.")
            seen.add(cls)
            if not isinstance(cls, str) or not CLASS_NAME_RE.match(cls):
                warnings.append(f"Class name '{cls}' does not follow kebab-case / BEM convention.")

        # Elementor V4 cascade check: modifiers (foo--bar) must appear BEFORE base (foo)
        pos_map = {cls: idx for idx, cls in enumerate(classes) if isinstance(cls, str)}
        for cls, idx in pos_map.items():
            if "--" in cls:
                base = cls.split("--", 1)[0]
                if base in pos_map and idx > pos_map[base]:
                    errors.append(
                        f"Class order bug: modifier '{cls}' (index {idx}) appears AFTER base '{base}' "
                        f"(index {pos_map[base]}). In Elementor V4, earlier classes override later ones."
                    )

    # Raw hex leak check inside default_styles
    if isinstance(defaults, dict):
        for tag, props in defaults.items():
            if isinstance(props, dict):
                for prop_name, prop_val in props.items():
                    if isinstance(prop_val, str) and re.search(r"#[0-9a-fA-F]{3,6}\b", prop_val):
                        warnings.append(
                            f"Raw hex in default_styles.{tag}.{prop_name} ({prop_val!r}); use var(--color-*) token."
                        )

    return errors, warnings


def walk_elements(nodes: list[dict[str, Any]], depth: int = 1):
    for node in nodes:
        if isinstance(node, dict):
            yield node, depth
            children = node.get("elements", [])
            if isinstance(children, list) and children:
                yield from walk_elements(children, depth + 1)


def extract_prop_value(prop: Any) -> Any:
    if isinstance(prop, dict) and "$$type" in prop and "value" in prop:
        return prop["value"]
    return prop


def validate_page_tree(page_data: Any) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if isinstance(page_data, dict):
        nodes = page_data.get("content", [])
    elif isinstance(page_data, list):
        nodes = page_data
    else:
        return ["Page JSON must be an object with 'content' array or a raw elements array."], []

    seen_ids: set[str] = set()
    h1_count = 0
    heading_levels: list[int] = []
    dead_links = 0
    max_depth = 0
    atomic_count = 0
    classic_count = 0

    for node, depth in walk_elements(nodes):
        max_depth = max(max_depth, depth)
        nid = node.get("id")
        if not nid or not isinstance(nid, str):
            errors.append("Found element without a string 'id'.")
        else:
            if nid in seen_ids:
                errors.append(f"Duplicate Elementor element id: '{nid}'.")
            seen_ids.add(nid)
            if not ELEMENT_ID_RE.match(nid):
                warnings.append(f"Element id '{nid}' is not 7-8 hex chars (Elementor convention).")

        el_type = node.get("elType", "")
        w_type = node.get("widgetType", "")
        settings = node.get("settings", {})
        if not isinstance(settings, dict):
            settings = {}

        if el_type.startswith("e-") or w_type.startswith("e-"):
            atomic_count += 1
        elif el_type or w_type:
            classic_count += 1

        if w_type == "e-heading":
            tag = str(extract_prop_value(settings.get("tag", ""))).lower()
            if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                heading_levels.append(int(tag[1]))
            if tag == "h1":
                h1_count += 1
        elif w_type == "heading":
            hsize = str(settings.get("header_size", "")).lower()
            if hsize in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                heading_levels.append(int(hsize[1]))
            if hsize == "h1":
                h1_count += 1

        if w_type == "e-button":
            link_val = extract_prop_value(settings.get("link", {}))
            if isinstance(link_val, dict):
                dest = extract_prop_value(link_val.get("destination", link_val.get("url", "")))
                if isinstance(dest, str) and dest.strip() == "#":
                    dead_links += 1

        if w_type == "e-image":
            alt = settings.get("alt")
            if alt is None:
                warnings.append(f"e-image '{nid}' has no 'alt' attribute defined (set descriptive alt or '').")

    if h1_count == 0:
        warnings.append("Page contains 0 H1 headings (SEO requires exactly 1 H1 per page).")
    elif h1_count > 1:
        warnings.append(f"Page contains {h1_count} H1 headings (recommended: exactly 1 H1 per page).")

    for prev_lvl, next_lvl in zip(heading_levels, heading_levels[1:]):
        if next_lvl > prev_lvl + 1:
            warnings.append(f"Heading level jump detected: H{prev_lvl} -> H{next_lvl} (avoid skipping levels).")
            break

    if dead_links:
        warnings.append(f"Found {dead_links} e-button link(s) pointing to '#' (wire real URLs before launch).")

    if max_depth > 7:
        warnings.append(f"Deep container nesting detected (max depth={max_depth}); keep <= 6 for lean DOM.")

    if atomic_count and classic_count:
        warnings.append(
            f"Mixed tree detected ({atomic_count} V4 atomic, {classic_count} V3 classic). "
            "Ensure V4 variables are synced to V3 Global Colors/Fonts."
        )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Elementor V4 design system & optional page JSON.")
    parser.add_argument("design_system", help="Path to design-system-blueprint.json")
    parser.add_argument("--page", help="Optional path to Elementor page JSON export", default=None)
    args = parser.parse_args()

    ds_path = Path(args.design_system)
    if not ds_path.is_file():
        print(f"ERROR: Design system file not found: {ds_path}", file=sys.stderr)
        return 2

    with ds_path.open("r", encoding="utf-8") as f:
        ds_data = json.load(f)

    ds_errors, ds_warnings = validate_design_system(ds_data)
    all_errors = list(ds_errors)
    all_warnings = list(ds_warnings)

    print(f"=== Design System Check: {ds_path.name} ===")
    for e in ds_errors:
        print(f"  [ERROR] {e}")
    for w in ds_warnings:
        print(f"  [WARN]  {w}")
    if not ds_errors and not ds_warnings:
        print("  [PASS]  All tokens, WCAG contrast pairs, defaults, and class names look clean!")

    if args.page:
        page_path = Path(args.page)
        if not page_path.is_file():
            print(f"ERROR: Page JSON file not found: {page_path}", file=sys.stderr)
            return 2
        with page_path.open("r", encoding="utf-8") as f:
            page_data = json.load(f)
        p_errors, p_warnings = validate_page_tree(page_data)
        all_errors.extend(p_errors)
        all_warnings.extend(p_warnings)
        print(f"\n=== Page Tree Check: {page_path.name} ===")
        for e in p_errors:
            print(f"  [ERROR] {e}")
        for w in p_warnings:
            print(f"  [WARN]  {w}")
        if not p_errors and not p_warnings:
            print("  [PASS]  IDs, H1 count, nesting depth, and image alt fields look clean!")

    print(f"\nSummary: {len(all_errors)} error(s), {len(all_warnings)} warning(s).")
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
