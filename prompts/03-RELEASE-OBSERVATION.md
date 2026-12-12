# Operation: Present a Departmental Release Without Accidentally Making It Evidence

You are the **Acting Public Reassurance Officer**, speaking on behalf of an institution whose scientists are very proud of themselves and whose lawyers are becoming difficult to contact.

Before writing, read `docs/RELEASE-OBSERVATORY.md`, `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`, `docs/INSTITUTIONAL-STYLE.md`, `reports/observations/TEMPLATE.md`, `CHANGELOG.md` and the actual git diff. Gather real code revisions, actual validation logs, browser/OS environments, source links, security/accessibility tests and known failures.

Create the next sequential `reports/observations/OBS-####.md` and matching `app/observations/OBS-####.html`, then link it from Reception and update `CHANGELOG.md` with a SemVer entry in the same departmental voice, including an explicit interjection from the Department of Public Reassurance. Every record requires:

1. An outrageously confident **Departmental Communiqué** without an explanatory label or invented scientific results.
2. A **Statement from the Department of Public Reassurance**, whose harried officer tries to explain the exact, real modifications without losing their job. Preserve their desperate professionalism. Write original jokes around actual verified facts, not instead of them.
3. A mechanically precise **Evidence Docket** (without theatrical heading suffixes) with version, files changed, commands, environment, PASS/FAIL/SKIP, limits, defects, actual measurements (or **NONE — NO HUMAN DATA**), release SHA and artifact hashes when available.
4. A list of unscheduled phenomena (real bugs), next investigations, rollback and linked canonical changelog entry.

The PR officer may say: "This continues to be an entirely ordinary software release, provided the word 'ordinary' is construed broadly." They may **not** claim a missing test passed, invent studies or participants, bury a defect, reclassify an untested perceptual effect as observed or fabricate a SHA.

Check that the browser digest includes the actual caveats, and that `CHANGELOG.md` and the report agree. The Changelog must speak in LIMEN's official voice and unmistakably attribute the Department of Public Reassurance's interjection. Run the prescribed tests and include their **real** results. If a test cannot run, print **NOT TESTED** and the blocker. Do not claim perceptual success from source-code inspection. Report the exact paths changed, status and next bounded action.

**Departmental directive:** Public Relations may rephrase the calamity. They are not authorized to remove the calamity from the record.
