import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "app/assets"
FILES = [
    ASSETS / "limen-impossible-threshold.svg",
    ASSETS / "limen-impossible-threshold--mono-light.svg",
    ASSETS / "limen-impossible-threshold--mono-dark.svg",
    ASSETS / "limen-impossible-threshold--utility.svg",
    ASSETS / "limen-impossible-threshold--two-tone.svg",
]
PALETTE = {"#0F1A1A", "#172321", "#E6E5DF", "#C9CEC7", "#94B0A4", "#5B7A70", "#D3E2D8"}
GEOMETRY = {"d", "points", "x", "y", "width", "height", "cx", "cy", "r", "rx", "ry", "viewBox", "transform", "clip-path"}
URL_REF = re.compile(r"url\(#([^)]+)\)")


def parse(path):
    return ET.parse(path).getroot()


def geometry(root):
    return [
        (node.tag, tuple(sorted((key, value) for key, value in node.attrib.items() if key in GEOMETRY)))
        for node in root.iter()
        if any(key in node.attrib for key in GEOMETRY)
    ]


def colors(root):
    return {
        color.upper()
        for node in root.iter()
        for color in (node.get("fill"), node.get("stop-color"))
        if color and not color.startswith("url(") and color.lower() != "none"
    }

def opacity(root):
    return [(node.get("fill-opacity"), node.get("stop-opacity")) for node in root.iter() if node.get("fill-opacity") or node.get("stop-opacity")]


class BrandVariantTests(unittest.TestCase):
    def test_variants_keep_geometry_and_are_offline_safe(self):
        roots = [parse(path) for path in FILES]
        expected_geometry = geometry(roots[0])
        defined = {node.get("id") for node in roots[0].iter() if node.get("id")}
        self.assertEqual(len(expected_geometry), 22)
        self.assertEqual(colors(roots[0]), PALETTE)
        self.assertFalse(any(node.tag.endswith("rect") for node in roots[0].iter()))
        for path, root in zip(FILES, roots):
            with self.subTest(asset=path.name):
                self.assertEqual(geometry(root), expected_geometry)
                ids = {node.get("id") for node in root.iter() if node.get("id")}
                self.assertEqual(ids, defined)
                for node in root.iter():
                    self.assertNotIn("script", node.tag.lower())
                    self.assertIsNone(node.get("href"))
                    for reference in URL_REF.findall(" ".join(node.attrib.values())):
                        self.assertIn(reference, ids)
        for name, root, ink in (
            ("mono-light", roots[1], "#E6E5DF"),
            ("mono-dark", roots[2], "#0F1A1A"),
            ("utility", roots[3], "#5B7A70"),
        ):
            with self.subTest(variant=name):
                self.assertEqual(colors(root), {ink})
                for node in root.iter():
                    self.assertNotIn("url(http", node.get("fill", "").lower())
                    self.assertNotIn("url(http", node.get("stop-color", "").lower())
        self.assertEqual(colors(roots[4]), {"#0F1A1A", "#E6E5DF"})
        self.assertEqual(opacity(roots[0]), opacity(roots[4]))
        for root in roots[1:4]:
            self.assertTrue(all(node.get("fill") == "none" for node in root.iter() if node.get("data-paint-role") in {"ground", "void", "well"}))

if __name__ == "__main__":
    unittest.main()
