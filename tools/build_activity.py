#!/usr/bin/env python3
"""Build the public reaction feed from commits reachable from the current HEAD."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "app/assets/activity-feed.js"
SCIENCE_PREFIXES = ("app/experiments/", "app/research/", "app/calibration/", "app/observations/", "app/reassurance/", "atlas/", "tests/fixtures/", "tests/experiments/", "tests/research/", "reports/observations/")
SCIENCE_PATHS = {"app/research.html", "app/experiments.html", "app/archives.html", "app/assets/atlas-seed.js"}
SCIENCE_DOCS = {
    "docs/SCIENTIFIC-GOVERNANCE.md",
    "docs/EXPERIMENT-STANDARD.md",
    "docs/RESEARCH-ATLAS.md",
}
SAFETY_WORDS = re.compile(r"\b(safety|consent|stop|bypass|risk|accessibility|exit)\b", re.I)
SAFETY_PATHS = re.compile(r"\b(safety|consent|exit|incident|outage|emergency)\b", re.I)
INCIDENT_WORDS = re.compile(r"\b(incident|outage|emergency)\b", re.I)
JANITOR_IMPACT = re.compile(r"\b(custodial|exit)\b", re.I)
MAJOR_WORDS = re.compile(r"\b(feature|release|redesign|restructure|rollout|commission|department|launch)\b", re.I)
HOUSEKEEPING_WORDS = re.compile(r"\b(typo|typos|spelling|whitespace|housekeeping|chore|cleanup|clean-up|minor maintenance|minor site maintenance)\b", re.I)
RECORD_ID = re.compile(r"\b(OBS-\d{4}|PR-\d{4})\b", re.I)
CLASSIFICATION_VALUES = {"scientific", "safety", "major", "moderate", "housekeeping"}
CLASSIFICATION_FOOTER = re.compile(r"^LIMEN-Classification:\s*(.*?)\s*$")
REASON_FOOTER = re.compile(r"^LIMEN-Classification-Reason:\s*(.*?)\s*$")
SCIENTIFIC_WORDS = re.compile(r"\b(research|science|scientific|experiment|stimulus|percept|participant|evidence|atlas|protocol)\b", re.I)
REACTIONS = {
    "scientific": {
        "research": "A new question at {scope}! We are delighted to investigate, with consent and evidence before any claim.",
        "reassurance": "Our office appreciates this addition to {scope}. This notice establishes neither changed perception nor a research result.",
        "janitor": "A new notice at {scope}. No egress inspection is recorded.",
    },
    "safety": {
        "research": "A safety question at {scope}! We are eager to examine the evidence, but this notice cannot resolve it.",
        "reassurance": "Our office records a safety concern at {scope}, not a resolution.",
        "janitor": "A safety notice at {scope}. No egress inspection or maintenance clearance is recorded.",
    },
    "major": {
        "research": "A broad change reaches {scope}! We are excited to trace possible implications, not declare an outcome.",
        "reassurance": "Our office records a broad change at {scope}. We would welcome a visitor outcome, but none is verified here.",
        "janitor": "A broad change reaches {scope}. Egress and service conditions remain uninspected in this record.",
    },
    "moderate": {
        "research": "A change at {scope}! We are curious what it may affect; this notice supplies no experimental result.",
        "reassurance": "Our office records a routine update at {scope}, not a visitor outcome.",
        "janitor": "The maintenance register notes {scope}. No corridor or service is certified clear.",
    },
    "housekeeping": {
        "research": "A small wording change at {scope}! We are glad to clarify the record, not claim a finding.",
        "reassurance": "Our office records a wording correction at {scope}. It establishes no method or visitor outcome.",
        "janitor": "A small wording change at {scope}. The route remains a separate maintenance matter.",
    },
}
PUBLIC_SCOPES = {
    "scientific": "the Research desk",
    "safety": "the safety desk",
    "major": "the facility",
    "moderate": "the facility register",
    "housekeeping": "the maintenance register",
}
PUBLIC_TITLES = {
    "scientific": "Research notice",
    "safety": "Safety notice",
    "major": "Facility change",
    "moderate": "Facility notice",
    "housekeeping": "Maintenance note",
}
ART_BUNDLE_PATHS = frozenset({
    "app/assets/limen-reception.webp",
    "app/assets/limen-research.webp",
    "app/assets/limen-experiments.webp",
    "app/assets/limen-calibration.webp",
    "app/assets/limen-archives.webp",
})
DEPARTMENT_LAUNCH_PATHS = frozenset({
    "app/index.html",
    "app/research.html",
    "app/experiments.html",
    "app/calibration.html",
    "app/archives.html",
})
EVENT_REACTIONS = {
    (ART_BUNDLE_PATHS, "major", ("research", "reassurance", "janitor")): {
        "research": "Four department photographs and Reception's embedded threshold insignia arrive together! Oh, imagine the floor space those pictured rooms might need! We are bursting to explore the images with consent and controls; no room dimensions or visitor outcomes were measured.",
        "reassurance": "Our office records four department photographs and the Reception image with its embedded threshold insignia. These files do not document new physical rooms or establish a visitor response.",
        "janitor": "Four department pictures and the Reception picture with its mark. Pictures need no keys; the real B-00 corridor has its own Return-to-Reception route.",
    },
    (DEPARTMENT_LAUNCH_PATHS, "scientific", ("research", "reassurance", "janitor")): {
        "research": "Four department pages now link from Reception! Oh, what a thrilling set of new doors! We are eager to explore the pages with consent and controls; these route changes record no measured visitor responses or research results.",
        "reassurance": "Our office records Reception links to four image-backed pages. Page links are not physical access or visitor evidence.",
        "janitor": "A picture door is no exit. Keep B-00 clear, and use the actual return link.",
    },
}



def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)


def scientific_path(path):
    if path == "app/assets/limen-calibration.webp":
        return False
    if path.startswith(SCIENCE_PREFIXES) or path in SCIENCE_PATHS or path in SCIENCE_DOCS:
        return True
    if path.startswith("app/") and re.search(r"calibrat", path, re.I):
        return True
    return path.startswith("tests/") and bool(
        re.search(r"experiment|research|calibrat|atlas|phenomen|stimulus|protocol|evidence|phonoma|boundary", path, re.I)
    )


def custodial_path(path):
    return "custodial" in path.lower()

def classify(subject, message, paths):
    text = subject + "\n" + message
    scientific = any(scientific_path(path) for path in paths)
    if scientific:
        return "scientific", "SCI-PATH", ("research", "reassurance", "janitor")
    if ART_BUNDLE_PATHS.issubset(paths):
        return "major", "MAJOR-CHANGE", ("research", "reassurance", "janitor")
    if SCIENTIFIC_WORDS.search(text):
        return "scientific", "SCI-UNCERTAIN", ("research", "reassurance", "janitor")
    janitor_impact = bool(
        JANITOR_IMPACT.search(text)
        or any(custodial_path(path) or "exit" in path.lower() for path in paths)
    )
    if INCIDENT_WORDS.search(text) or any(INCIDENT_WORDS.search(path) for path in paths):
        rule = "SAFE-INCIDENT-IMPACT" if janitor_impact else "SAFE-INCIDENT"
        voices = ("research", "reassurance", "janitor") if janitor_impact else ("research", "reassurance")
        return "safety", rule, voices
    if MAJOR_WORDS.search(text) or len(paths) >= 12:
        return "major", "MAJOR-CHANGE", ("research", "reassurance", "janitor")
    safety_path = any(
        (SAFETY_PATHS.search(path) and not INCIDENT_WORDS.search(path))
        or "exit" in path.lower()
        for path in paths
    )
    if safety_path:
        rule = "SAFE-CUSTODIAL" if any(custodial_path(path) for path in paths) else "SAFE-EXIT" if janitor_impact else "SAFE-ONLY"
        voices = ("research", "reassurance", "janitor") if janitor_impact else ("research", "reassurance")
        return "safety", rule, voices
    if SAFETY_WORDS.search(text):
        rule = "SAFE-CUSTODIAL" if any(custodial_path(path) for path in paths) else "SAFE-EXIT" if janitor_impact else "SAFE-ONLY"
        voices = ("research", "reassurance", "janitor") if janitor_impact else ("research", "reassurance")
        return "safety", rule, voices
    if HOUSEKEEPING_WORDS.search(text) and len(paths) <= 3:
        return "housekeeping", "HOUSE-TINY", ("janitor",)
    if any(custodial_path(path) for path in paths):
        return "moderate", "MOD-CUSTODIAL", ("research", "reassurance", "janitor")
    if any(path.startswith(("tests/", "tools/")) for path in paths):
        return "moderate", "MOD-ENGINEERING", ("research", "reassurance")
    return "moderate", "MOD-CHANGE", ("research", "reassurance")

def classification_override(message, sha):
    lines = message.splitlines()
    end = len(lines) - 1
    while end >= 0 and not lines[end].strip():
        end -= 1
    if end < 0:
        return None, message
    start = end
    while start >= 0 and lines[start].strip():
        start -= 1

    categories = []
    reasons = []
    for raw in lines[start + 1:end + 1]:
        line = raw.strip()
        if line.startswith("LIMEN-Classification-Reason"):
            match = REASON_FOOTER.fullmatch(line)
            if not match:
                raise ValueError(f"{sha}: malformed LIMEN-Classification-Reason footer")
            reasons.append(match.group(1).strip())
        elif line.startswith("LIMEN-Classification"):
            match = CLASSIFICATION_FOOTER.fullmatch(line)
            if not match:
                raise ValueError(f"{sha}: malformed LIMEN-Classification footer")
            categories.append(match.group(1).strip())

    if not categories and not reasons:
        return None, message
    if len(categories) > 1:
        raise ValueError(f"{sha}: duplicate LIMEN-Classification footer")
    if len(reasons) > 1:
        raise ValueError(f"{sha}: duplicate LIMEN-Classification-Reason footer")
    if not categories:
        raise ValueError(f"{sha}: LIMEN-Classification-Reason has no classification footer")
    if not reasons:
        raise ValueError(f"{sha}: classification override is missing LIMEN-Classification-Reason")
    category, reason = categories[0], reasons[0]
    if category not in CLASSIFICATION_VALUES:
        raise ValueError(f"{sha}: invalid LIMEN-Classification value {category!r}")
    if not reason or any(ord(char) < 32 or ord(char) == 127 for char in reason):
        raise ValueError(f"{sha}: LIMEN-Classification-Reason must be non-empty plain text")
    override = {"requestedClassification": category, "reason": reason}
    return override, "\n".join(lines[:start]).rstrip()


def voices_for_category(category, subject, message, paths):
    scientific = SCIENTIFIC_WORDS.search(subject + "\n" + message) or any(scientific_path(path) for path in paths)
    if category in ("scientific", "major") or scientific:
        return ("research", "reassurance", "janitor")
    if category == "housekeeping":
        return ("janitor",)
    janitor_impact = bool(
        JANITOR_IMPACT.search(message)
        or any(custodial_path(path) or "exit" in path.lower() for path in paths)
    )
    if janitor_impact:
        return ("research", "reassurance", "janitor")
    return ("research", "reassurance")



def reaction(voice, category, scope):
    return REACTIONS[category][voice].format(scope=PUBLIC_SCOPES[category])


def changed_paths(repo, sha, parents):
    if parents:
        base = parents[0]
        result = git(repo, "diff", "--name-only", "--no-renames", "-z", base, sha)
    else:
        result = git(repo, "diff-tree", "--root", "--no-commit-id", "--name-only", "--no-renames", "-r", "-z", sha)
    return sorted(p.decode("utf-8", "surrogateescape") for p in result.split(b"\0") if p)


def records_present(repo):
    found = set()
    for prefix, directory in (("OBS", repo / "app/observations"), ("PR", repo / "app/reassurance")):
        if directory.is_dir():
            found.update(p.stem.upper() for p in directory.glob(f"{prefix}-[0-9][0-9][0-9][0-9].html"))
    return found




def snapshot(repo):
    head = git(repo, "rev-parse", "HEAD").decode().strip()
    reachable = git(repo, "rev-list", "--reverse", "--topo-order", "HEAD").decode().splitlines()
    existing = records_present(repo)
    entries = []
    for sha in reachable:
        raw = git(repo, "show", "-s", "--format=%P%x00%s%x00%B", sha).decode("utf-8", "surrogateescape").split("\0", 2)
        parents = raw[0].split() if raw[0] else []
        subject, message = raw[1], raw[2].rstrip("\n")
        paths = changed_paths(repo, sha, parents)
        override, classification_message = classification_override(message, sha)
        default_category, rule_id, voices = classify(subject, classification_message, paths)
        if override:
            override_record = {
                **override,
                "defaultClassification": default_category,
                "defaultRuleIds": [rule_id],
            }
            category = override["requestedClassification"]
            rule_ids = ["COMMIT-FOOTER-OVERRIDE"]
            voices = voices_for_category(category, subject, classification_message, paths)
        else:
            category = default_category
            rule_ids = [rule_id]
            override_record = None
        scope = PUBLIC_SCOPES[category]
        changed_path_set = frozenset(paths)
        event_reactions = next((
            reactions
            for (required_paths, event_category, event_voices), reactions in EVENT_REACTIONS.items()
            if required_paths <= changed_path_set and category == event_category and voices == event_voices
        ), None)
        ids = sorted({match.upper() for match in RECORD_ID.findall(subject + "\n" + message + "\n" + "\n".join(paths)) if match.upper() in existing})
        links = [
            {"id": record_id, "href": f"observations/{record_id}.html" if record_id.startswith("OBS-") else f"reassurance/{record_id}.html"}
            for record_id in ids
        ]
        entries.append({
            "sha": sha,
            "parents": parents,
            "subject": subject,
            "message": message,
            "paths": paths,
            "classification": category,
            "ruleIds": rule_ids,
            "reactions": [{"voice": voice, "text": event_reactions[voice] if event_reactions else reaction(voice, category, scope)} for voice in voices],
            "records": links,
            "classificationOverride": override_record,
        })
    return {"head": head, "entries": entries}
def visitor_feed(data):
    return {
        "entries": [
            {
                "title": PUBLIC_TITLES[entry["classification"]],
                "reactions": entry["reactions"],
                "records": entry["records"],
            }
            for entry in data["entries"]
        ]
    }


def write_feed(repo, output):
    data = visitor_feed(snapshot(repo))
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":"))
    payload = payload.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + ".tmp")
    temporary.write_text("window.LIMEN_ACTIVITY = " + payload + ";\n", encoding="utf-8", newline="\n")
    temporary.replace(output)
    print(f"Built facility activity register with {len(data['entries'])} entries.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    write_feed(args.repo.resolve(), args.output.resolve())


if __name__ == "__main__":
    main()
