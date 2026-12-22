import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPARTMENTS = {
    "research": ("research.html", "assets/limen-research.webp"),
    "experiments": ("experiments.html", "assets/limen-experiments.webp"),
    "calibration": ("calibration.html", "assets/limen-calibration.webp"),
    "archives": ("archives.html", "assets/limen-archives.webp"),
}
RECEPTION_IMAGE_BLOB = "32f9864db4070ed01cad648744d171482b2fc89a"


def attribute(tag, name):
    match = re.search(rf'\b{name}="([^"]*)"', tag)
    return match.group(1) if match else None


class DepartmentPageTests(unittest.TestCase):
    def test_department_hero_and_reception_tile_share_local_images(self):
        reception = (ROOT / "app/index.html").read_text(encoding="utf-8")
        for department, (page_name, expected_src) in DEPARTMENTS.items():
            page = (ROOT / "app" / page_name).read_text(encoding="utf-8")
            hero = re.search(
                rf'<section class="department-hero" data-department="{department}"[^>]*>(.*?)</section>',
                page,
                re.S,
            )
            tile = re.search(
                rf'<article class="card department-card" data-department="{department}">(.*?)</article>',
                reception,
                re.S,
            )
            self.assertIsNotNone(hero, page_name)
            self.assertIsNotNone(tile, department)
            hero_img = re.search(r'<img\b[^>]*>', hero.group(1))
            tile_img = re.search(r'<img\b[^>]*>', tile.group(1))
            self.assertIsNotNone(hero_img, page_name)
            self.assertIsNotNone(tile_img, department)
            self.assertEqual(attribute(hero_img.group(), "src"), expected_src)
            self.assertEqual(attribute(tile_img.group(), "src"), expected_src)
            self.assertTrue((ROOT / "app" / expected_src).is_file(), expected_src)
            self.assertTrue(attribute(hero_img.group(), "alt"), page_name)
            self.assertEqual(attribute(hero_img.group(), "loading"), "eager")
            self.assertEqual(attribute(hero_img.group(), "fetchpriority"), "high")
            self.assertEqual(attribute(tile_img.group(), "alt"), "")
            self.assertEqual(attribute(tile_img.group(), "loading"), "lazy")
            self.assertEqual(attribute(tile_img.group(), "decoding"), "async")
            if page_name == "calibration.html":
                self.assertEqual(page.count("<script>"), 1)
                self.assertEqual(page.count("</script>"), 1)
            else:
                self.assertNotRegex(page, r"<script\b")

    def test_custodial_routes_preserve_notes_and_clear_exits(self):
        closet_path = ROOT / "app/custodial/closet.html"
        notes_path = ROOT / "app/custodial/shift-notes.html"
        closet = closet_path.read_text(encoding="utf-8")
        notes = notes_path.read_text(encoding="utf-8")
        self.assertTrue((closet_path.parent / "shift-notes.html").is_file())
        self.assertRegex(closet, r'<a href="shift-notes.html"[^>]*aria-label="[^"]*ajar custodial door[^"]*"')
        self.assertIn("Return to Reception", closet)
        self.assertEqual(len(re.findall(r"Shift note \d{3}", notes)), 8)
        first_note = notes.index("Shift note 008")
        self.assertLess(notes.index('href="closet.html">← BACK TO SERVICE CORRIDOR</a>'), first_note)
        self.assertLess(notes.index('href="../index.html#reception">← RETURN TO RECEPTION</a>'), first_note)
        self.assertIn('href="closet.html">Back through the service door', notes)
        self.assertIn('href="../index.html#reception">← RETURN TO RECEPTION', notes)
        self.assertIn("paper towels are finally arriving on Thursdays", notes)

    def test_department_tiles_are_full_card_links_with_accessible_states(self):
        reception = (ROOT / "app/index.html").read_text(encoding="utf-8")
        styles = (ROOT / "app/assets/reception.css").read_text(encoding="utf-8")
        for department, (page_name, expected_src) in DEPARTMENTS.items():
            tile = re.search(
                rf'<article class="card department-card" data-department="{department}">(.*?)</article>',
                reception,
                re.S,
            )
            self.assertIsNotNone(tile, department)
            link_label = {
                "research": "Research",
                "experiments": "Experiments",
                "calibration": "Calibration",
                "archives": "Archives",
            }[department]
            self.assertRegex(tile.group(1), rf'<a href="{re.escape(page_name)}">{re.escape(link_label)}</a>')
            self.assertIn(expected_src, tile.group(1))
        self.assertIn(".department-card > a { position: absolute; z-index: 3; inset: 0;", styles)
        self.assertIn("opacity: 0;", styles)
        self.assertIn(".department-card:hover > a", styles)
        self.assertIn(".department-card > a:focus-visible", styles)
        self.assertIn(".department-card > a:active", styles)
        self.assertIn("color: #fff;", styles)
        self.assertIn("background: transparent;", styles)
        self.assertIn("text-shadow: 0 2px 12px #000;", styles)
        self.assertIn("transition: none;", styles)

    def test_department_focus_and_portrait_landscape_focal_points(self):
        styles = (ROOT / "app/assets/scenes.css").read_text(encoding="utf-8")
        identity = (ROOT / "app/assets/identity.css").read_text(encoding="utf-8")
        self.assertIn("@view-transition {\n  navigation: auto;\n}", identity)
        self.assertLess(identity.index("@view-transition"), identity.index("@media (prefers-reduced-motion: no-preference)"))
        self.assertRegex(identity, r"(?s)@media \(prefers-reduced-motion: no-preference\).*?::view-transition-old\(root\).*?180ms.*?::view-transition-new\(root\).*?180ms")
        self.assertIn("@media (prefers-reduced-motion: reduce) {\n  ::view-transition-group(root), ::view-transition-old(root), ::view-transition-new(root) { animation: none !important; }\n}", identity)
        self.assertNotIn("@view-transition", styles)
        self.assertNotIn("::view-transition-old(root)", styles)
        reception_styles = (ROOT / "app/assets/reception.css").read_text(encoding="utf-8")
        self.assertIn(".department-card > a:focus-visible", reception_styles)
        self.assertIn("inset: 0", reception_styles)
        self.assertIn("prefers-reduced-motion: no-preference", reception_styles)
        self.assertIn("@media (max-width: 620px)", styles)
        self.assertIn("@media (max-width: 900px) and (orientation: landscape)", styles)
        for department in DEPARTMENTS:
            self.assertRegex(styles, rf'\.department-hero\[data-department="{department}"\].*--scene-position:')
            self.assertRegex(styles, rf'\.department-card\[data-department="{department}"\].*--tile-position:')

    def test_every_app_page_has_local_canonical_favicon(self):
        favicon_name = "limen-impossible-threshold.svg"
        for page_path in sorted((ROOT / "app").rglob("*.html")):
            with self.subTest(page=page_path.relative_to(ROOT)):
                page = page_path.read_text(encoding="utf-8")
                icons = re.findall(r'<link\b[^>]*rel="icon"[^>]*>', page)
                self.assertEqual(len(icons), 1)
                icon = icons[0]
                href = attribute(icon, "href")
                self.assertEqual(Path(href).name, favicon_name)
                self.assertEqual(attribute(icon, "type"), "image/svg+xml")
                self.assertTrue((page_path.parent / href).is_file(), href)

    def test_reception_artwork_git_blob_is_unchanged(self):
        for command in (
            ["git", "rev-parse", "HEAD:app/assets/limen-reception.webp"],
            ["git", "hash-object", "app/assets/limen-reception.webp"],
        ):
            blob = subprocess.check_output(command, cwd=ROOT, text=True).strip()
            self.assertEqual(blob, RECEPTION_IMAGE_BLOB, command[-1])

if __name__ == "__main__":
    unittest.main()
