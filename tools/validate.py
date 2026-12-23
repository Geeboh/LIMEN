#!/usr/bin/env python3
"""Offline standard-library validation of a LIMEN bootstrap checkout."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
errors=[]
def check(ok, msg):
    print(('OK   ' if ok else 'FAIL ')+msg)
    if not ok: errors.append(msg)

atlas=json.loads((ROOT/'atlas/phenomena.json').read_text(encoding='utf-8'))
bib=json.loads((ROOT/'atlas/bibliography.json').read_text(encoding='utf-8'))
registry=json.loads((ROOT/'atlas/experiment-registry.json').read_text(encoding='utf-8'))
items=atlas['phenomena']; sources=bib['sources']; entries=registry['experiments']
source_by_id={x['id']:x for x in sources}; source_ids=set(source_by_id); ids=[x['id'] for x in items]
check(len(items)>=100, f'Catalogue contains {len(items)} phenomena')
check(len(ids)==len(set(ids)), 'Phenomenon IDs unique')
check(all(re.fullmatch(r'P-\d{4}',i) for i in ids),'Phenomenon IDs have stable P-#### form')
check(len(source_ids)==len(sources),'Bibliography source IDs unique')
check(all(all(s in source_ids for s in x['source_ids']) for x in items),'Phenomena link only known bibliography sources')
check(all(x['evidence_status']!='abstract_checked' or x['source_ids'] for x in items),'Checked phenomena have cited sources')
check(all(x['evidence_status'] in ('abstract_checked','review_queue','full_text_checked') for x in items),'No unsupported evidence-status promotion in bootstrap')
check(all(x['evidence_status']!='full_text_checked' or any(source_by_id[s]['verification']=='full_text_checked' for s in x['source_ids']) for x in items),'Full-text checked phenomena cite a full-text checked source')
check(all(x.get('source_ids') is not None for x in entries),'Registry source metadata present')
check(all(all(s in source_ids for s in x['source_ids']) for x in entries),'Experiment registry source IDs valid')
schema=json.loads((ROOT/'atlas/experiment.schema.json').read_text(encoding='utf-8'))
contract_schema=schema.get('properties',{}).get('experiments',{}).get('items',{}).get('properties',{}).get('primitive_contracts',{}).get('items',{})
contract_required={'contract_version','phenomenon_id','source_ids','evidence_status','physical_stimulus','subjective_outcome','controls','confounds','device','safety','calibration','reproducibility','failure','interaction_compatibility','lifecycle'}
contract_lists=[x.get('primitive_contracts',[]) for x in entries]
contracts=[contract for rows in contract_lists if isinstance(rows,list) for contract in rows if isinstance(contract,dict)]
phenomenon_by_id={x['id']:x for x in items}
check(set(contract_schema.get('required',[]))==contract_required,'Primitive contract schema covers required evidence and interface fields')
check(all(isinstance(rows,list) for rows in contract_lists),'Primitive contracts use optional registry arrays')
check(all(not isinstance(rows,list) or all(isinstance(contract,dict) for contract in rows) for rows in contract_lists),'Primitive contract arrays contain objects')
check(all(contract_required.issubset(x) for x in contracts),'Primitive contracts contain every required field')
contract_ids=[x.get('phenomenon_id') for x in contracts]
check(len(contract_ids)==len(set(contract_ids)),'Primitive contracts use unique phenomenon IDs')
check(all(isinstance(pid,str) and pid in phenomenon_by_id for pid in contract_ids),'Primitive contracts map to stable atlas IDs')
check(all(isinstance(x.get('source_ids'),list) and set(x['source_ids']).issubset(source_ids) for x in contracts),'Primitive contract sources are valid')
check(all(x['evidence_status']==phenomenon_by_id[x['phenomenon_id']]['evidence_status'] for x in contracts if x.get('phenomenon_id') in phenomenon_by_id),'Primitive contracts do not promote atlas evidence')
check('P-0008' not in contract_ids,'Blocked P-0008 has no primitive implementation')
check(all((ROOT/x['entry']).is_file() for x in entries if x['entry']),'Registry entrypoint files exist')
app=ROOT/'app'
for rel in ('index.html','research.html','experiments.html','calibration.html','archives.html','brand-standards.html','external-reference.html','assets/identity.css','assets/scenes.css','assets/brand-standards.css','assets/external-reference.css','assets/observation.css','assets/custodial.css','assets/limen-custodial.png','assets/limen-impossible-threshold.svg','assets/limen-impossible-threshold--mono-light.svg','assets/limen-impossible-threshold--mono-dark.svg','assets/limen-impossible-threshold--utility.svg','assets/limen-impossible-threshold--two-tone.svg','assets/limen-reception.webp','assets/atlas-seed.js','experiments/phonoma-lab.html','experiments/boundary-lab.html','observations/OBS-0001.html','observations/OBS-0002.html','observations/OBS-0003.html','observations/OBS-0004.html','observations/OBS-0005.html','observations/OBS-0006.html','observations/OBS-0007.html','observations/OBS-0008.html','reassurance/PR-0001.html','custodial/closet.html','custodial/shift-notes.html'):
    check((app/rel).is_file(),f'Site asset {rel}')
check((app/'observations/OBS-0009.html').is_file(),'Site asset observations/OBS-0009.html')
check((app/'observations/OBS-0010.html').is_file(),'Site asset observations/OBS-0010.html')
check((app/'induction.html').is_file(),'Site asset induction.html')
check((app/'experiments/visual-lab.html').is_file(),'Site asset experiments/visual-lab.html')
obs_page=app/'observations/OBS-0010.html'
obs_html=obs_page.read_text(encoding='utf-8')
check(r'href=\"' not in obs_html and r'src=\"' not in obs_html,'OBS-0010 href/src attributes use valid quotes')
for target in re.findall(r'(?:href|src)="([^"]+)"',obs_html):
    if not target.startswith(('http:','https:','#','mailto:')):
        check((obs_page.parent/target.split('#',1)[0]).is_file(),f'OBS-0010 local target exists: {target}')
for rel in ('activity.html','assets/activity.css','assets/laundry-line-doodle.svg','assets/limen-research.webp','assets/limen-experiments.webp','assets/limen-calibration.webp','assets/limen-archives.webp'):
    check((app/rel).is_file(),f'Site asset {rel}')
for rel in ('data/activity-board.json','tools/activity-board-template.html','tools/build_activity.py','tools/pages-manifest.txt'):
    check((ROOT/rel).is_file(),f'Activity Board source or Pages manifest {rel}')
check((ROOT/'reports/observations/OBS-0009.md').is_file(),'Research report reports/observations/OBS-0009.md')
check((ROOT/'reports/observations/OBS-0010.md').is_file(),'Research report reports/observations/OBS-0010.md')
portal=(app/'index.html').read_text(encoding='utf-8')
for phrase in ('WE BUILD THE PLACES BETWEEN PLACES.','Reality is not the medium. The discrepancy is.','DEPARTMENT OF PERCEPTUAL DISCREPANCIES'):
    check(phrase in portal,'Required branding '+phrase[:26])
check(all('https://cdn.' not in p.read_text(encoding='utf-8') for p in app.rglob('*.html')),'No direct CDN dependencies in HTML')
scene_edges={
    'research.html':('index.html','experiments/phonoma-lab.html','experiments/boundary-lab.html','observations/OBS-0010.html'),
    'experiments.html':('index.html','experiments/phonoma-lab.html','experiments/boundary-lab.html','observations/OBS-0010.html'),
    'calibration.html':('index.html','experiments.html','research.html','observations/OBS-0010.html'),
    'archives.html':('index.html','observations/OBS-0001.html','observations/OBS-0010.html','reassurance/PR-0001.html'),
    'induction.html':('index.html','experiments.html','calibration.html','research.html','experiments/phonoma-lab.html','experiments/boundary-lab.html'),
}
for name, targets in scene_edges.items():
    page=(app/name).read_text(encoding='utf-8')
    for target in targets:
        check(f'href="{target}"' in page,f'{name} links to {target}')
    check('href="assets/scenes.css"' in page and (app/'assets/scenes.css').is_file(),f'{name} uses shared local scene CSS')
    if name == 'calibration.html':
        check(page.count('<script>') == 1 and page.count('</script>') == 1, f'{name} has one local inline script')
    else:
        check(not re.search(r'<script\b', page, re.I), f'{name} remains static HTML')
    for target in re.findall(r'(?:href|src)="([^"]+)"',page):
        if not target.startswith(('http:','https:','#','mailto:')):
            check((app/target.split('#',1)[0]).is_file(),f'{name} local target exists: {target}')
scene_css=(app/'assets/scenes.css').read_text(encoding='utf-8')
check(not re.search(r'@import\b|https?://',scene_css,re.I),'Shared scene CSS has no remote imports or URLs')
proc=subprocess.run([sys.executable,str(ROOT/'tools/sync_navigation.py'),'--check'],capture_output=True,text=True)
check(proc.returncode==0,'Static facility navigation matches Reception '+proc.stderr.strip())
proc=subprocess.run([sys.executable,str(ROOT/'tools/sync_atlas.py'),'--check'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
check(proc.returncode==0,proc.stdout.strip())
proc=subprocess.run([sys.executable,str(ROOT/'tools/build_brand_variants.py'),'--check'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
check(proc.returncode==0,'Brand SVG variants '+proc.stdout.strip())
try:
    import PIL
    print('INFO Pillow available, not required at runtime')
except ImportError:
    pass
node=subprocess.run(['sh','-c','command -v node'],capture_output=True,text=True)
if node.returncode==0:
    for js in app.rglob('*.js'):
        proc=subprocess.run(['node','--check',str(js)],capture_output=True,text=True)
        check(proc.returncode==0,f'JS syntax {js.relative_to(ROOT)} '+(proc.stderr[:250] if proc.returncode else ''))
else:
    print('SKIP Node unavailable, JS syntax check pending')
print(f'\nResult: {"PASS" if not errors else "FAIL"}; {len(errors)} problems; no claim about perceptual outcomes.')
sys.exit(1 if errors else 0)
