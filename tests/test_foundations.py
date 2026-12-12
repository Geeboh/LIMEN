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
    def test_required_signage(self):
        html=(ROOT/'app/index.html').read_text()
        for s in ('WE BUILD THE PLACES BETWEEN PLACES.','Reality is not the medium. The discrepancy is.','DEPARTMENT OF PERCEPTUAL DISCREPANCIES','WELCOME TO LIMEN.','You are here.','We are still determining where that is.'):
            self.assertIn(s,html)
    def test_no_external_runtime_js(self):
        for p in (ROOT/'app').rglob('*.html'):
            html=p.read_text()
            self.assertNotRegex(html,r'<script\s[^>]*src=["\']https?://',p.name)
    def test_links_in_index(self):
        html=(ROOT/'app/index.html').read_text()
        for path in ('experiments/phonoma-lab.html','experiments/boundary-lab.html','observations/OBS-0001.html','observations/OBS-0002.html','observations/OBS-0003.html','observations/OBS-0005.html'):
            self.assertIn('href="'+path+'"',html)
            self.assertTrue((ROOT/'app'/path).is_file(),path)
    def test_commissioning_notice_is_candid(self):
        report=(ROOT/'reports/observations/OBS-0002.md').read_text()
        self.assertIn('NOT DEPLOYED', report)
        self.assertIn('Public Reassurance', report)
        self.assertIn('NO HUMAN DATA', report)
        self.assertIn('actions/configure-pages@v5', report)

    def test_release_record(self):
        self.assertIn('Scientific observations',(ROOT/'reports/observations/OBS-0001.md').read_text())
        self.assertIn('0.1.0',(ROOT/'CHANGELOG.md').read_text())

if __name__=='__main__': unittest.main()
