import copy
import json
import runpy
import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
SOURCE = ROOT / "data/activity-board.json"
SCRIPT = ROOT / "tools/build_activity.py"
BUILDER = runpy.run_path(str(SCRIPT), run_name="activity_board_test")
BoardError = BUILDER["BoardError"]
class BoardParagraphCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paragraphs = {}
        self.ids = []
        self.fragments = []
        self.notice_id = None
        self.in_body = False
        self.in_paragraph = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        href = values.get("href", "")
        if href.startswith("#") and len(href) > 1:
            self.fragments.append(href[1:])
        if tag == "article" and "data-notice-id" in values:
            self.notice_id = values["data-notice-id"]
            self.paragraphs[self.notice_id] = []
        elif tag == "div" and self.notice_id and "entry__body" in values.get("class", "").split():
            self.in_body = True
        elif tag == "p" and self.in_body:
            self.parts = []
            self.in_paragraph = True

    def handle_data(self, data):
        if self.in_paragraph:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self.in_paragraph:
            self.paragraphs[self.notice_id].append("".join(self.parts))
            self.in_paragraph = False
        elif tag == "div" and self.in_body:
            self.in_body = False
        elif tag == "article":
            self.notice_id = None


class ScriptCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.scripts = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.current = {"attrs": dict(attrs), "body": ""}
            self.scripts.append(self.current)

    def handle_data(self, data):
        if self.current is not None:
            self.current["body"] += data

    def handle_endtag(self, tag):
        if tag == "script":
            self.current = None

class ActivityBoardTests(unittest.TestCase):
    def setUp(self):
        self.document = json.loads(SOURCE.read_text(encoding="utf-8"))
        self.manifest = BUILDER["load_manifest"]()
        self.template = (ROOT / "tools/activity-board-template.html").read_text(encoding="utf-8")

    def render(self, document):
        return BUILDER["render_page"](document, self.template, ROOT, APP, self.manifest)

    def assert_invalid(self, document):
        with self.assertRaises(BoardError):
            self.render(document)

    def test_static_wall_and_all_eight_papers_render_without_hidden_copy(self):
        page = (APP / "activity.html").read_text(encoding="utf-8")
        self.assertIn('src="assets/activity.js" defer', page)
        scripts = ScriptCollector()
        scripts.feed(page)
        self.assertEqual(len(scripts.scripts), 1)
        self.assertEqual(scripts.scripts[0]["attrs"].get("src"), "assets/activity.js")
        self.assertIn("defer", scripts.scripts[0]["attrs"])
        self.assertEqual(scripts.scripts[0]["body"].strip(), "")
        self.assertIn('id="large-print" hidden', page)
        self.assertIn('id="large-print-selected" hidden', page)
        self.assertIn('id="grey-bridge" aria-pressed="false" hidden', page)
        for identifier in ("SLIP-0001", "SLIP-0002", "SLIP-0003", "SLIP-0004", "SLIP-0005", "SLIP-0006", "SLIP-0007", "SERVICE-0001"):
            self.assertNotIn(f">{identifier}</span>", page)
        self.assertIn('class="entry__kind">CUSTODIAL SERVICES</p>', page)
        self.assertIn("STAFF NOTICES", page)
        for identifier in ("SLIP-0003", "SLIP-0004", "SERVICE-0001", "SLIP-0005", "SLIP-0001", "SLIP-0006", "SLIP-0007", "SLIP-0002"):
            self.assertIn(f'data-notice-id="{identifier}"', page)
        paper_order = ("SLIP-0003", "SLIP-0004", "SERVICE-0001", "SLIP-0005", "SLIP-0001", "SLIP-0006", "SLIP-0007", "SLIP-0002")
        self.assertEqual([page.index(f'data-notice-id="{identifier}"') for identifier in paper_order], sorted(page.index(f'data-notice-id="{identifier}"') for identifier in paper_order))
        self.assertIn('alt="Grainy black-and-white photograph of Moggins, a tuxedo cat looking toward the camera."', page)
        self.assertIn("Home! Thank you. — June", page)
        self.assertIn("Can we leave the picture up?", page)
        self.assertIn("We used the same grey twice.", page)
        self.assertIn('class="grey-target grey-target--dark"', page)
        self.assertIn('class="grey-target grey-target--light"', page)
        self.assertIn("Please leave the chair in the lift. On Thursdays, it takes forty minutes to reach the second floor.", page)
        self.assertIn("Please don’t microwave fish in the break room.", page)
        self.assertIn("My coat hangs in there.", page)
        self.assertIn("We have received six tangerines.", page)
        self.assertIn("Would the sender please explain.", page)
        self.assertIn("Milk!", page)
        self.assertEqual(page.count('class="entry__tab entry__tab--missing"'), 2)
        self.assertIn('data-annotation-id="ANNOTATION-0001" data-target-id="SLIP-0002"', page)
        self.assertIn('href="observations/OBS-0013.html"', page)
        self.assertIn('href="reassurance/PR-0001.html"', page)
        self.assertIn('id="filed-title">Earlier issued records', page)
        self.assertNotIn("Janitor", page)
        self.assertNotIn("reactions", page.lower())

    def test_published_paragraphs_render_exactly_from_source(self):
        flatmate = next(item for item in self.document["notices"] if item["id"] == "SLIP-0001")
        service = next(item for item in self.document["notices"] if item["id"] == "SERVICE-0001")
        self.assertEqual(
            flatmate["paragraphs"][0],
            "Flatmate wanted. I work nights. You can have the room that gets the morning sun. I’ll be in the other one with the blankets up at the window.",
        )
        self.assertEqual(
            service["paragraphs"][0],
            "Please leave the chair in the lift. On Thursdays, it takes forty minutes to reach the second floor.",
        )
        rendered = BoardParagraphCollector()
        rendered.feed((APP / "activity.html").read_text(encoding="utf-8"))
        expected = {item["id"]: item["paragraphs"] for item in self.document["notices"] if item["state"] in {"published", "filed"}}
        self.assertEqual(rendered.paragraphs, expected)

    def test_equal_dates_keep_authored_order_and_long_copy_round_trips(self):
        long_copy = (
            'Mira & “the night shift” — café Δ; literal markup <aside data-note="A & B">'
            'not a nested notice</aside>. '
        ) * 100
        notices = [
            {
                "id": "SLIP-0192",
                "kind": "slip",
                "state": "published",
                "provenance": "synthetic Board test copy",
                "heading": "First authored slip",
                "paragraphs": [long_copy],
                "date": "2026-12-24",
            },
            {
                "id": "SLIP-0191",
                "kind": "slip",
                "state": "published",
                "provenance": "synthetic Board test copy",
                "heading": "Second authored slip",
                "paragraphs": ["Second text stays second."],
                "date": "2026-12-24",
            },
        ]
        page = self.render({"schema_version": 1, "notices": notices})
        rendered = BoardParagraphCollector()
        rendered.feed(page)
        self.assertGreater(len(long_copy), 5000)
        self.assertEqual(list(rendered.paragraphs), ["SLIP-0192", "SLIP-0191"])
        self.assertEqual(rendered.paragraphs["SLIP-0192"], [long_copy])
        self.assertEqual(rendered.paragraphs["SLIP-0191"], ["Second text stays second."])
    def test_static_kind_anchors_keep_the_full_list_and_deep_links(self):
        page = (APP / "activity.html").read_text(encoding="utf-8")
        self.assertIn('src="assets/activity.js" defer', page)
        kinds = tuple(dict.fromkeys(item["kind"] for item in self.document["notices"] if item["state"] in {"published", "filed"}))
        self.assertIn('href="#activity"', page)
        for kind in kinds:
            self.assertIn(f'href="#kind-{kind}"', page)
        parsed = BoardParagraphCollector()
        parsed.feed(page)
        self.assertEqual(len(parsed.ids), len(set(parsed.ids)))
        expected_fragments = {"activity"} | {f"kind-{kind}" for kind in kinds}
        self.assertEqual(set(parsed.fragments), expected_fragments)
        self.assertTrue(expected_fragments <= set(parsed.ids))
        for item in self.document["notices"]:
            self.assertIn(f'notice-{item["id"]}', parsed.ids)
        self.assertEqual(len(parsed.paragraphs), sum(item["state"] in {"published", "filed"} for item in self.document["notices"]))
        BUILDER["check_local_links"](APP, self.manifest)

    def test_empty_collection_has_a_readable_static_empty_state(self):
        page = self.render({"schema_version": 1, "notices": []})
        self.assertIn("No notices are currently posted.", page)
        self.assertNotIn('<article class="entry', page)

    def test_annotation_is_a_validated_child_and_disappears_with_its_parent(self):
        bad_target = copy.deepcopy(self.document)
        slip = next(item for item in bad_target["notices"] if item["id"] == "SLIP-0002")
        slip["annotation"]["target_id"] = "SERVICE-0001"
        self.assert_invalid(bad_target)

        document = copy.deepcopy(self.document)
        document["notices"] = [item for item in document["notices"] if item["id"] != "SLIP-0002"]
        page = self.render(document)
        self.assertNotIn("ANNOTATION-0001", page)
        self.assertNotIn("laundry-line-doodle.svg", page)
        self.assertIn('data-notice-id="SLIP-0001"', page)
        self.assertIn("entry__tabs", page)
    def test_public_projection_omits_internal_provenance_state_and_annotations(self):
        document = copy.deepcopy(self.document)
        slip = next(item for item in document["notices"] if item["id"] == "SLIP-0001")
        slip["annotations"] = ["PRIVATE-EDITORIAL-ANNOTATION"]
        page = self.render(document)
        self.assertIn("Flatmate wanted. I work nights.", page)
        self.assertNotIn("PRIVATE-EDITORIAL-ANNOTATION", page)
        self.assertNotIn("reports/observations/OBS-0013.md", page)
        self.assertNotIn("approved fictional flatmate request copy", page)
        archived = next(item for item in document["notices"] if item["id"] == "OBS-0013")
        reassurance = next(item for item in document["notices"] if item["id"] == "PR-0001")
        self.assertEqual(archived["paragraphs"], [])
        self.assertIn("Four bounded primitives, no perceptual promise", page)
        self.assertIn("Published by: LIMEN Research", page)
        self.assertIn('href="observations/OBS-0013.html"', page)
        self.assertNotIn("P-0035 keeps its existing contour controls", page)
        self.assertEqual(reassurance["paragraphs"], [])
        self.assertIn("Regarding Alleged Invention of Second Department", page)
        self.assertIn('href="reassurance/PR-0001.html"', page)
        self.assertNotIn("We become aware Research's announcement", page)
        missing_metadata = copy.deepcopy(document)
        next(item for item in missing_metadata["notices"] if item["id"] == "OBS-0013").pop("record_metadata")
        self.assert_invalid(missing_metadata)

    def test_draft_service_notice_is_valid_but_never_rendered(self):
        service = {
            "id": "SERVICE-0001",
            "kind": "service",
            "state": "draft",
            "provenance": "unissued service desk draft",
            "attribution": "Custodial Services",
            "heading": "DRAFT-SERVICE-HEADING",
            "paragraphs": ["DRAFT-SERVICE-BODY"],
            "annotations": ["Awaiting review."],
        }
        page = self.render({"schema_version": 1, "notices": [service]})
        self.assertIn("No notices are currently posted.", page)
        self.assertNotIn("DRAFT-SERVICE", page)

    def test_supported_service_notice_has_its_own_issuer_and_kind(self):
        service = {
            "id": "SERVICE-0002",
            "kind": "service",
            "state": "published",
            "provenance": "approved service-desk copy",
            "attribution": "Custodial Services",
            "heading": "Service desk note",
            "paragraphs": ["Please return the empty trolley to its marked bay."],
        }
        page = self.render({"schema_version": 1, "notices": [service]})
        self.assertIn("Custodial Services notice", page)
        self.assertIn("Custodial Services", page)
        self.assertIn("Please return the empty trolley to its marked bay.", page)

    def test_notice_images_require_safe_manifested_files_and_alt_text(self):
        invalid_path = copy.deepcopy(self.document)
        moggins = next(item for item in invalid_path["notices"] if item["id"] == "SLIP-0003")
        moggins["image"]["src"] = "../private/photo.jpg"
        self.assert_invalid(invalid_path)

        invalid_alt = copy.deepcopy(self.document)
        next(item for item in invalid_alt["notices"] if item["id"] == "SLIP-0003")["image"]["alt"] = " "
        self.assert_invalid(invalid_alt)

        missing_file = copy.deepcopy(self.document)
        next(item for item in missing_file["notices"] if item["id"] == "SLIP-0003")["image"]["src"] = "assets/missing-photo.jpg"
        manifest = set(self.manifest) | {"assets/missing-photo.jpg"}
        with self.assertRaises(BoardError):
            BUILDER["validate_document"](missing_file, ROOT, APP, manifest)

    def test_markup_is_rendered_as_text_and_bad_fields_dates_and_issuers_fail(self):
        document = copy.deepcopy(self.document)
        slip = next(item for item in document["notices"] if item["kind"] == "slip")
        slip["paragraphs"] = ["<script>alert('x')</script>"]
        page = self.render(document)
        self.assertIn("&lt;script&gt;alert(&#x27;x&#x27;)&lt;/script&gt;", page)
        self.assertNotIn("<script>alert", page)

        cases = []
        bad_issuer = copy.deepcopy(self.document)
        bad_issuer["notices"][1]["attribution"] = "Private Person"
        cases.append(bad_issuer)
        bad_staff_byline = copy.deepcopy(self.document)
        next(item for item in bad_staff_byline["notices"] if item["kind"] == "slip")["attribution"] = "Private Person"
        cases.append(bad_staff_byline)
        bad_contact = copy.deepcopy(self.document)
        next(item for item in bad_contact["notices"] if item["kind"] == "slip")["paragraphs"].append("Call 555-0100.")
        cases.append(bad_contact)
        bad_slip_link = copy.deepcopy(self.document)
        next(item for item in bad_slip_link["notices"] if item["kind"] == "slip")["destination"] = "custodial/closet.html"
        cases.append(bad_slip_link)
        bad_service_byline = copy.deepcopy(self.document)
        next(item for item in bad_service_byline["notices"] if item["kind"] == "service")["attribution"] = "Private Person"
        cases.append(bad_service_byline)
        bad_date = copy.deepcopy(self.document)
        bad_date["notices"][0]["date"] = "2026-02-30"
        cases.append(bad_date)
        bad_field = copy.deepcopy(self.document)
        bad_field["notices"][0]["private_link"] = "https://example.invalid/"
        cases.append(bad_field)
        bad_markup_field = copy.deepcopy(self.document)
        bad_markup_field["notices"][0]["paragraphs"] = [""]
        cases.append(bad_markup_field)
        bad_kind = copy.deepcopy(self.document)
        bad_kind["notices"][0]["kind"] = []
        cases.append(bad_kind)
        bad_state = copy.deepcopy(self.document)
        bad_state["notices"][0]["state"] = []
        cases.append(bad_state)
        bad_version = copy.deepcopy(self.document)
        bad_version["schema_version"] = True
        cases.append(bad_version)
        for candidate in cases:
            with self.subTest(candidate=candidate["notices"][0].get("id")):
                self.assert_invalid(candidate)

    def test_duplicate_ids_and_orphan_local_destinations_fail(self):
        duplicate = copy.deepcopy(self.document)
        duplicate["notices"].append(copy.deepcopy(duplicate["notices"][0]))
        self.assert_invalid(duplicate)

        document = copy.deepcopy(self.document)
        document["notices"] = [document["notices"][0]]
        with tempfile.TemporaryDirectory() as temp:
            app = Path(temp) / "app"
            app.mkdir()
            with self.assertRaises(BoardError):
                BUILDER["validate_document"](document, ROOT, app, {"observations/OBS-0013.html"})

        bad_destination = copy.deepcopy(self.document)
        bad_destination["notices"][0]["destination"] = "https://example.invalid/OBS-0013.html"
        self.assert_invalid(bad_destination)

    def test_stale_static_output_is_detected(self):
        expected = self.render(self.document)
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "activity.html"
            output.write_text(expected + "\nold output", encoding="utf-8")
            with self.assertRaisesRegex(BoardError, "stale"):
                BUILDER["current_output"](expected, output)
            output.write_text(expected, encoding="utf-8")
            BUILDER["current_output"](expected, output)

    def test_rendering_is_independent_of_git_metadata(self):
        service = {
            "id": "SERVICE-0002",
            "kind": "service",
            "state": "published",
            "provenance": "synthetic approved copy",
            "attribution": "Custodial Services",
            "heading": "Synthetic service note",
            "paragraphs": ["A synthetic service note for an isolated determinism test."],
        }
        document = {"schema_version": 1, "notices": [service]}
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            app.mkdir()
            git = root / ".git"
            git.mkdir()
            ref = git / "HEAD"
            ref.write_text("first synthetic revision", encoding="utf-8")
            first = BUILDER["render_page"](document, self.template, root, app, ())
            ref.write_text("unrelated synthetic revision", encoding="utf-8")
            second = BUILDER["render_page"](document, self.template, root, app, ())
            self.assertEqual(first, second)


    def test_rendering_is_independent_of_real_temporary_git_history(self):
        document = self.document
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            data_dir = root / "data"
            tools_dir = root / "tools"
            app.mkdir()
            data_dir.mkdir()
            tools_dir.mkdir()
            source_bytes = SOURCE.read_bytes()
            source_copy = data_dir / "activity-board.json"
            source_copy.write_bytes(source_bytes)
            template_bytes = (ROOT / "tools/activity-board-template.html").read_bytes()
            template_copy = tools_dir / "activity-board-template.html"
            template_copy.write_bytes(template_bytes)
            referenced = set()
            for notice in document["notices"]:
                if "destination" in notice:
                    referenced.add(notice["destination"])
                if "annotation" in notice:
                    referenced.add(notice["annotation"]["destination"])
                if "image" in notice:
                    referenced.add(notice["image"]["src"])
            for relative in sorted(referenced):
                target = app / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((APP / relative).read_bytes())
            referenced_bytes = {path: (app / path).read_bytes() for path in referenced}
            provenance = {
                notice["provenance"]
                for notice in document["notices"]
                if notice["provenance"].startswith("reports/")
            }
            for relative in sorted(provenance):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            provenance_bytes = {path: (root / path).read_bytes() for path in provenance}
            history = root / "history-only.txt"
            history.write_text("first unrelated history state", encoding="utf-8")

            def git(*args):
                return subprocess.run(
                    ["git", "-C", str(root), *args],
                    check=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                ).stdout.strip()

            git("init", "--quiet")
            git("config", "user.name", "Temporary Board Test")
            git("config", "user.email", "temporary-board-test@example.invalid")
            git("add", "-A")
            git("commit", "--quiet", "-m", "fixed authored Board inputs")
            first_head = git("rev-parse", "HEAD")
            first = BUILDER["render_page"](document, self.template, root, app, self.manifest)

            history.write_text("second unrelated history state", encoding="utf-8")
            git("add", "history-only.txt")
            git("commit", "--quiet", "-m", "unrelated temporary history")
            second_head = git("rev-parse", "HEAD")
            second = BUILDER["render_page"](document, self.template, root, app, self.manifest)

            self.assertNotEqual(first_head, second_head)
            self.assertEqual(first.encode("utf-8"), second.encode("utf-8"))
            self.assertEqual(source_copy.read_bytes(), source_bytes)
            self.assertEqual(provenance_bytes, {path: (root / path).read_bytes() for path in provenance})
            self.assertEqual(referenced_bytes, {path: (app / path).read_bytes() for path in referenced})
    def test_fragment_validator_rejects_missing_board_target(self):
        with tempfile.TemporaryDirectory() as temp:
            app = Path(temp) / "app"
            app.mkdir()
            (app / "activity.html").write_text('<a href="#missing-kind">Missing kind</a>', encoding="utf-8")
            with self.assertRaisesRegex(BoardError, "Broken local fragment"):
                BUILDER["check_local_links"](app, ("activity.html",))
    def test_staging_copies_exact_manifest_and_excludes_unreferenced_fixture(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            for relative in self.manifest:
                source = APP / relative
                target = app / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
            excluded = app / "observations/evidence/EXCLUDED-FIXTURE.txt"
            excluded.parent.mkdir(parents=True, exist_ok=True)
            excluded.write_text("harmless excluded fixture", encoding="utf-8")
            staged = BUILDER["stage_site"](app, root / "staged", self.manifest)
            tree = {path.relative_to(staged).as_posix() for path in staged.rglob("*") if path.is_file()}
            self.assertEqual(tree, set(self.manifest))
            self.assertFalse((staged / "observations/evidence/EXCLUDED-FIXTURE.txt").exists())

    def test_staging_rejects_a_broken_link_to_an_excluded_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            app.mkdir()
            (app / "index.html").write_text('<a href="evidence/receipt.html">Receipt</a>', encoding="utf-8")
            evidence = app / "evidence/receipt.html"
            evidence.parent.mkdir()
            evidence.write_text("private test fixture", encoding="utf-8")
            with self.assertRaisesRegex(BoardError, "Broken local link"):
                BUILDER["stage_site"](app, root / "staged", ("index.html",))

    def test_staging_rejects_manifest_symlink_escape(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            app.mkdir()
            outside = root / "outside.html"
            outside.write_text("not part of app", encoding="utf-8")
            (app / "index.html").symlink_to(outside)
            with self.assertRaisesRegex(BoardError, "Symlink"):
                BUILDER["stage_site"](app, root / "staged", ("index.html",))

    def test_pages_uploads_only_the_staged_directory(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn('python3 tools/build_activity.py --stage "$RUNNER_TEMP/limen-pages"', workflow)
        self.assertIn("path: ${{ runner.temp }}/limen-pages", workflow)
        self.assertNotIn("path: app", workflow)
    def test_release_guidance_checks_authored_board_and_manifest_not_git_feed(self):
        guidance = (ROOT / "docs/RELEASE-OBSERVATORY.md").read_text(encoding="utf-8")
        self.assertIn("stable IDs, authored order", guidance)
        self.assertIn("tools/pages-manifest.txt", guidance)
        self.assertIn("Git-history changes without authored-data changes must not alter Board content.", guidance)
        self.assertNotIn("generated feed", guidance.lower())
        self.assertNotIn("reachable commit count", guidance)
        self.assertIn("authored notice wall", guidance)
        self.assertIn("not a reaction feed", guidance)
        self.assertIn("Every paper and link remains readable without JavaScript", guidance)
    def test_flatmate_tabs_keep_two_gaps_and_only_mira_reception(self):
        document = copy.deepcopy(self.document)
        slip = next(item for item in document["notices"] if item["id"] == "SLIP-0001")
        tabs = slip["tear_off_tabs"]
        self.assertEqual([tab["state"] for tab in tabs], ["missing", "missing", "remaining", "remaining"])
        self.assertEqual([tab.get("text") for tab in tabs[2:]], ["Mira", "Reception"])
        page = self.render(document)
        self.assertEqual(page.count('class="entry__tab entry__tab--missing"'), 2)
        self.assertEqual(page.count('class="entry__tab entry__tab--remaining"'), 2)
        self.assertIn("Two hand-cut tabs are missing. The remaining tabs read Mira and Reception.", page)
        self.assertNotIn("mailto:", page)
        self.assertNotIn("tel:", page)

        unsafe_name = copy.deepcopy(document)
        next(item for item in unsafe_name["notices"] if item["id"] == "SLIP-0001")["tear_off_tabs"][2]["text"] = "Jane"
        self.assert_invalid(unsafe_name)


if __name__ == "__main__":
    unittest.main()
