#!/usr/bin/env python3
"""Render the authored Activity Board and stage the reviewed Pages file set."""
import argparse
from datetime import date
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import sys
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/activity-board.json"
TEMPLATE = ROOT / "tools/activity-board-template.html"
APP = ROOT / "app"
OUTPUT = APP / "activity.html"
MANIFEST = ROOT / "tools/pages-manifest.txt"
FIELDS = {"id", "kind", "state", "provenance", "heading", "paragraphs", "attribution", "date", "destination", "annotations", "annotation", "tear_off_tabs", "image", "display_label", "record_metadata"}
REQUIRED = {"id", "kind", "state", "provenance", "heading", "paragraphs"}
ID_PATTERNS = {
    "research": re.compile(r"OBS-\d{4}\Z"),
    "reassurance": re.compile(r"PR-\d{4}\Z"),
    "slip": re.compile(r"SLIP-\d{4}\Z"),
    "service": re.compile(r"SERVICE-\d{4}\Z"),
}
ISSUERS = {
    "research": "LIMEN Research",
    "reassurance": "Department of Public Reassurance",
    "service": "Custodial Services",
}
LABELS = {
    "research": "Research dispatch",
    "reassurance": "Public Reassurance notice",
    "slip": "Reception slip",
    "service": "Custodial Services notice",
}
DOODLE_PATH = "assets/laundry-line-doodle.svg"
SLIP_ATTRIBUTION = re.compile(r"(?:[A-Z][a-z]{1,19}|(?:[A-Z]\.){1,3})\Z")
CONTACT_DETAIL = re.compile(r"(?:[\w.+-]+@[\w.-]+\.[A-Z]{2,}|\+?\d[\d ()-]{5,}\d|(?:https?://|www\.)\S+)", re.I)
LOCAL_IMPORT = re.compile(r"(?:import\s+(?:[^;]*?\s+from\s+)?|import\s*\()(['\"])(.*?)\1")
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.I)


class BoardError(ValueError):
    pass


def load_manifest(path=MANIFEST):
    items = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not items or len(items) != len(set(items)):
        raise BoardError("Pages manifest is empty or contains duplicate paths")
    for item in items:
        safe_relative_path(item, "manifest path")
    return tuple(items)


def safe_relative_path(value, description):
    if not isinstance(value, str) or not value or "\\" in value or any(char in value for char in "%?#:") or any(ord(char) < 32 for char in value):
        raise BoardError(f"Invalid {description}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise BoardError(f"Unsafe {description}: {value}")
    return path


def checked_file(root, relative, description):
    relative = safe_relative_path(relative, description)
    try:
        root = Path(root).resolve(strict=True)
        path = root
        for part in relative.parts:
            path = path / part
            if path.is_symlink():
                raise BoardError(f"Symlink is not allowed in {description}: {relative}")
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError) as error:
        raise BoardError(f"Missing or unsafe {description}: {relative}") from error
    try:
        resolved.relative_to(root)
    except ValueError as error:
        raise BoardError(f"{description} escapes its root: {relative}") from error
    if not resolved.is_file():
        raise BoardError(f"{description} is not a file: {relative}")
    return resolved


def read_document(path=SOURCE):
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise BoardError(f"Cannot read authored Activity Board source: {error}") from error
    return document


def validate_document(document, repo_root=ROOT, app_root=APP, manifest=None):
    manifest = set(load_manifest() if manifest is None else manifest)
    if not isinstance(document, dict) or set(document) != {"schema_version", "notices"} or type(document["schema_version"]) is not int or document["schema_version"] != 1:
        raise BoardError("Activity Board source must contain schema_version 1 and notices only")
    notices = document["notices"]
    if not isinstance(notices, list):
        raise BoardError("Activity Board notices must be a list")
    seen = set()
    for index, notice in enumerate(notices):
        label = f"notice {index + 1}"
        if not isinstance(notice, dict) or not REQUIRED <= set(notice) or set(notice) - FIELDS:
            raise BoardError(f"{label} has missing or unknown fields")
        kind = notice["kind"]
        if not isinstance(kind, str) or kind not in ID_PATTERNS:
            raise BoardError(f"{label} has an unknown kind")
        identifier = notice["id"]
        if not isinstance(identifier, str) or not ID_PATTERNS[kind].fullmatch(identifier):
            raise BoardError(f"{label} has an invalid stable ID for {kind}")
        if identifier in seen:
            raise BoardError(f"Duplicate Activity Board ID: {identifier}")
        seen.add(identifier)
        if not isinstance(notice["state"], str) or notice["state"] not in {"published", "filed", "draft"}:
            raise BoardError(f"{identifier} has an invalid publication state")
        for key in ("provenance", "heading"):
            if not isinstance(notice[key], str) or not notice[key].strip():
                raise BoardError(f"{identifier} has an empty or invalid {key}")
        if "display_label" in notice and (kind not in {"slip", "service"} or not isinstance(notice["display_label"], str) or (not notice["display_label"].strip() and identifier not in {"SLIP-0001", "SLIP-0002", "SLIP-0007"})):
            raise BoardError(f"{identifier} has an invalid visible paper label")
        if "record_metadata" in notice and (notice["state"] != "filed" or not isinstance(notice["record_metadata"], list) or not notice["record_metadata"] or any(not isinstance(text, str) or not text.strip() for text in notice["record_metadata"])):
            raise BoardError(f"{identifier} has invalid filed-record metadata")
        if notice["state"] == "filed" and "record_metadata" not in notice:
            raise BoardError(f"{identifier} needs exact catalogue metadata")
        paragraphs = notice["paragraphs"]
        if not isinstance(paragraphs, list) or any(not isinstance(text, str) or not text.strip() for text in paragraphs) or (not paragraphs and notice["state"] != "filed" and identifier != "SLIP-0007"):
            raise BoardError(f"{identifier} needs non-empty paragraph text")
        if identifier == "SLIP-0007" and (notice["heading"] != "Milk!" or paragraphs):
            raise BoardError("SLIP-0007 must remain the single-word Milk reminder")
        attribution = notice.get("attribution")
        expected_issuer = ISSUERS.get(kind)
        if expected_issuer and attribution != expected_issuer:
            raise BoardError(f"{identifier} has an unknown or incorrect official issuer")
        if attribution is not None and (not isinstance(attribution, str) or not attribution.strip()):
            raise BoardError(f"{identifier} has an invalid attribution")
        if kind == "slip" and attribution is not None and not SLIP_ATTRIBUTION.fullmatch(attribution):
            raise BoardError(f"{identifier} has an invalid first-name or initials attribution")
        if kind == "slip" and any(CONTACT_DETAIL.search(text) for text in paragraphs):
            raise BoardError(f"{identifier} cannot publish contact details")
        if "date" in notice:
            value = notice["date"]
            if not isinstance(value, str):
                raise BoardError(f"{identifier} has an invalid publication date")
            try:
                parsed = date.fromisoformat(value)
            except ValueError as error:
                raise BoardError(f"{identifier} has an invalid publication date") from error
            if parsed.isoformat() != value:
                raise BoardError(f"{identifier} has a non-canonical publication date")
        if kind == "research" and notice["provenance"] != f"reports/observations/{identifier}.md":
            raise BoardError(f"{identifier} provenance must identify its Research record")
        if kind == "reassurance" and notice["provenance"] != f"reports/reassurance/{identifier}.md":
            raise BoardError(f"{identifier} provenance must identify its Reassurance record")
        if kind in {"research", "reassurance"}:
            checked_file(repo_root, notice["provenance"], "publication provenance")
        if kind == "slip" and "destination" in notice and (identifier != "SLIP-0004" or notice["destination"] != "experiments/visual-lab.html"):
            raise BoardError(f"{identifier} has an unsupported destination")
        if "destination" in notice:
            target = safe_relative_path(notice["destination"], "local destination")
            if notice["destination"] not in manifest:
                raise BoardError(f"{identifier} destination is not in the Pages manifest")
            checked_file(app_root, target.as_posix(), "local destination")
            if kind == "research" and notice["destination"] != f"observations/{identifier}.html":
                raise BoardError(f"{identifier} destination does not match its Research record")
            if kind == "reassurance" and notice["destination"] != f"reassurance/{identifier}.html":
                raise BoardError(f"{identifier} destination does not match its Reassurance record")
        if "image" in notice:
            image = notice["image"]
            if not isinstance(image, dict) or set(image) != {"src", "alt"} or not isinstance(image["alt"], str) or not image["alt"].strip():
                raise BoardError(f"{identifier} has an invalid image description")
            image_path = safe_relative_path(image["src"], "notice image")
            if image["src"] not in manifest:
                raise BoardError(f"{identifier} image is not in the Pages manifest")
            checked_file(app_root, image_path.as_posix(), "notice image")
        if "tear_off_tabs" in notice:
            tabs = notice["tear_off_tabs"]
            if kind != "slip" or not isinstance(tabs, list) or len(tabs) != 4:
                raise BoardError(f"{identifier} must contain two gaps and two remaining tabs")
            if tabs[:2] != [{"state": "missing"}, {"state": "missing"}]:
                raise BoardError(f"{identifier} must retain exactly two missing tabs first")
            remaining = tabs[2:]
            if any(not isinstance(tab, dict) or set(tab) != {"state", "text"} or tab["state"] != "remaining" for tab in remaining) or [tab["text"] for tab in remaining] != ["Mira", "Reception"]:
                raise BoardError(f"{identifier} must show only Mira and Reception on the two remaining tabs")
        if "annotation" in notice:
            annotation = notice["annotation"]
            fields = {"id", "target_id", "kind", "destination", "alt"}
            if kind != "slip" or not isinstance(annotation, dict) or set(annotation) != fields:
                raise BoardError(f"{identifier} has an invalid child annotation")
            child_id = annotation["id"]
            if not isinstance(child_id, str) or not re.fullmatch(r"ANNOTATION-\d{4}", child_id) or child_id in seen:
                raise BoardError(f"{identifier} has an invalid or duplicate annotation ID")
            if annotation["target_id"] != identifier or annotation["kind"] != "doodle":
                raise BoardError(f"{identifier} annotation does not target its parent sheet")
            if annotation["destination"] != DOODLE_PATH or annotation["destination"] not in manifest:
                raise BoardError(f"{identifier} annotation target is not in the Pages manifest")
            checked_file(app_root, annotation["destination"], "annotation target")
            if not isinstance(annotation["alt"], str) or not annotation["alt"].strip():
                raise BoardError(f"{identifier} annotation needs accessible alt text")
            seen.add(child_id)
        annotations = notice.get("annotations", [])
        if not isinstance(annotations, list) or any(not isinstance(text, str) or not text.strip() for text in annotations):
            raise BoardError(f"{identifier} has invalid private annotations")
    return notices


def html_text(value):
    return escape(value, quote=True)


def render_entries(notices):
    entries, filed_entries = [], []
    rendered = [notice for notice in notices if notice["state"] in {"published", "filed"}]
    seen_kinds = set()
    for notice in rendered:
        kind = notice["kind"]
        identifier = html_text(notice["id"])
        kind_anchor = f' id="kind-{kind}"' if kind not in seen_kinds else ""
        seen_kinds.add(kind)
        archive_class = " entry--filed" if notice["state"] == "filed" else ""
        block = [f'<article id="notice-{identifier}" class="entry entry--{kind}{archive_class} notice--{identifier.lower()}" data-notice-id="{identifier}">']
        if notice.get("display_label"):
            block.append(f'<p class="entry__kind">{html_text(notice["display_label"])}</p>')
        elif "display_label" not in notice:
            block.append(f'<p class="entry__kind">{LABELS[kind]} · <span>{identifier}</span></p>')
        metadata = []
        if "record_metadata" in notice:
            block.append(f'<p class="entry__meta">{"<br>".join(html_text(text) for text in notice["record_metadata"])}</p>')
        elif not notice.get("display_label"):
            if "attribution" in notice:
                metadata.append(f'<span class="entry__attribution">{html_text(notice["attribution"])}</span>')
            if "date" in notice:
                value = html_text(notice["date"])
                metadata.append(f'<time datetime="{value}">{value}</time>')
            if metadata:
                block.append(f'<p class="entry__meta">{" · ".join(metadata)}</p>')
        block.append(f'<h2{kind_anchor}>{html_text(notice["heading"])}</h2>')
        if notice.get("image"):
            image = notice["image"]
            block.append(f'<img class="entry__picture" src="{html_text(image["src"])}" alt="{html_text(image["alt"])}">')
        if notice["id"] == "SLIP-0004":
            block.append('<div class="comparison" role="img" aria-label="Two identical grey targets. The left target has a dark surround; the right target has a light surround."><span class="grey-target grey-target--dark"></span><span class="grey-target grey-target--light"></span></div>')
        if notice["paragraphs"]:
            block.append('<div class="entry__body">')
            block.extend(f'<p>{html_text(text)}</p>' for text in notice["paragraphs"])
            block.append("</div>")
        if notice.get("destination"):
            destination = html_text(notice["destination"])
            label = "VIS-001 · Read the visual demonstration in context" if notice["id"] == "SLIP-0004" else f"Read the complete issued record · {identifier}"
            block.append(f'<p class="entry__destination"><a href="{destination}">{label}</a></p>')
        if notice.get("annotation"):
            annotation = notice["annotation"]
            child_id, target_id = html_text(annotation["id"]), html_text(annotation["target_id"])
            destination, alt = html_text(annotation["destination"]), html_text(annotation["alt"])
            block.append(f'<figure class="entry__annotation" data-annotation-id="{child_id}" data-target-id="{target_id}"><img src="{destination}" alt="{alt}"></figure>')
        if notice.get("tear_off_tabs"):
            tabs = notice["tear_off_tabs"]
            aria_label = "Two hand-cut tabs are missing. The remaining tabs read Mira and Reception."
            block.append(f'<div class="entry__tabs" role="img" aria-label="{aria_label}">')
            for tab in tabs:
                if tab["state"] == "missing":
                    block.append('<span class="entry__tab entry__tab--missing" aria-hidden="true"></span>')
                else:
                    block.append(f'<span class="entry__tab entry__tab--remaining" aria-hidden="true">{html_text(tab["text"])}</span>')
            block.append("</div>")
        block.append("</article>")
        (filed_entries if notice["state"] == "filed" else entries).append("\n".join(block))
    return "\n".join(entries), "\n".join(filed_entries), sum(n["state"] == "published" for n in notices)
def render_kind_links(notices):
    kinds = dict.fromkeys(notice["kind"] for notice in notices if notice["state"] in {"published", "filed"})
    return "\n".join(f'<a href="#kind-{kind}">{html_text(LABELS[kind])}</a>' for kind in kinds)


def render_page(document, template, repo_root=ROOT, app_root=APP, manifest=None):
    notices = validate_document(document, repo_root, app_root, manifest)
    slots = ("{{kind_links}}", "{{notice_entries}}", "{{filed_entries}}")
    if any(template.count(slot) != 1 for slot in slots):
        raise BoardError("Activity Board template needs one kind-links, wall, and filed-records slot")
    entries, filed_entries, count = render_entries(notices)
    if not count:
        entries = "<p class=\"empty-state\">No notices are currently posted.</p>"
    return (template.replace("{{kind_links}}", render_kind_links(notices))
            .replace("{{notice_entries}}", entries)
            .replace("{{filed_entries}}", filed_entries))


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        if tag == "a" and values.get("name"):
            self.ids.append(values["name"])
        for name, value in attrs:
            if name in {"href", "src", "poster", "action", "data"} and value:
                self.links.append(value)
            elif name == "srcset" and value:
                self.links.extend(item.strip().split()[0] for item in value.split(",") if item.strip())


def resolve_local(root, page, value):
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    path = unquote(parsed.path)
    if "\\" in path:
        raise BoardError(f"Unsafe local link in {page}: {value}")
    if path.startswith("/"):
        relative = posixpath.normpath(path.lstrip("/"))
    else:
        relative = posixpath.normpath(posixpath.join(PurePosixPath(page).parent.as_posix(), path))
    if relative in {"..", "."} or relative.startswith("../"):
        raise BoardError(f"Local link escapes the staged site in {page}: {value}")
    if path.endswith("/"):
        relative = posixpath.join(relative, "index.html")
    target = Path(root) / PurePosixPath(relative)
    if not target.is_file():
        raise BoardError(f"Broken local link in {page}: {value}")
    return target


def check_local_links(root, files):
    root = Path(root)
    files = tuple(files)
    for relative in files:
        path = checked_file(root, relative, "staged page")
        if path.suffix.lower() == ".html":
            parser = LinkCollector()
            parser.feed(path.read_text(encoding="utf-8"))
            for link in parser.links:
                resolve_local(root, relative, link)
            if relative == "activity.html":
                if len(parser.ids) != len(set(parser.ids)):
                    raise BoardError("Duplicate IDs in the Activity Board")
                ids = set(parser.ids)
                for link in parser.links:
                    parsed = urlsplit(link)
                    if parsed.scheme or parsed.netloc or not parsed.fragment:
                        continue
                    if parsed.path:
                        target = resolve_local(root, relative, link)
                        if target is None or target.resolve() != path.resolve():
                            continue
                    fragment = unquote(parsed.fragment)
                    if fragment not in ids:
                        raise BoardError(f"Broken local fragment in Activity Board: {link}")
        elif path.suffix.lower() == ".css":
            for quote, link in CSS_URL.findall(path.read_text(encoding="utf-8")):
                if link.strip():
                    resolve_local(root, relative, link.strip())
        elif path.suffix.lower() == ".js":
            for quote, link in LOCAL_IMPORT.findall(path.read_text(encoding="utf-8")):
                resolve_local(root, relative, link)


def stage_site(app_root, destination, manifest):
    manifest = tuple(manifest)
    for relative in manifest:
        checked_file(app_root, relative, "Pages manifest file")
    check_local_links(app_root, manifest)
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise BoardError("Pages staging destination already exists")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.mkdir()
    try:
        for relative in manifest:
            source = checked_file(app_root, relative, "Pages manifest file")
            target = destination / PurePosixPath(relative)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        staged = {path.relative_to(destination).as_posix() for path in destination.rglob("*") if path.is_file()}
        if staged != set(manifest):
            raise BoardError("Staged Pages tree does not match its explicit manifest")
        if any(path.is_symlink() for path in destination.rglob("*")):
            raise BoardError("Symlink appeared in staged Pages tree")
        check_local_links(destination, manifest)
    except Exception:
        shutil.rmtree(destination)
        raise
    return destination


def current_output(expected, output=OUTPUT):
    try:
        current = output.read_text(encoding="utf-8")
    except OSError as error:
        raise BoardError(f"Cannot read generated Activity Board: {error}") from error
    if current != expected:
        raise BoardError("app/activity.html is stale; run python3 tools/build_activity.py")


def write_output(content, output=OUTPUT):
    output.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=f".{output.name}.", suffix=".tmp", dir=output.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        os.replace(temporary, output)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true", help="fail if the static Board is stale")
    action.add_argument("--stage", metavar="DIRECTORY", help="stage the reviewed Pages manifest after freshness and link checks")
    action.add_argument("--write", action="store_true", help="render the authored notices into app/activity.html")
    args = parser.parse_args(argv)
    try:
        document = read_document()
        manifest = load_manifest()
        template = TEMPLATE.read_text(encoding="utf-8")
        output = render_page(document, template, manifest=manifest)
        if args.stage:
            current_output(output)
            stage_site(APP, args.stage, manifest)
            print(f"Staged {len(manifest)} reviewed Pages files in {args.stage}.")
        elif args.check:
            current_output(output)
            check_local_links(APP, manifest)
            print(f"Activity Board current; {len(manifest)} Pages files and local links validated.")
        else:
            write_output(output)
            print("Rendered app/activity.html from authored notices.")
        return 0
    except BoardError as error:
        print(f"Activity Board build failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
