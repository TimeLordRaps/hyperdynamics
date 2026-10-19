"""Bounded streaming full-suite validation. Local evidence, not a VSTD receipt."""
import hashlib
import importlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone


def main():
    root = Path(__file__).resolve().parent
    identity = Path(subprocess.check_output(['git','-C',str(root),'rev-parse','--show-toplevel'], text=True).strip()).resolve()
    if identity != root:
        raise SystemExit('repository identity mismatch')
    if sys.version_info < (3, 12):
        raise SystemExit('validation requires Python 3.12+ for named slow-test durations')
    descriptor = json.loads((root/'FIELD.json').read_text(encoding='utf-8'))
    module = importlib.import_module(descriptor['module'])
    if Path(module.__file__).resolve() != root/(descriptor['module']+'.py'):
        raise SystemExit('module resolves outside this repository')
    missing = [name for name in descriptor['exports'] if not hasattr(module,name)]
    if missing:
        raise SystemExit('unbound field exports: '+repr(missing))
    command = [sys.executable, '-u', '-m', 'unittest', 'discover', '-s', 'tests', '-v', '--durations', '10']
    print('FULL SUITE '+descriptor['field_id']+'; overall deadline=20 seconds; no per-test isolation',flush=True)
    started=time.monotonic()
    child=subprocess.Popen(command,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
    lines=[]
    def stream():
        for line in child.stdout:
            line=line.replace(str(root),'.').replace(root.as_posix(),'.')
            lines.append(line)
            print(line,end='',flush=True)
    reader=threading.Thread(target=stream,daemon=True)
    reader.start()
    timed_out=False
    try:
        code=child.wait(timeout=20)
    except subprocess.TimeoutExpired:
        timed_out=True
        child.kill()
        code=child.wait(timeout=5)
        print('DEADLINE: owned test process terminated; child jobs are not supported by this suite',flush=True)
    reader.join(timeout=5)
    if reader.is_alive():
        raise SystemExit('log stream did not close; validation remains UNKNOWN')
    log=''.join(lines)
    suite=re.search(r'Ran (\d+) tests? in',log)
    branch=subprocess.check_output(['git','-C',str(root),'branch','--show-current'],text=True).strip()
    revision=subprocess.run(['git','-C',str(root),'rev-parse','--verify','HEAD'],capture_output=True,text=True)
    selected=[root/(descriptor['module']+'.py'), root/'FIELD.json', root/'validate.py',root/'README.md',root/'FIELD_SPEC.md',root/'PROVENANCE.md']+sorted((root/'tests').glob('*.py'))
    hashes={path.relative_to(root).as_posix():hashlib.sha256(path.read_bytes()).hexdigest() for path in selected}
    receipt={'field_id':descriptor['field_id'],'recorded_at':datetime.now(timezone.utc).isoformat(),
             'claim':'The full current local finite-frame test suite and field export bindings pass.',
             'classification':'FRAME','result':'PASS' if code==0 and suite and not timed_out else 'FAIL',
             'branch':branch,'head':revision.stdout.strip() if revision.returncode==0 else 'UNBORN',
             'python':platform.python_version(),'operating_system':platform.system(),
             'command':['python','-u','-m','unittest','discover','-s','tests','-v','--durations','10'],
             'tests_run':int(suite.group(1)) if suite else None,'exit_code':code,'deadline_seconds':20,
             'elapsed_seconds':round(time.monotonic()-started,6),'timed_out':timed_out,
             'owned_process_terminated':child.poll() is not None,'file_sha256':hashes,
             'exclusions':['No per-test process isolation or hung-test stack capture.',
                           'Finite examples do not establish native grounding, universal validity, or empirical truth.',
                           'Local evidence is not a Verifier Standard receipt or conformance result.'],
             'unrun_checks':[{'check':'Verifier v2 contract and ClaimGarden publication', 'category':'EXTERNAL_SERVICE_BOUNDARY',
                              'reason':'This runner has no external contract/deployment action; Hyperstratum integration records those separately.'}]}
    (root/'validation').mkdir(exist_ok=True)
    (root/'validation'/'latest.log').write_text(log,encoding='utf-8')
    (root/'validation'/'latest.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('LOCAL EVIDENCE '+receipt['result']+'; tests='+str(receipt['tests_run']),flush=True)
    return 0 if receipt['result']=='PASS' else 1


if __name__=='__main__':
    raise SystemExit(main())
