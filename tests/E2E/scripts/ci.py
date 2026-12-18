#!/usr/bin/env python3
"""Run the opt-in browser scope and retain only redacted CI evidence."""
import hashlib
import html
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.parse
import uuid
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
RUNTIME = Path(os.environ['E2E_RUNTIME'])
EVIDENCE = Path(os.environ['E2E_EVIDENCE'])
ENV_FILE = Path(os.environ['E2E_ENV_FILE'])


def values():
    if not ENV_FILE.exists():
        return {}
    return dict(line.split('=', 1) for line in ENV_FILE.read_text().splitlines()
                if '=' in line and not line.startswith('#'))


def redact(text):
    secrets = [v for k, v in values().items() if 'PASSWORD' in k]
    secrets.append(os.environ.get('TESTRIGOR_API_KEY', ''))
    for secret in filter(None, secrets):
        for form in {secret, html.escape(secret), urllib.parse.quote(secret, safe='')}:
            text = text.replace(form, '[REDACTED]')
    return text


def capture(command):
    return subprocess.check_output(command, cwd=ROOT, text=True,
                                   stderr=subprocess.DEVNULL, timeout=40).strip()


def save(name, value):
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / name).write_text(redact(value), encoding='utf-8')


def junit_is_clean(report, expected):
    try:
        junit = ET.parse(report).getroot()
        cases = list(junit.iter('testcase'))
        if junit.tag not in {'testsuites', 'testsuite'} or expected <= 0 or len(cases) != expected:
            return False
        if any(list(junit.iter(tag)) for tag in ('failure', 'error', 'skipped')):
            return False
        for suite in junit.iter():
            if suite.tag not in {'testsuites', 'testsuite'}:
                continue
            if any(int(suite.get(key, '0')) != 0 for key in ('failures', 'errors', 'skipped')):
                return False
            if 'tests' in suite.attrib and int(suite.get('tests')) != len(list(suite.iter('testcase'))):
                return False
        unsuccessful = {'failure', 'failed', 'error', 'skipped', 'disabled',
                        'canceled', 'cancelled', 'notrun', 'aborted'}
        return not any(case.get('status', '').strip().lower() in unsuccessful for case in cases)
    except (ET.ParseError, ValueError):
        return False


def run():
    suite = os.environ['TESTRIGOR_SUITE_ID']
    if not suite.isalnum() or not os.environ.get('TESTRIGOR_API_KEY'):
        raise RuntimeError('Missing or invalid suite configuration')
    # Refuse an active/unknown suite instead of cancelling another client's run.
    probe = '''(async()=>{const r=await fetch(
      'https://app.testrigor.com/api/v1/apps/'+process.env.TESTRIGOR_SUITE_ID+'/status',
      {headers:{'auth-token':process.env.TESTRIGOR_API_KEY,Accept:'application/json'},
       signal:AbortSignal.timeout(30000)});
      if(!r.ok)process.exit(2);console.log(JSON.stringify({status:(await r.json()).status}));
      })().catch(()=>process.exit(3));'''
    status = json.loads(capture(['node', '-e', probe]))['status']
    if str(status).lower() not in {'finished', 'failed', 'cancelled', 'canceled', '200', '230', '229'}:
        raise RuntimeError('Suite active or status unknown; coordinate with its owner')
    local = values()
    for key, value in local.items():
        if 'PASSWORD' in key:
            print('::add-mask::' + value, flush=True)
    RUNTIME.mkdir(parents=True, exist_ok=True)
    variable_file = RUNTIME / 'browser-variables.json'
    variable_file.write_text(json.dumps({'e2eUsername': local['E2E_ADMIN_USER'],
                                        'e2ePassword': local['E2E_ADMIN_PASSWORD']}))
    variable_file.chmod(0o600)
    sha = capture(['git', 'rev-parse', 'HEAD'])
    if sha != os.environ['E2E_COMMIT']:
        raise RuntimeError('Checkout and requested source differ')
    container = json.loads(capture(['docker', 'inspect', 'suitecrm-e2e-app-1', '--format',
        '{"image":"{{.Image}}","id":"{{.Id}}","started_at":"{{.State.StartedAt}}"}']))
    files = list((ROOT / 'tests/E2E').rglob('*')) + [ROOT / '.github/workflows/e2e-tests.yml']
    hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in files if p.is_file() and p.name != '.env'
              and not any(part in {'.runtime', '.secrets', '__pycache__'} for part in p.parts)}
    save('metadata.json', json.dumps({'source_sha': sha, 'harness_sha': sha,
        'harness_hashes': hashes, 'suite_id': suite, 'container': container,
        'cli': capture(['testrigor', '--version']), 'url': 'http://localhost:8097',
        'pre_run_status': status, 'settings_file': None, 'explicit_mutations': False,
        'retry_setting': 'must be disabled in the designated suite'}, indent=2))
    # A fresh destination prevents an earlier report from passing a new execution.
    report = RUNTIME / ('junit-' + uuid.uuid4().hex + '.xml')
    command = ['testrigor', 'test-suite', 'run', suite, '--localhost',
        '--url', 'http://localhost:8097', '--test-cases-path', 'tests/E2E/test-cases/**/*.yaml',
        '--rules-path', 'tests/E2E/rules/*.txt', '--variables-path', str(variable_file),
        '--labels', 'suitecrm-phase4',
        '--branch', os.environ['E2E_BRANCH'], '--commit', sha,
        '--junit-report-save-path', str(report)]
    with (EVIDENCE / 'cli.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
        for line in process.stdout:
            line = redact(line)
            log.write(line)
            log.flush()
            print(line, end='', flush=True)
        result = process.wait()
    save('exit-code.json', json.dumps({'cli_exit_code': result}))
    if not report.exists():
        return result or 1
    save('junit.xml', report.read_text(encoding='utf-8'))
    expected = len(list((ROOT / 'tests/E2E/test-cases').rglob('*.yaml')))
    return result or (0 if junit_is_clean(report, expected) else 1)


def collect():
    # Upload this directory only, never the runtime/credentials/configuration.
    installer = RUNTIME / 'install.log'
    if installer.exists():
        save('install.log', installer.read_text(encoding='utf-8', errors='replace'))
    if ENV_FILE.exists():
        process = subprocess.run(['bash', 'tests/E2E/scripts/install-suitecrm.sh', 'logs'],
            cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding='utf-8', errors='replace', timeout=60)
        save('containers.log', process.stdout)


if __name__ == '__main__':
    try:
        if sys.argv[1:] == ['run']:
            sys.exit(run())
        if sys.argv[1:] == ['collect']:
            collect()
        else:
            raise RuntimeError('Usage: ci.py run|collect')
    except Exception as error:
        # HTTP/subprocess exceptions may embed sensitive request or output data.
        save('harness-error.txt', type(error).__name__ + ': CI harness failed; inspect redacted evidence.\n')
        print('CI harness failed; inspect redacted evidence.', file=sys.stderr)
        sys.exit(1)
