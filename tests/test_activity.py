import json
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "tools/build_activity.py"


import runpy
ACTIVITY_BUILDER = runpy.run_path(str(GENERATOR))
class ActivitySnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Activity Test")
        self.git("config", "user.email", "activity@example.invalid")

    def tearDown(self):
        self.temp.cleanup()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], stderr=subprocess.PIPE)

    def commit(self, subject, files, body=None):
        for name, content in files.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        self.git("add", "--all")
        args = ["commit", "-m", subject]
        if body is not None:
            args.extend(["-m", body])
        self.git(*args)
        return self.git("rev-parse", "HEAD").decode().strip()

    def output_path(self):
        return self.repo / "app/assets/activity-feed.js"

    def run_generator(self):
        return subprocess.run(
            [sys.executable, str(GENERATOR), "--repo", str(self.repo), "--output", str(self.output_path())],
            capture_output=True,
            text=True,
        )

    def generate(self):
        result = self.run_generator()
        if result.returncode:
            raise AssertionError(result.stderr)
        return self.output_path().read_text(encoding="utf-8")

    def entries(self):
        return ACTIVITY_BUILDER["snapshot"](self.repo)["entries"]

    def test_explicit_classification_voice_rules_and_existing_record_links(self):
        ids = []
        ids.append(self.commit("Tune the apparatus", {"app/experiments/tone.html": "tone"}))
        ids.append(self.commit("Clarify consent and stop procedure", {"docs/safety.md": "safety"}))
        ids.append(self.commit("Fix typo in sign", {"docs/sign.txt": "fixed"}))
        ids.append(self.commit("Update reception copy", {"app/index.html": "copy"}))
        ids.append(self.commit("Launch the new department", {"app/department.html": "new"}))
        ids.append(self.commit("Change possibly scientific stimulus", {"misc/notes.txt": "uncertain"}))
        ids.append(self.commit("Adjust validator", {"tools/check.py": "check"}))
        self.commit("Publish OBS-0001 and PR-0001", {
            "app/observations/OBS-0001.html": "record",
            "app/reassurance/PR-0001.html": "response",
            "app/index.html": "record link",
        })
        entries = {entry["sha"]: entry for entry in self.entries()}
        expected = {
            ids[0]: ("scientific", "SCI-PATH", ["research", "reassurance", "janitor"]),
            ids[1]: ("safety", "SAFE-ONLY", ["research", "reassurance"]),
            ids[2]: ("housekeeping", "HOUSE-TINY", ["janitor"]),
            ids[3]: ("moderate", "MOD-CHANGE", ["research", "reassurance"]),
            ids[4]: ("major", "MAJOR-CHANGE", ["research", "reassurance", "janitor"]),
            ids[5]: ("scientific", "SCI-UNCERTAIN", ["research", "reassurance", "janitor"]),
            ids[6]: ("moderate", "MOD-ENGINEERING", ["research", "reassurance"]),
        }
        for sha, (category, rule, voices) in expected.items():
            entry = entries[sha]
            self.assertEqual((entry["classification"], entry["ruleIds"], [r["voice"] for r in entry["reactions"]]), (category, [rule], voices))
            self.assertNotIn("timestamp", entry)
        reactions = entries[ids[0]]["reactions"]
        self.assertEqual([item["voice"] for item in reactions], ["research", "reassurance", "janitor"])
        self.assertEqual(len({item["text"] for item in reactions}), 3)
        linked = entries[self.git("rev-parse", "HEAD").decode().strip()]["records"]
        self.assertEqual(linked, [
            {"id": "OBS-0001", "href": "observations/OBS-0001.html"},
            {"id": "PR-0001", "href": "reassurance/PR-0001.html"},
        ])
        unlinked = self.commit("Mention OBS-0002 and PR-0002 without records", {"app/index.html": "unpublished references"})
        entry = next(item for item in self.entries() if item["sha"] == unlinked)
        self.assertEqual(entry["records"], [])

    def test_public_feed_excludes_git_metadata_and_external_links(self):
        self.commit("Publish OBS-0001 and PR-0001", {
            "app/observations/OBS-0001.html": "record",
            "app/reassurance/PR-0001.html": "response",
        })
        subject = "Publish OBS-0001 and PR-0001 with private release details"
        path = "reports/private-release-note.txt"
        body = "Timestamp 2026-12-19T12:34:56Z; private workflow id 123456."
        sha = self.commit(subject, {path: "private"}, body=body)
        script = self.generate()
        feed = json.loads(script.removeprefix("window.LIMEN_ACTIVITY = ").removesuffix(";\n"))
        self.assertEqual(set(feed), {"entries"})
        entry = feed["entries"][-1]
        self.assertEqual(set(entry), {"title", "reactions", "records"})
        self.assertEqual(entry["records"], [
            {"id": "OBS-0001", "href": "observations/OBS-0001.html"},
            {"id": "PR-0001", "href": "reassurance/PR-0001.html"},
        ])
        for internal in (sha, subject, path, body, "github.com", "timestamp", "workflow", "ruleIds", "classificationOverride"):
            self.assertNotIn(internal, script)
        self.assertNotRegex(script, r"\b[0-9a-f]{40}\b")
        self.assertTrue(all(not record["href"].startswith(("http:", "https:")) for record in entry["records"]))

    def test_reactions_are_departmental_and_consequence_specific(self):
        shas = {
            "scientific": self.commit("Tune method", {"app/experiments/method.html": "method"}),
            "safety": self.commit("Clarify consent", {"docs/safety.md": "safety"}),
            "major": self.commit("Launch department", {"app/department.html": "department"}),
        }
        entries = {entry["sha"]: entry for entry in self.entries()}
        expected = {
            "scientific": {
                "research": "delighted to investigate",
                "reassurance": "Our office appreciates",
                "janitor": "No egress inspection",
            },
            "safety": {
                "research": "cannot resolve it",
                "reassurance": "not a resolution",
            },
            "major": {
                "research": "excited to trace",
                "reassurance": "would welcome a visitor outcome",
                "janitor": "Egress and service conditions",
            },
        }
        for category, markers in expected.items():
            reactions = {item["voice"]: item["text"] for item in entries[shas[category]]["reactions"]}
            self.assertEqual(set(reactions), set(markers))
            self.assertEqual(len(set(reactions.values())), len(markers))
            for voice, marker in markers.items():
                self.assertIn(marker, reactions[voice])
                text = reactions[voice].lower()
                if voice == "research":
                    self.assertIn("!", text)
                    self.assertTrue(any(cue in text for cue in ("delighted", "eager", "excited")))
                    self.assertTrue(any(cue in text for cue in ("consent", "evidence", "cannot resolve", "not declare")))
                elif voice == "reassurance":
                    self.assertIn("office", text)
                    self.assertTrue(any(cue in text for cue in ("neither", "not a resolution", "none is verified")))
                else:
                    self.assertIn("egress", text)

    def test_art_bundle_and_department_launch_reactions(self):
        art_files = (
            "app/assets/limen-reception.webp",
            "app/assets/limen-research.webp",
            "app/assets/limen-experiments.webp",
            "app/assets/limen-calibration.webp",
            "app/assets/limen-archives.webp",
        )
        launch_files = (
            "app/index.html",
            "app/research.html",
            "app/experiments.html",
            "app/calibration.html",
            "app/archives.html",
        )
        art_sha = self.commit(
            "art(limen): add four department scenes and replace the Reception pyramid",
            {path: "image" for path in art_files},
            body="Experiment and evidence review for this image-only bundle.",
        )
        art_extra_changes = {path: "retouched image" for path in art_files}
        art_extra_changes["docs/changelog.md"] = "note"
        art_variant_sha = self.commit(
            "Refresh Reception photographs",
            art_extra_changes,
            body="An experiment in evidence cataloguing for image files.",
        )
        launch_changes = {path: "page" for path in launch_files}
        launch_changes["docs/integration-note.txt"] = "context"
        launch_sha = self.commit("Open the four department pages", launch_changes)
        reception_sha = self.commit("Update Reception image", {"app/assets/limen-reception.webp": "updated"})
        entries = {entry["sha"]: entry for entry in self.entries()}

        art = entries[art_sha]
        self.assertEqual((art["classification"], art["ruleIds"]), ("major", ["MAJOR-CHANGE"]))
        self.assertEqual(set(art["paths"]), set(art_files))
        self.assertEqual([(item["voice"], item["text"]) for item in art["reactions"]], [
            ("research", "Four department photographs and Reception's embedded threshold insignia arrive together! Oh, imagine the floor space those pictured rooms might need! We are bursting to explore the images with consent and controls; no room dimensions or visitor outcomes were measured."),
            ("reassurance", "Our office records four department photographs and the Reception image with its embedded threshold insignia. These files do not document new physical rooms or establish a visitor response."),
            ("janitor", "Four department pictures and the Reception picture with its mark. Pictures need no keys; the real B-00 corridor has its own Return-to-Reception route."),
        ])
        art_variant = entries[art_variant_sha]
        self.assertEqual((art_variant["classification"], art_variant["ruleIds"]), ("major", ["MAJOR-CHANGE"]))
        self.assertEqual(set(art_variant["paths"]), set(art_files) | {"docs/changelog.md"})
        self.assertEqual(art_variant["reactions"], art["reactions"])

        launch = entries[launch_sha]
        self.assertEqual((launch["classification"], launch["ruleIds"]), ("scientific", ["SCI-PATH"]))
        self.assertEqual(set(launch["paths"]), set(launch_files) | {"docs/integration-note.txt"})
        self.assertEqual([(item["voice"], item["text"]) for item in launch["reactions"]], [
            ("research", "Four department pages now link from Reception! Oh, what a thrilling set of new doors! We are eager to explore the pages with consent and controls; these route changes record no measured visitor responses or research results."),
            ("reassurance", "Our office records Reception links to four image-backed pages. Page links are not physical access or visitor evidence."),
            ("janitor", "A picture door is no exit. Keep B-00 clear, and use the actual return link."),
        ])

        reception = entries[reception_sha]
        self.assertEqual((reception["classification"], reception["ruleIds"]), ("moderate", ["MOD-CHANGE"]))
        self.assertEqual([item["voice"] for item in reception["reactions"]], ["research", "reassurance"])

    def test_atlas_seed_and_formal_records_are_scientific(self):
        paths = (
            "app/assets/atlas-seed.js",
            "app/observations/OBS-0001.html",
            "app/reassurance/PR-0001.html",
        )
        shas = [self.commit("Update a record", {path: "record"}) for path in paths]
        entries = {entry["sha"]: entry for entry in self.entries()}
        for sha in shas:
            self.assertEqual(entries[sha]["classification"], "scientific")
            self.assertEqual(entries[sha]["ruleIds"], ["SCI-PATH"])
            self.assertEqual([item["voice"] for item in entries[sha]["reactions"]], ["research", "reassurance", "janitor"])

    def test_safety_with_custodial_impact_adds_janitor(self):
        sha = self.commit("Improve exit safety", {"app/custodial/exit.html": "exit"})
        entry = next(item for item in self.entries() if item["sha"] == sha)
        self.assertEqual(entry["ruleIds"], ["SAFE-CUSTODIAL"])
        self.assertEqual([item["voice"] for item in entry["reactions"]], ["research", "reassurance", "janitor"])


    def test_flat_department_pages_and_phonoma_boundary_tests_are_scientific(self):
        shas = [
            self.commit("Update department text", {path: "page"})
            for path in ("app/research.html", "app/experiments.html", "app/archives.html")
        ]
        shas.extend([
            self.commit("Update a fixture", {"tests/test_phonoma_audio.py": "test"}),
            self.commit("Update a fixture", {"tests/test_boundary_cue.py": "test"}),
        ])
        entries = {entry["sha"]: entry for entry in self.entries()}
        for sha in shas:
            self.assertEqual(entries[sha]["classification"], "scientific")
            self.assertEqual(entries[sha]["ruleIds"], ["SCI-PATH"])
            self.assertEqual([item["voice"] for item in entries[sha]["reactions"]], ["research", "reassurance", "janitor"])

    def test_exit_paths_incidents_and_moderate_custodial_changes(self):
        incident = self.commit("Major operational incident", {"app/services/queue.js": "queue"})
        exit_path = self.commit("Refresh directory artwork", {"app/signage/exit-sign.svg": "sign"})
        incident_exit = self.commit("Emergency outage near exit", {"app/signage/exit-route.svg": "route"})
        custodial = self.commit("Update custodial page styles", {"app/custodial/closet.css": "style"})
        major_safety = self.commit("Redesign safety intake", {"app/safety/intake.html": "intake"})
        entries = {entry["sha"]: entry for entry in self.entries()}

        self.assertEqual(entries[incident]["ruleIds"], ["SAFE-INCIDENT"])
        self.assertEqual([item["voice"] for item in entries[incident]["reactions"]], ["research", "reassurance"])
        self.assertEqual((entries[exit_path]["classification"], entries[exit_path]["ruleIds"]), ("safety", ["SAFE-EXIT"]))
        self.assertEqual(entries[incident_exit]["ruleIds"], ["SAFE-INCIDENT-IMPACT"])
        self.assertEqual([item["voice"] for item in entries[incident_exit]["reactions"]], ["research", "reassurance", "janitor"])
        self.assertEqual((entries[custodial]["classification"], entries[custodial]["ruleIds"]), ("moderate", ["MOD-CUSTODIAL"]))
        self.assertEqual([item["voice"] for item in entries[custodial]["reactions"]], ["research", "reassurance", "janitor"])
        self.assertEqual((entries[major_safety]["classification"], entries[major_safety]["ruleIds"]), ("major", ["MAJOR-CHANGE"]))
        self.assertEqual([item["voice"] for item in entries[major_safety]["reactions"]], ["research", "reassurance", "janitor"])

    def test_reactions_do_not_echo_commit_or_path_metadata(self):
        foyer = self.commit("Update the foyer guide", {"app/index.html": "foyer"})
        calibration = self.commit("Tune calibration method", {"app/calibration-methods.html": "method"})
        calibration_test = self.commit("Test calibration method", {"tests/test_calibration_methods.py": "test"})
        entries = {entry["sha"]: entry for entry in self.entries()}

        for sha, subject, path, category in (
            (foyer, "Update the foyer guide", "app/index.html", "moderate"),
            (calibration, "Tune calibration method", "app/calibration-methods.html", "scientific"),
            (calibration_test, "Test calibration method", "tests/test_calibration_methods.py", "scientific"),
        ):
            entry = entries[sha]
            self.assertEqual(entry["classification"], category)
            self.assertEqual(len({item["text"] for item in entry["reactions"]}), len(entry["reactions"]))
            for reaction in entry["reactions"]:
                self.assertNotIn(subject, reaction["text"])
                self.assertNotIn(path, reaction["text"])
                self.assertNotEqual(reaction["text"], reaction["voice"])

    def test_minor_maintenance_is_janitor_only_when_small_and_not_science_or_safety(self):
        small = self.commit("Minor maintenance", {"notes/door.txt": "note"})
        small_site = self.commit("Minor site maintenance", {"site/a.txt": "a", "site/b.txt": "b"})
        broad = self.commit("Minor site maintenance", {f"site/{n}.txt": str(n) for n in range(4)})
        scientific = self.commit("Minor maintenance for experiment protocol", {"notes/protocol.txt": "protocol"})
        safety = self.commit("Minor site maintenance for exit safety", {"app/custodial/door.html": "door"})
        entries = {entry["sha"]: entry for entry in self.entries()}

        for sha in (small, small_site):
            self.assertEqual(entries[sha]["ruleIds"], ["HOUSE-TINY"])
            self.assertEqual([item["voice"] for item in entries[sha]["reactions"]], ["janitor"])
        self.assertEqual(entries[broad]["classification"], "moderate")
        self.assertEqual(entries[scientific]["classification"], "scientific")
        self.assertEqual(entries[safety]["ruleIds"], ["SAFE-CUSTODIAL"])

    def test_valid_classification_override_records_reason_and_changes_voices(self):
        sha = self.commit(
            "Update a note",
            {"notes/sign.txt": "new"},
            body=(
                "One text-only note changed.\n\n"
                "LIMEN-Classification: housekeeping\n"
                "LIMEN-Classification-Reason: This is a one-file wording correction for a visitor sign."
            ),
        )
        entry = next(item for item in self.entries() if item["sha"] == sha)
        self.assertEqual(entry["classification"], "housekeeping")
        self.assertEqual(entry["ruleIds"], ["COMMIT-FOOTER-OVERRIDE"])
        self.assertEqual([item["voice"] for item in entry["reactions"]], ["janitor"])
        self.assertEqual(entry["classificationOverride"], {
            "requestedClassification": "housekeeping",
            "reason": "This is a one-file wording correction for a visitor sign.",
            "defaultClassification": "moderate",
            "defaultRuleIds": ["MOD-CHANGE"],
        })

    def test_scientific_path_override_keeps_all_department_voices(self):
        sha = self.commit(
            "Update method notes",
            {"app/experiments/protocol.md": "method"},
            body=(
                "One note changed.\n\n"
                "LIMEN-Classification: housekeeping\n"
                "LIMEN-Classification-Reason: This is a one-file wording correction."
            ),
        )
        entry = next(item for item in self.entries() if item["sha"] == sha)
        self.assertEqual(entry["classification"], "housekeeping")
        self.assertEqual(entry["classificationOverride"]["defaultClassification"], "scientific")
        self.assertEqual([item["voice"] for item in entry["reactions"]], ["research", "reassurance", "janitor"])

    def assert_override_fails(self, body, diagnostic):
        self.commit("Update a note", {"notes/sign.txt": "new"}, body=body)
        result = self.run_generator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(diagnostic, result.stderr)
        self.assertFalse(self.output_path().exists())

    def test_override_missing_reason_fails_generation(self):
        self.assert_override_fails("LIMEN-Classification: major", "missing LIMEN-Classification-Reason")

    def test_override_empty_reason_fails_generation(self):
        self.assert_override_fails(
            "LIMEN-Classification: safety\nLIMEN-Classification-Reason:   ",
            "Reason must be non-empty",
        )

    def test_override_invalid_category_fails_generation(self):
        self.assert_override_fails(
            "LIMEN-Classification: science\nLIMEN-Classification-Reason: This label is unsupported.",
            "invalid LIMEN-Classification value",
        )

    def test_override_malformed_or_duplicate_footer_fails_generation(self):
        self.assert_override_fails(
            "LIMEN-Classification major\nLIMEN-Classification-Reason: Missing colon.",
            "malformed LIMEN-Classification footer",
        )

    def test_override_duplicate_footer_fails_generation(self):
        self.assert_override_fails(
            "LIMEN-Classification: major\nLIMEN-Classification: safety\n"
            "LIMEN-Classification-Reason: Two requested categories.",
            "duplicate LIMEN-Classification footer",
        )

    def test_every_reachable_commit_is_in_snapshot_and_merge_uses_first_parent_diff(self):
        self.commit("Base", {"base.txt": "base"})
        first = self.commit("First parent change", {"first.txt": "first"})
        self.git("branch", "first-parent")
        self.git("checkout", "-q", "-b", "side")
        self.commit("Second parent change", {"second.txt": "second"})
        self.git("checkout", "-q", "first-parent")
        self.git("merge", "--no-ff", "side", "-m", "Merge side work")
        before = self.git("rev-list", "--count", "HEAD").decode().strip()
        entries = self.entries()
        self.assertEqual(len(entries), int(before))
        merge = entries[-1]
        self.assertEqual(len(merge["parents"]), 2)
        self.assertEqual(merge["paths"], ["second.txt"])
        self.assertIn(first, [entry["sha"] for entry in entries])

    def test_force_update_drops_unreachable_commits_and_repeated_build_is_identical(self):
        base = self.commit("Base", {"base.txt": "base"})
        removed = self.commit("Temporary change", {"gone.txt": "gone"})
        self.assertIn(removed, [item["sha"] for item in self.entries()])
        self.git("reset", "--hard", base)
        count = self.git("rev-list", "--count", "HEAD").decode().strip()
        first = self.generate()
        second = self.generate()
        self.assertEqual(first, second)
        snapshot_entries = self.entries()
        feed_entries = json.loads(first.removeprefix("window.LIMEN_ACTIVITY = ").removesuffix(";\n"))["entries"]
        self.assertNotIn(removed, [entry["sha"] for entry in snapshot_entries])
        self.assertEqual(len(snapshot_entries), int(count))
        self.assertEqual(len(feed_entries), int(count))
        self.assertNotIn(removed, first)

    def test_hostile_commit_and_path_text_never_reaches_public_feed(self):
        hostile = "</script><img src=x>"
        sha = self.commit("Record " + hostile, {"paths/" + hostile + ".txt": hostile}, body="Details " + hostile)
        script = self.generate()
        self.assertNotIn(hostile, script)
        self.assertNotIn(sha, script)
        feed = json.loads(script.removeprefix("window.LIMEN_ACTIVITY = ").removesuffix(";\n"))
        self.assertEqual(set(feed), {"entries"})
        self.assertEqual(set(feed["entries"][0]), {"title", "reactions", "records"})


class LocalAttributeCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []

    def handle_starttag(self, tag, attrs):
        self.values.extend(value for key, value in attrs if key in ("href", "src") and value)


class ActivityPageTests(unittest.TestCase):
    def test_reception_link_and_activity_page_local_assets(self):
        app = ROOT / "app"
        portal = LocalAttributeCollector()
        portal.feed((app / "index.html").read_text(encoding="utf-8"))
        self.assertIn("activity.html", portal.values)

        page = (app / "activity.html").read_text(encoding="utf-8")
        board = LocalAttributeCollector()
        board.feed(page)
        self.assertIn("assets/activity.js", board.values)
        self.assertIn("external-reference.html", board.values)
        for value in board.values:
            path = urlsplit(value).path
            if not path:
                continue
            target = app / path
            if path == "assets/activity-feed.js" and not target.exists():
                self.assertIn("Today's activity register has not been posted.", page)
                continue
            self.assertTrue(target.is_file(), f"activity page asset is missing: {path}")


if __name__ == "__main__":
    unittest.main()
