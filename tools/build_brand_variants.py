#!/usr/bin/env python3
"""Build offline LIMEN SVG variants from the canonical role-tagged mark."""

from pathlib import Path
import argparse
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "app/assets/limen-impossible-threshold.svg"
OUTPUTS = {
    "mono-light": ROOT / "app/assets/limen-impossible-threshold--mono-light.svg",
    "mono-dark": ROOT / "app/assets/limen-impossible-threshold--mono-dark.svg",
    "utility": ROOT / "app/assets/limen-impossible-threshold--utility.svg",
    "two-tone": ROOT / "app/assets/limen-impossible-threshold--two-tone.svg",
}
PALETTE = {
    "charcoal": "#0F1A1A",
    "stone": "#E6E5DF",
    "drift": "#C9CEC7",
    "sage": "#94B0A4",
    "depth": "#5B7A70",
    "mint": "#D3E2D8",
    "void-light": "#172321",
}
ROLE_COLORS = {
    "frame": "stone", "void": "charcoal", "wall": "sage",
    "wall-highlight": "mint", "well": "charcoal", "inner-shadow": "depth",
    "doorway": "mint", "doorway-shade": "stone", "steps": "charcoal",
    "floor-highlight": "mint",
}
INK = {"mono-light": PALETTE["stone"], "mono-dark": PALETTE["charcoal"], "utility": PALETTE["depth"]}
TWO_TONE = {
    "charcoal": "#0F1A1A", "stone": "#E6E5DF", "drift": "#E6E5DF",
    "sage": "#E6E5DF", "depth": "#0F1A1A", "mint": "#E6E5DF",
    "void-light": "#0F1A1A",
}
TRANSPARENT_ROLES = {"ground", "void", "well"}
SVG = "{http://www.w3.org/2000/svg}"


def serialize(root):
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def variant(name):
    root = ET.parse(SOURCE).getroot()
    mono = name in INK
    ink = INK.get(name)
    for node in root.iter():
        role = node.get("data-paint-role")
        if node.tag == SVG + "stop":
            stop_role = node.get("data-paint-role")
            color = ink if mono else TWO_TONE[stop_role] if name == "two-tone" else PALETTE[stop_role]
            node.set("stop-color", color)
        elif role in TRANSPARENT_ROLES and mono and "fill" in node.attrib:
            node.set("fill", "none")
            node.attrib.pop("fill-opacity", None)
        elif role and "fill" in node.attrib and not node.get("fill", "").startswith("url("):
            color = ink if mono else TWO_TONE[ROLE_COLORS[role]] if name == "two-tone" else PALETTE[ROLE_COLORS[role]]
            node.set("fill", color)
    return serialize(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated variants are stale or missing")
    args = parser.parse_args()
    stale = False
    try:
        for name, path in OUTPUTS.items():
            expected = variant(name)
            if args.check:
                if not path.is_file() or path.read_bytes() != expected:
                    print(f"stale or missing: {path.relative_to(ROOT)}", file=sys.stderr)
                    stale = True
            else:
                path.write_bytes(expected)
    except (ET.ParseError, OSError, KeyError) as error:
        print(f"cannot build LIMEN variants: {error}", file=sys.stderr)
        return 1
    if stale:
        return 1
    print("LIMEN variants are current" if args.check else f"Built {len(OUTPUTS)} LIMEN variants")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
