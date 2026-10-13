"""Evaluate one externally prepared disposable case environment; no installation or repair."""
import argparse,json,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('case',choices=['S1','B2-F1','B2-W1'])
p.add_argument('--phase',choices=['baseline','changed','rollback'],required=True)
a=p.parse_args()
root=Path(__file__).resolve().parent
paths={'S1':'evaluators/starlette/test_testclient.py','B2-F1':'evaluators/test_flask_werkzeug_import.py','B2-W1':'evaluators/wandb_import.py'}
cmd=[sys.executable,'-I']
if a.case=='B2-W1':cmd += [str(root/paths[a.case])]
else:
    cmd += ['-m','pytest',str(root/paths[a.case]),'-q','-p','no:cacheprovider']
    if a.case=='S1':cmd += ['--disable-warnings'] + (['--maxfail=3'] if a.phase=='changed' else [])
r=subprocess.run(cmd,cwd=root,text=True,capture_output=True,timeout=300)
expected={'S1':"unexpected keyword argument 'app'",'B2-F1':"cannot import name 'url_quote'",'B2-W1':'VersionError'}
text=r.stdout+r.stderr
ok=(r.returncode==1 and expected[a.case] in text) if a.phase=='changed' else r.returncode==0
print(json.dumps({'case':a.case,'phase':a.phase,'observed_exit':r.returncode,'expected_observation_matched':ok,'formal_week2_runs':0},indent=2))
if not ok:print(text)
sys.exit(0 if ok else 1)
