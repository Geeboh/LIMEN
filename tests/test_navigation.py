"""Keep Reception's static navigation usable with and without a browser."""
import functools
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
PAGES = (
    "index.html", "research.html", "experiments.html", "archives.html",
    "induction.html", "calibration.html", "activity.html", "brand-standards.html",
    "experiments/visual-lab.html",
)


class NavigationTests(unittest.TestCase):
    def test_static_headers_match_reception(self):
        subprocess.run([sys.executable, str(ROOT / "tools/sync_navigation.py"), "--check"], check=True)
        for name in PAGES:
            with self.subTest(page=name):
                page = APP / name
                html = page.read_text(encoding="utf-8")
                prefix = "../" if page.parent != APP else ""
                self.assertIn(f'href="{prefix}assets/identity.css"', html)
                self.assertEqual(html.count('<header class="facility-header">'), 1)
                self.assertEqual(html.count('<nav aria-label="Facility navigation">'), 1)
                header = html.split("</header>", 1)[0]
                home = "#reception" if name == "index.html" else prefix + "index.html"
                self.assertIn(f'class="brand" href="{home}"', header)
                self.assertIn("LIMEN<small>DEPARTMENT OF PERCEPTUAL DISCREPANCIES</small>", header)
                nav = header.split('<nav aria-label="Facility navigation">')[1]
                observations = "#observations" if name == "index.html" else "index.html#observations"
                links = [
                    ("research.html", "Research"), ("experiments.html", "Experiments"),
                    ("archives.html", "Archives"), (observations, "Observations"),
                    ("induction.html", "Visitor Guide"), ("calibration.html", "Calibration"),
                    ("activity.html", "Activity Board"),
                ]
                self.assertEqual(re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', nav),
                                 [(prefix + url, label) for url, label in links])
                current = [url for url, _ in links if name == url]
                self.assertEqual(re.findall(r'href="([^"]+)" aria-current="page"', nav), current)
        index = (APP / "index.html").read_text(encoding="utf-8")
        for anchor in ("observations", "reception"):
            self.assertIn(f'id="{anchor}"', index)

    def test_visitor_guide_banner(self):
        html = (APP / "induction.html").read_text(encoding="utf-8")
        self.assertIn('<section class="department-hero" data-department="induction"', html)
        hero = html.split('<main id="main-content">')[1].split("</section>")[0]
        self.assertIn('src="assets/limen-induction.webp"', hero)
        self.assertTrue((APP / "assets/limen-induction.webp").is_file())
        self.assertRegex(hero, r'<img [^>]*alt="[^"]+"')
        for expected in ('loading="eager"', 'fetchpriority="high"', 'class="department-hero__scrim"',
                         'id="page-title">A safe first look', 'class="lede"', "plays no sound"):
            self.assertIn(expected, hero)

    def test_responsive_headers_in_chrome(self):
        # Optional on offline development machines. No downloads or browser driver.
        if sys.platform.startswith("linux") and os.geteuid() == 0:
            self.skipTest("Run Chrome as a non-root user with its sandbox enabled")
        chrome = shutil.which("google-chrome") or shutil.which("chromium")
        if not chrome or subprocess.run([chrome, "--version"], capture_output=True).returncode:
            self.skipTest("Chrome or Chromium is unavailable")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            public = root / "public"
            site = public / "LIMEN"
            for path in PAGES:
                (site / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(APP / path, site / path)
            (site / "assets").mkdir()
            for asset in (APP / "assets").iterdir():
                if asset.suffix in {".css", ".js", ".webp", ".svg"} and asset.name != "activity-feed.js":
                    shutil.copyfile(asset, site / "assets" / asset.name)
            kernel = "experiments/apparatus-kernel.js"
            shutil.copyfile(APP / kernel, site / kernel)
            test = Path(__file__).with_name("navigation.html").read_text(encoding="utf-8")
            frames = "".join(f'<iframe src="/LIMEN/{path}"></iframe>' for path in PAGES)
            (public / "test.html").write_text(test.replace("<!-- pages -->", frames), encoding="utf-8")
            handler = functools.partial(QuietHandler, directory=public)
            with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
                thread = threading.Thread(target=server.serve_forever)
                thread.start()
                try:
                    url = f"http://127.0.0.1:{server.server_port}/test.html"
                    result = subprocess.run(
                        [chrome, "--headless", "--hide-scrollbars", "--disable-background-networking",
                         f"--user-data-dir={root / 'profile'}", "--dump-dom", url],
                        timeout=60, capture_output=True, text=True, check=True,
                    )
                finally:
                    server.shutdown()
                    thread.join()
            output = re.search(r"<output>(.*?)</output>", result.stdout, re.S)
            self.assertIsNotNone(output, result.stdout[:1000])
            self.assertEqual(output[1], f"PASS {len(PAGES)} pages", output[1])


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass
