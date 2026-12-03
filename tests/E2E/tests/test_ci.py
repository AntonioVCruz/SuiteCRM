"""Offline regression tests for the optional browser CI runner.

This file is part of SuiteCRM and is distributed under the terms in LICENSE.txt.
Run from the repository root with:
    python3 -m unittest discover -s tests/E2E/tests -v
"""
import contextlib
import html
import importlib.util
import io
import json
import os
from pathlib import Path
import runpy
import socket
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import urllib.parse
import xml.etree.ElementTree as ET


RUNNER = Path(__file__).resolve().parents[1] / 'scripts' / 'ci.py'
TOKEN = 'fixture-token+&/<"'
PASSWORD = 'fixture-password+&/<"'
DB_PASSWORD = 'fixture-database-password'
COMMIT = 'a' * 40


def junit(count=2, marker=None, status=None, summary=None):
    """Create reports independently of the runner's parsing logic."""
    root = ET.Element('testsuites')
    suite = ET.SubElement(root, 'testsuite', tests=str(count))
    for index in range(count):
        case = ET.SubElement(suite, 'testcase', name=f'case-{index}')
        if status:
            case.set('status', status)
        if index == 0 and marker:
            ET.SubElement(case, marker)
    if summary:
        suite.attrib.update(summary)
    return ET.tostring(root, encoding='unicode')


class CiRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='suitecrm-ci-test-')
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.runtime = self.work / 'runtime'
        self.evidence = self.work / 'evidence'
        self.env_file = self.runtime / 'local.env'
        self.runtime.mkdir()
        self.env_file.write_text(
            f'E2E_ADMIN_USER=fixture_admin\nE2E_ADMIN_PASSWORD={PASSWORD}\n'
            f'E2E_DB_PASSWORD={DB_PASSWORD}\n', encoding='utf-8')
        self.environment = {
            'E2E_RUNTIME': str(self.runtime),
            'E2E_EVIDENCE': str(self.evidence),
            'E2E_ENV_FILE': str(self.env_file),
            'TESTRIGOR_SUITE_ID': 'fixtureSuite',
            'TESTRIGOR_API_KEY': TOKEN,
            'E2E_BRANCH': 'fixture',
            'E2E_COMMIT': COMMIT,
        }
        self.start_patch(patch.dict(os.environ, self.environment, clear=True))
        spec = importlib.util.spec_from_file_location('suitecrm_ci_test', RUNNER)
        self.ci = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.ci)
        self.ci.ROOT = self.work / 'repository'
        cases = self.ci.ROOT / 'tests' / 'E2E' / 'test-cases'
        (cases / 'guides').mkdir(parents=True)
        (cases / 'main.yaml').write_text('customSteps: |\n  click "Save"\n')
        (cases / 'guides' / 'guide.yaml').write_text(
            'customSteps: |\n  click "Cancel"\n')
        workflow = self.ci.ROOT / '.github' / 'workflows' / 'e2e-tests.yml'
        workflow.parent.mkdir(parents=True)
        workflow.write_text('name: Fixture\n')
        self.status = 'Finished'
        self.cli_exit = 0
        self.report = junit()
        self.cli_output = 'Fixture CLI output\n'
        self.invocations = []
        self.stdout = io.StringIO()
        # Real commands and connections are forbidden, even if a stub is missed.
        self.start_patch(patch.object(subprocess, 'check_output',
                                     side_effect=AssertionError('Unexpected command')))
        self.start_patch(patch.object(socket.socket, 'connect',
                                     side_effect=AssertionError('Unexpected network access')))
        self.start_patch(patch.object(self.ci, 'capture', side_effect=self.capture))
        self.start_patch(patch.object(self.ci.subprocess, 'Popen',
                                     side_effect=self.launch_cli))

    def start_patch(self, patcher):
        value = patcher.start()
        self.addCleanup(patcher.stop)
        return value

    def capture(self, command):
        if command[0] == 'node':
            return json.dumps({'status': self.status})
        if command[0] == 'git':
            return COMMIT
        if command[0] == 'docker':
            return json.dumps({'image': 'fixture-image'})
        if command[0] == 'testrigor':
            return '3.0.0'
        raise AssertionError(f'Unexpected command: {command[0]}')

    def launch_cli(self, command, **kwargs):
        self.invocations.append(command)
        report = Path(command[command.index('--junit-report-save-path') + 1])
        if self.report is not None:
            report.write_text(self.report, encoding='utf-8')
        process = Mock()
        process.stdout = io.StringIO(self.cli_output)
        process.wait.return_value = self.cli_exit
        return process

    def run_ci(self):
        with contextlib.redirect_stdout(self.stdout):
            return self.ci.run()

    def test_accepts_every_recursive_case_and_saves_evidence(self):
        self.assertEqual(self.run_ci(), 0)
        self.assertEqual(len(self.invocations), 1)
        self.assertEqual(ET.parse(self.evidence / 'junit.xml').getroot().tag,
                         'testsuites')
        self.assertEqual(json.loads((self.evidence / 'exit-code.json').read_text()),
                         {'cli_exit_code': 0})
        metadata = json.loads((self.evidence / 'metadata.json').read_text())
        self.assertEqual(metadata['source_sha'], COMMIT)
        self.assertIn('guides', ' '.join(metadata['harness_hashes']))

    def test_cli_receives_private_variables_without_replacement_or_settings(self):
        self.assertEqual(self.run_ci(), 0)
        command = self.invocations[0]
        for forbidden in ['--auth-token', '--token', '--explicit-mutations',
                          '--settings-path', '--auto-create-ai-rules']:
            self.assertNotIn(forbidden, command)
        for argument in command:
            self.assertNotIn(TOKEN, argument)
            self.assertNotIn(PASSWORD, argument)
        variables = Path(command[command.index('--variables-path') + 1])
        self.assertEqual(json.loads(variables.read_text()),
                         {'e2eUsername': 'fixture_admin', 'e2ePassword': PASSWORD})
        self.assertFalse(variables.is_relative_to(self.evidence))

    def test_preserves_nonzero_cli_exit_even_with_a_clean_report(self):
        self.cli_exit = 17
        self.assertEqual(self.run_ci(), 17)

    def test_preserves_nonzero_cli_exit_when_report_is_malformed(self):
        self.cli_exit = 17
        self.report = '<testsuites>'
        self.assertEqual(self.run_ci(), 17)

    def test_rejects_missing_report(self):
        self.report = None
        self.assertEqual(self.run_ci(), 1)

    def test_rejects_stale_report_from_an_earlier_run(self):
        (self.runtime / 'junit.xml').write_text(junit(), encoding='utf-8')
        self.report = None
        self.assertEqual(self.run_ci(), 1)

    def test_repeated_execution_requires_a_new_report_and_retains_the_old_one(self):
        self.assertEqual(self.run_ci(), 0)
        command = self.invocations[-1]
        previous = Path(command[command.index('--junit-report-save-path') + 1])
        self.report = None
        self.assertEqual(self.run_ci(), 1)
        self.assertTrue(previous.is_file())

    def test_rejects_malformed_report(self):
        self.report = '<testsuites>'
        self.assertEqual(self.run_ci(), 1)

    def test_rejects_a_non_junit_document(self):
        self.report = '<other><testcase/><testcase/></other>'
        self.assertEqual(self.run_ci(), 1)

    def test_accepts_a_single_testsuite_document(self):
        self.report = ET.tostring(ET.fromstring(junit()).find('testsuite'),
                                  encoding='unicode')
        self.assertEqual(self.run_ci(), 0)

    def test_rejects_missing_extra_and_zero_executions(self):
        for count in [0, 1, 3]:
            with self.subTest(count=count):
                self.report = junit(count=count)
                self.assertEqual(self.run_ci(), 1)

    def test_rejects_failure_error_and_skipped_elements(self):
        for marker in ['failure', 'error', 'skipped']:
            with self.subTest(marker=marker):
                self.report = junit(marker=marker)
                self.assertEqual(self.run_ci(), 1)

    def test_rejects_nonzero_summary_counters(self):
        for tag in ['testsuites', 'testsuite']:
            for counter in ['failures', 'errors', 'skipped']:
                with self.subTest(tag=tag, counter=counter):
                    root = ET.fromstring(junit())
                    element = root if tag == 'testsuites' else root.find('testsuite')
                    element.set(counter, '1')
                    self.report = ET.tostring(root, encoding='unicode')
                    self.assertEqual(self.run_ci(), 1)

    def test_rejects_invalid_or_inconsistent_summary_counts(self):
        for summary in [{'failures': 'invalid'}, {'errors': '-1'}, {'tests': '1'}]:
            with self.subTest(summary=summary):
                self.report = junit(summary=summary)
                self.assertEqual(self.run_ci(), 1)

    def test_rejects_failure_status_without_a_child_element(self):
        for status in ['failure', 'failed', 'error', 'skipped', 'canceled']:
            with self.subTest(status=status):
                self.report = junit(status=status)
                self.assertEqual(self.run_ci(), 1)

    def test_accepts_success_status_and_zero_summary_counters(self):
        self.report = junit(status='success', summary={'failures': '0', 'errors': '0',
                                                     'skipped': '0'})
        self.assertEqual(self.run_ci(), 0)

    def test_refuses_active_unknown_and_missing_suite_status(self):
        for status in ['Running', 'In progress', 'New', 'unknown', '', None]:
            with self.subTest(status=status):
                self.status = status
                with self.assertRaises(RuntimeError):
                    self.run_ci()
        self.assertEqual(self.invocations, [])

    def test_accepts_terminal_suite_statuses(self):
        for status in ['Finished', 'Failed', 'Cancelled', 'Canceled', 200, 230, 229]:
            with self.subTest(status=status):
                self.status = status
                self.assertEqual(self.run_ci(), 0)

    def test_refuses_missing_credentials_and_invalid_suite_ids(self):
        for key, value in [('TESTRIGOR_API_KEY', ''), ('TESTRIGOR_SUITE_ID', ''),
                           ('TESTRIGOR_SUITE_ID', '../invalid')]:
            with self.subTest(key=key, value=value):
                with patch.dict(os.environ, {key: value}):
                    with self.assertRaises(RuntimeError):
                        self.run_ci()
        self.assertEqual(self.invocations, [])

    def test_refuses_a_different_source_commit_before_execution(self):
        with patch.dict(os.environ, {'E2E_COMMIT': 'b' * 40}):
            with self.assertRaises(RuntimeError):
                self.run_ci()
        self.assertEqual(self.invocations, [])

    def test_redacts_cli_output_and_saved_junit(self):
        forms = [form for value in [TOKEN, PASSWORD, DB_PASSWORD]
                 for form in [value, html.escape(value), urllib.parse.quote(value, safe='')]]
        self.cli_output = '\n'.join(forms) + '\n'
        root = ET.fromstring(junit())
        ET.SubElement(root, 'system-out').text = TOKEN + ' ' + PASSWORD
        self.report = ET.tostring(root, encoding='unicode')
        self.assertEqual(self.run_ci(), 0)
        for path in self.evidence.iterdir():
            with self.subTest(artifact=path.name):
                text = path.read_text(encoding='utf-8')
                for form in forms:
                    self.assertNotIn(form, text)
        self.assertIn('[REDACTED]', (self.evidence / 'cli.log').read_text())
        self.assertNotIn(TOKEN, self.stdout.getvalue())

    def test_collect_redacts_installer_and_container_logs(self):
        secrets = TOKEN + ' ' + PASSWORD + ' ' + DB_PASSWORD
        (self.runtime / 'install.log').write_text(secrets, encoding='utf-8')
        result = subprocess.CompletedProcess([], 0, stdout=secrets)
        with patch.object(self.ci.subprocess, 'run', return_value=result) as run:
            self.ci.collect()
        run.assert_called_once()
        for filename in ['install.log', 'containers.log']:
            text = (self.evidence / filename).read_text()
            for secret in [TOKEN, PASSWORD, DB_PASSWORD]:
                self.assertNotIn(secret, text)
            self.assertIn('[REDACTED]', text)

    def test_entrypoint_hides_exception_details(self):
        with patch.object(subprocess, 'check_output',
                          side_effect=RuntimeError(TOKEN + ' ' + PASSWORD)), \
                patch.object(sys, 'argv', ['ci.py', 'run']), \
                contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                runpy.run_path(str(RUNNER), run_name='__main__')
        self.assertEqual(raised.exception.code, 1)
        self.assertIn('CI harness failed',
                      (self.evidence / 'harness-error.txt').read_text())
        self.assertNotIn(PASSWORD,
                         (self.evidence / 'harness-error.txt').read_text())
        self.assertNotIn(TOKEN,
                         (self.evidence / 'harness-error.txt').read_text())


if __name__ == '__main__':
    unittest.main()
