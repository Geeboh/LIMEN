import json
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class TestFoundations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atlas=json.loads((ROOT/'atlas/phenomena.json').read_text())['phenomena']
        cls.bib=json.loads((ROOT/'atlas/bibliography.json').read_text())['sources']
        cls.experiments=json.loads((ROOT/'atlas/experiment-registry.json').read_text())['experiments']
        cls.schema=json.loads((ROOT/'atlas/experiment.schema.json').read_text())

    def test_atlas_record_unique(self):
        self.assertEqual(len({i['id'] for i in self.atlas}), len(self.atlas))
        self.assertEqual(len({i['slug'] for i in self.atlas}), len(self.atlas))
    def test_atlas_meaningfully_broad(self):
        self.assertGreaterEqual(len(self.atlas),100)
        self.assertGreaterEqual(len({i['domain'] for i in self.atlas}),10)
    def test_no_unlinked_checked_studies(self):
        known={i['id']:i for i in self.bib}
        for row in self.atlas:
            if row['evidence_status'] in ('abstract_checked','full_text_checked'):
                self.assertTrue(row['source_ids'], row['id'])
            self.assertTrue(set(row['source_ids']).issubset(known),row['id'])
            if row['evidence_status']=='full_text_checked':
                self.assertTrue(any(known[s]['verification']=='full_text_checked' for s in row['source_ids']),row['id'])
    def test_experiment_paths_and_status(self):
        for x in self.experiments:
            if x['entry']:
                self.assertTrue((ROOT/x['entry']).is_file(),x['id'])
            self.assertNotEqual(x['status'],'controlled_replicated')
    def test_primitive_contract_schema_and_source_mapping(self):
        item_schema=self.schema['properties']['experiments']['items']['properties']
        contract_schema=item_schema['primitive_contracts']['items']
        required={
            'contract_version','phenomenon_id','source_ids','evidence_status',
            'physical_stimulus','subjective_outcome','controls','confounds','device',
            'safety','calibration','reproducibility','failure',
            'interaction_compatibility','lifecycle'
        }
        self.assertEqual(set(contract_schema['required']),required)
        contracts=[contract for row in self.experiments for contract in row.get('primitive_contracts',[])]
        by_id={row['id']:row for row in self.atlas}
        known_sources={row['id'] for row in self.bib}
        dois=[row['doi'] for row in self.bib if row.get('doi')]
        self.assertEqual(len(dois),len(set(dois)))
        self.assertNotIn('SRC-024',known_sources)
        self.assertEqual(len(contracts),4)
        self.assertEqual({row['phenomenon_id'] for row in contracts},{'P-0005','P-0035','P-0042','P-0063'})
        for contract in contracts:
            self.assertTrue(required.issubset(contract))
            self.assertRegex(contract['contract_version'],r'^\d+\.\d+\.\d+$')
            self.assertTrue(set(contract['source_ids']).issubset(known_sources))
            self.assertEqual(contract['evidence_status'],by_id[contract['phenomenon_id']]['evidence_status'])
            self.assertTrue({'construction','inputs','output'}.issubset(contract['physical_stimulus']))
            self.assertTrue({'measure','responses','alternatives'}.issubset(contract['subjective_outcome']))
            for item in contract['physical_stimulus']['inputs']:
                self.assertTrue({'name','unit','range','default'}.issubset(item))
            self.assertNotIn('response',contract['physical_stimulus'])
            self.assertNotIn('condition',contract['subjective_outcome'])
        self.assertEqual(by_id['P-0005']['evidence_status'],'abstract_checked')
        self.assertEqual(by_id['P-0035']['evidence_status'],'full_text_checked')
        self.assertEqual(by_id['P-0042']['evidence_status'],'review_queue')
        self.assertEqual(by_id['P-0063']['evidence_status'],'review_queue')
        self.assertNotIn('P-0008',{row['phenomenon_id'] for row in contracts})
        self.assertEqual(by_id['P-0008']['evidence_status'],'abstract_checked')
        self.assertIn('SRC-005',by_id['P-0008']['source_ids'])

    def test_required_signage(self):
        html=(ROOT/'app/index.html').read_text()
        for s in ('WE BUILD THE PLACES BETWEEN PLACES.','Reality is not the medium. The discrepancy is.','DEPARTMENT OF PERCEPTUAL DISCREPANCIES','WELCOME TO LIMEN.','You are here.','We are still determining where that is.'):
            self.assertIn(s,html)

    def test_reception_has_no_development_or_build_commentary(self):
        html=(ROOT/'app/index.html').read_text(encoding='utf-8').lower()
        for phrase in (
            'three standalone demonstrations html pages',
            'web audio',
            'source package',
            'standalone experimental entry points packaged',
            'integrity checks',
            'pages deployment required owner enablement',
            'hosted navigation',
            'local browser checks',
            'prototype 0.1.0',
            'revision is not deployed',
            'reception now fades the wordmark over the approved photograph',
            'mobile checks found and corrected boundary lab overflow',
            'the approved reception wording was restored',
            'submit an incident',
            'board approved findings',
        ):
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, html)
        for fact in ('reception works without a network connection', 'the site does not track your visit', 'three local demonstrations are available without a network connection', 'phonoma makes stereo sound in your browser', 'press stop if any experience causes discomfort'):
            with self.subTest(fact=fact):
                self.assertIn(fact, html)
        for status in ('obs-0011 · published', 'obs-0012 · published', 'obs-0013 · published'):
            with self.subTest(status=status):
                self.assertIn(status, html)
    def test_no_external_runtime_js(self):
        for p in (ROOT/'app').rglob('*.html'):
            html=p.read_text()
            self.assertNotRegex(html,r'<script\s[^>]*src=["\']https?://',p.name)
    def test_pages_workflow_has_no_empty_with_block(self):
        workflow=(ROOT/'.github/workflows/pages.yml').read_text(encoding='utf-8')
        lines=workflow.splitlines()
        for number,line in enumerate(lines,1):
            if line.strip()=='with:':
                following=next((item for item in lines[number:] if item.strip()),'')
                current_indent=len(line)-len(line.lstrip())
                child_indent=len(following)-len(following.lstrip())
                with self.subTest(line=number):
                    self.assertGreater(child_indent,current_indent,'with: must have inputs')
    def test_links_in_index(self):
        html=(ROOT/'app/index.html').read_text(encoding='utf-8')
        for path in ('experiments/phonoma-lab.html','experiments/boundary-lab.html','experiments/visual-lab.html','archives.html','observations/OBS-0004.html','reassurance/PR-0001.html','observations/OBS-0011.html','observations/OBS-0012.html','observations/OBS-0013.html'):
            self.assertIn('href="'+path+'"',html)
            self.assertTrue((ROOT/'app'/path).is_file(),path)
        archives=(ROOT/'app/archives.html').read_text(encoding='utf-8')
        for number in range(1,14):
            path=f'observations/OBS-{number:04d}.html'
            self.assertIn('href="'+path+'"',archives)
        self.assertIn('href="reassurance/PR-0001.html"',archives)
    def test_visual_lab_is_local_and_registered_as_unvalidated(self):
        page=(ROOT/'app/experiments/visual-lab.html').read_text(encoding='utf-8')
        self.assertIn('Banica &amp; Schwarzkopf (2016)',page)
        self.assertIn('CC BY 4.0',page)
        self.assertIn('page uses no masking or flicker.', page)
        self.assertNotIn('src="https://',page)
        self.assertNotIn('src="http://',page)
        self.assertIn('href="experiments/visual-lab.html"',(ROOT/'app/index.html').read_text(encoding='utf-8'))
        record=next(row for row in self.experiments if row['id']=='VIS-001')
        self.assertEqual(record['source_ids'],['SRC-019','SRC-022','SRC-023'])
        self.assertEqual(record['status'],'prototype_not_perceptually_validated')
        self.assertIn('explicit_start',record['safety'])
        self.assertIn('stop_control',record['safety'])
    def test_readme_activity_board_uses_authored_source(self):
        readme=(ROOT/'README.md').read_text(encoding='utf-8')
        row=next(line for line in readme.splitlines() if line.startswith('| Facility Activity Board |'))
        self.assertIn('[`app/activity.html`](app/activity.html)',row)
        self.assertIn('[`data/activity-board.json`](data/activity-board.json)',row)
        self.assertNotIn('activity-feed.js',readme)
    def test_department_scenes_are_offline_and_linked(self):
        scenes={
            'research.html':('index.html','experiments/phonoma-lab.html','experiments/boundary-lab.html','observations/OBS-0010.html','observations/OBS-0009.html'),
            'experiments.html':('index.html','experiments/phonoma-lab.html','experiments/boundary-lab.html','experiments/visual-lab.html','observations/OBS-0010.html','observations/OBS-0009.html'),
            'calibration.html':('index.html','experiments.html','research.html','observations/OBS-0010.html','observations/OBS-0009.html'),
            'archives.html':('index.html','observations/OBS-0001.html','observations/OBS-0010.html','observations/OBS-0009.html','reassurance/PR-0001.html'),
            'induction.html':('index.html','experiments.html','calibration.html','research.html','experiments/phonoma-lab.html','experiments/boundary-lab.html'),
        }
        portal=(ROOT/'app/index.html').read_text(encoding='utf-8')
        for name in scenes:
            self.assertIn(f'href="{name}"',portal)
        for name, targets in scenes.items():
            page=ROOT/'app'/name
            html=page.read_text(encoding='utf-8')
            self.assertIn('href="assets/scenes.css"',html)
            self.assertIn('<a class="skip-link" href="#main-content">',html)
            self.assertIn('<main id="main-content">',html)
            self.assertTrue((ROOT/'app/assets/scenes.css').is_file())
            if name == 'calibration.html':
                self.assertEqual(html.count('<script>'),1)
                self.assertEqual(html.count('</script>'),1)
            else:
                self.assertNotRegex(html,r'<script\b',name)
            for target in targets:
                self.assertIn(f'href="{target}"',html)
            for target in re.findall(r'(?:href|src)="([^"]+)"',html):
                if not target.startswith(('http:','https:','#','mailto:')):
                    self.assertTrue((page.parent/target.split('#',1)[0]).is_file(),f'{name}: {target}')
        self.assertIn('No physical calibration protocol or calibrated apparatus is represented',(ROOT/'app/calibration.html').read_text())
        calibration=(ROOT/'app/calibration.html').read_text(encoding='utf-8')
        self.assertIn('Physical calibration remains unverified.',calibration)
        self.assertIn('No microphone, recording, response storage, or network is used.',calibration)
        self.assertIn('do not establish actual output, channel routing, SPL, calibrated output, hearing safety',calibration)
        self.assertIn('href="external-reference.html"',portal)
        self.assertIn('aria-label="Service access B-00"',portal)
        css=(ROOT/'app/assets/scenes.css').read_text(encoding='utf-8')
        self.assertIn('font-family: var(--brand-font)',css)
        self.assertIn('min-height: 44px',css)
        self.assertNotRegex(css,r'@import\b|https?://')
    def test_induction_is_offline_and_explains_the_safe_path(self):
        page=(ROOT/'app/induction.html').read_text(encoding='utf-8')
        self.assertNotRegex(page,r'<script\b')
        self.assertNotRegex(page,r'(?i)Janitor|shift notes')
        for phrase in ('Department equipment guidance','no-audio path','18% digital gain','not SPL','Left ear only','Right ear only','external EQ','spatial audio','STOP','Reset settings','Skip response','downloads a local JSON file','Clear observations','Unclear'):
            self.assertIn(phrase.casefold(),page.casefold())
    def test_custodial_access_stays_discreet_and_preserves_notes(self):
        portal=(ROOT/'app/index.html').read_text(encoding='utf-8')
        navigation=portal.split('</nav>',1)[0]
        self.assertIn('aria-label="Service access B-00"',portal)
        self.assertNotIn('custodial/closet.html',navigation)
        closet=(ROOT/'app/custodial/closet.html').read_text(encoding='utf-8')
        self.assertIn('href="../assets/identity.css"',closet)
        self.assertIn('href="../assets/custodial.css"',closet)
        self.assertIn('src="../assets/limen-custodial.png"',closet)
        self.assertTrue((ROOT/'app/assets/limen-custodial.png').is_file())
        door_link=re.search(r'<a href="shift-notes\.html" class="door-link" aria-label="[^"]+" tabindex="0">(.*?)</a>',closet,re.S)
        self.assertIsNotNone(door_link)
        self.assertIn('class="door-hit"',door_link.group(1))
        notes=(ROOT/'app/custodial/shift-notes.html').read_text(encoding='utf-8')
        self.assertEqual(notes.count('<article>'),8)
        for number in range(1,9):
            self.assertIn(f'Shift note {number:03d}',notes)
    def test_brand_publication_links_are_local_and_styles_are_separate(self):
        for path in ('observations/OBS-0001.html','observations/OBS-0002.html','observations/OBS-0003.html','observations/OBS-0004.html','observations/OBS-0008.html','observations/OBS-0009.html','reassurance/PR-0001.html','brand-standards.html','external-reference.html','custodial/closet.html','custodial/shift-notes.html'):
            page=ROOT/'app'/path
            html=page.read_text(encoding='utf-8')
            self.assertNotRegex(html,r'<style\b|\sstyle=',path)
            for target in re.findall(r'(?:href|src)="([^"]+)"',html):
                if target.startswith(('http:','https:','#','mailto:')):
                    continue
                self.assertTrue((page.parent/target.split('#',1)[0]).is_file(),f'{path}: {target}')
        dispatch=(ROOT/'app/observations/OBS-0008.html').read_text(encoding='utf-8')
        self.assertIn('LIMEN RESEARCH / OBS-0008',dispatch)
        self.assertIn('Awaiting Public Reassurance',dispatch)
        dispatch9=(ROOT/'app/observations/OBS-0009.html').read_text(encoding='utf-8')
        self.assertIn('LIMEN RESEARCH / OBS-0009',dispatch9)
        self.assertIn('Awaiting Public Reassurance',dispatch9)
        report9=(ROOT/'reports/observations/OBS-0009.md').read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)',report9):
            if target.startswith(('http:','https:')):
                continue
            self.assertTrue((ROOT/'reports/observations'/target).is_file(),target)
    def test_publication_identities_and_history(self):
        research=(ROOT/'reports/observations/OBS-0004.md').read_text(encoding='utf-8')
        reassurance=(ROOT/'reports/reassurance/PR-0001.md').read_text(encoding='utf-8')
        historical=(ROOT/'reports/observations/OBS-0003.md').read_text(encoding='utf-8')
        self.assertIn('Published by:** LIMEN Research',research)
        self.assertIn('Published by:** Department of Public Reassurance',reassurance)
        self.assertIn('OBS-0004',reassurance)
        self.assertIn('Facility Readiness Requalified; Human Listening Remains Unmeasured',historical)
        self.assertIn('2026-12-13',historical)
        self.assertIn('470cdec50df5cbc38bf0ac6ef00347c7adc8c951',historical)
        self.assertIn('48974958003',historical)
        self.assertIn('NONE — NO HUMAN DATA',historical)
        self.assertNotIn('Explanatory Labels Reassigned',historical)
        self.assertNotIn('— FICTION',historical)
        self.assertNotIn('— FACTUAL ACCOUNT',historical)
        self.assertNotIn('— UNEMBELLISHED FACTS',historical)
        digest=(ROOT/'app/observations/OBS-0003.html').read_text(encoding='utf-8')
        self.assertIn('DEPARTMENT OF OBSERVATIONS / OBS-0003',digest)
        self.assertIn('13 December 2026',digest)
        self.assertNotIn('github.com',digest.lower())
        policy=(ROOT/'docs/RELEASE-OBSERVATORY.md').read_text(encoding='utf-8')
        self.assertIn('PR-####',policy)
        self.assertIn('independent and optional',policy)
        self.assertIn('leave the ledger silent',policy)
        self.assertNotIn('Awaiting Public Reassurance',policy)
        self.assertTrue((ROOT/'reports/reassurance/TEMPLATE.md').is_file())
        self.assertIn('PR-0001',(ROOT/'CHANGELOG.md').read_text(encoding='utf-8'))
    def test_release_documents_remain_off_public_pages(self):
        for number in ('0005','0006','0007'):
            page=(ROOT/f'app/observations/OBS-{number}.html').read_text(encoding='utf-8')
            self.assertNotIn('github.com',page.lower())
            self.assertTrue((ROOT/f'reports/observations/OBS-{number}.md').is_file())
    def test_commissioning_notice_is_candid(self):
        report=(ROOT/'reports/observations/OBS-0002.md').read_text()
        self.assertIn('NOT DEPLOYED', report)
        self.assertIn('Public Reassurance', report)
        self.assertIn('NO HUMAN DATA', report)
        self.assertIn('actions/configure-pages@v5', report)

    def test_release_record(self):
        self.assertIn('Scientific observations',(ROOT/'reports/observations/OBS-0001.md').read_text())
        self.assertIn('0.1.0',(ROOT/'CHANGELOG.md').read_text())

    def test_obs0010_evidence_links_are_local_and_well_quoted(self):
        page=ROOT/'app/observations/OBS-0010.html'
        html=page.read_text(encoding='utf-8')
        self.assertNotIn(r'href=\"',html)
        self.assertNotIn(r'src=\"',html)
        for target in re.findall(r'(?:href|src)="([^"]+)"',html):
            if not target.startswith(('http:','https:','#','mailto:')):
                self.assertTrue((page.parent/target.split('#',1)[0]).is_file(),target)
    def test_custodial_return_links_are_local_and_preserve_access(self):
        closet=(ROOT/'app/custodial/closet.html').read_text(encoding='utf-8')
        notes=(ROOT/'app/custodial/shift-notes.html').read_text(encoding='utf-8')
        self.assertIn('href="../index.html#reception">Return to Reception</a>',closet)
        self.assertIn('href="../index.html#reception">← RETURN TO RECEPTION</a>',notes)
        self.assertIn('href="closet.html">← BACK TO SERVICE CORRIDOR</a>',notes)
        self.assertIn('href="closet.html">Back through the service door</a>',notes)
        self.assertIn('class="door-hit"',closet)
        self.assertEqual(notes.count('<article>'),8)
        css=(ROOT/'app/assets/custodial.css').read_text(encoding='utf-8')
        self.assertIn('min-height:44px',css)
        self.assertIn('@media(prefers-reduced-motion:reduce)',css)
        self.assertIn('animation:none;translate:none',css)

    def test_reception_keeps_fictional_context_external(self):
        portal=(ROOT/'app/index.html').read_text(encoding='utf-8')
        footer=portal.split('<footer class="footer">',1)[1].split('</footer>',1)[0]
        self.assertIn('Reception works without a network connection.',footer)
        self.assertIn('The site does not track your visit.',footer)
        self.assertNotIn('subjective effects',footer.lower())
        self.assertNotIn('fiction',portal.lower())
        self.assertIn('abstract-checked',portal)
        self.assertIn('Press STOP if any experience causes discomfort.',portal)
        research_page=(ROOT/'app/research.html').read_text(encoding='utf-8')
        self.assertIn('observed stimulus properties',research_page)
        self.assertIn('reported experience',research_page)
        self.assertIn('unresolved interpretation',research_page)
        self.assertIn('not evidence that any particular subjective effect',research_page)
        self.assertIn('href="external-reference.html"',portal)
        external=(ROOT/'app/external-reference.html').read_text(encoding='utf-8')
        self.assertIn('The institution around them',external)
        self.assertIn('is a fictional setting for exploration',external)
    def test_public_app_keeps_repository_dockets_on_external_reference(self):
        external=ROOT/'app/external-reference.html'
        self.assertIn('github.com/Geeboh/LIMEN',external.read_text(encoding='utf-8'))
        forbidden=re.compile(r'(?i)github\.com|github\.io|\bgithub\b|\brepository\b|source package|source code|source revision|implementation source commit|working tree|worktree|git history|build metadata|\bcommit(?: id| hash)?\b|\brevision(?: id)?\b|evidence docket|research release trace|\bworkflow\b|reports/observations|CHANGELOG\.md|PROJECT_STATE\.md|python3 tools/|node --check|HTTP 200')
        forbidden_observation=re.compile(r'(?i)<code>[0-9a-f]{7,40}</code>|\bJanitor\b|<h[1-6][^>]*>[^<]*\breactions?\b|\b(?:runtime tests?|unit tests?|validator|validation|headless|WebKit|Actions? run|repository|worktree|working tree|commit(?:ted)?|revision|software work|source code|reproducible documentation|technical changelog|offline-first|JavaScript|script)\b|\b(?:B-00|Shift Notes)\b|(?:app|atlas|tests|tools|docs)/')
        for page in sorted((ROOT/'app').rglob('*.html')):
            if page==external or (page.parent.name=='observations' and page.name=='OBS-0010.html'):
                continue
            with self.subTest(page=page.relative_to(ROOT)):
                source=page.read_text(encoding='utf-8')
                self.assertNotRegex(source,forbidden)
                if page.parent.name=='observations':
                    self.assertNotRegex(source,forbidden_observation)
if __name__=='__main__': unittest.main()
