"""Check the installed guard against a local bare remote without using account data."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class LocalPush(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / 'checkout'
        self.repo.mkdir()
        self.run_cmd('git', 'init', '-qb', 'main')
        self.run_cmd('git', 'config', 'user.name', 'Fixture')
        self.run_cmd('git', 'config', 'user.email', 'fixture@example.invalid')
        self.run_cmd('git', 'init', '-q', '--bare', '-b', 'main', '../remote')
        self.run_cmd('git', 'remote', 'add', 'origin', '../remote')
        (self.repo / 'checks').mkdir()
        shutil.copy(Path(__file__).with_name('verify'), self.repo / 'checks/verify')
        (self.repo / 'checks/project.py').write_text(
            "def check(level, files, run):\n"
            "    run('test', '-f', 'ok')\n    run('test', '!', '-e', '.git/failure')\n")
        self.verify = ['python3', 'checks/verify']
        self.run_cmd(*self.verify, '--install')

    def test_rule_edit_cannot_reuse_old_evidence(self):
        (self.repo / 'ok').touch()
        self.commit()
        self.run_cmd(*self.verify)
        with (self.repo / 'checks/project.py').open('a') as script:
            script.write('    run("false")\n')
        self.commit()
        self.run_cmd('git', 'push', 'origin', 'main', fail=True)
        self.run_cmd(*self.verify, fail=True)

    def run_cmd(self, *cmd, fail=False):
        env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        result = subprocess.run(cmd, cwd=self.repo, env=env, capture_output=True,
                                timeout=20, text=True)
        self.assertEqual(result.returncode != 0, fail, (cmd, result.stderr))
        return result.stderr

    def commit(self):
        self.run_cmd('git', 'add', '.')
        self.run_cmd('git', 'commit', '-qm', 'test candidate')

    def test_push(self):
        self.run_cmd(*self.verify, '--install')
        self.run_cmd(*self.verify, fail=True)
        (self.repo / 'ok').touch()
        self.run_cmd(*self.verify, 'focused')
        self.commit()
        self.assertIn('Verify', self.run_cmd('git', 'push', 'origin', 'main', fail=True))
        self.run_cmd(*self.verify)
        self.run_cmd('git', 'push', 'origin', 'main')
        self.run_cmd('git', 'worktree', 'add', '-qb', 'topic', '../linked')
        self.repo = self.root / 'linked'
        (self.repo / 'source').write_text('before')
        self.run_cmd(*self.verify)
        self.assertFalse(self.run_cmd('git', 'diff', '--cached', '--exit-code'))
        (self.repo / 'source').write_text('after')
        self.commit()
        self.run_cmd('git', 'push', 'origin', 'HEAD:main', fail=True)
        self.run_cmd(*self.verify)
        self.run_cmd('git', 'push', 'origin', 'HEAD:main', 'HEAD:topic')
        self.run_cmd('git', 'push', 'origin', ':topic')

    def test_rerun_and_rule_change(self):
        (self.repo / 'ok').touch()
        self.commit()
        self.run_cmd(*self.verify)
        failure = self.repo / '.git/failure'
        failure.touch()
        self.run_cmd(*self.verify, fail=True)
        self.run_cmd('git', 'push', 'origin', 'main', fail=True)
        failure.unlink()
        self.run_cmd(*self.verify)
        (self.repo / 'yarn.lock').touch()
        self.commit()
        self.run_cmd('git', 'push', 'origin', 'main', fail=True)
        self.run_cmd(*self.verify)
        (self.repo / 'checks/project.py').write_text('def check(level, files, run): pass')
        self.commit()
        self.run_cmd(*self.verify, fail=True)
        self.run_cmd('git', 'push', 'origin', 'main', fail=True)

    def test_preserve_existing_hook(self):
        hook = self.repo / '.git/hooks/pre-push'
        hook.write_text('# custom\n')
        self.run_cmd(*self.verify, '--install', fail=True)
        self.assertEqual(hook.read_text(), '# custom\n')


if __name__ == '__main__':
    unittest.main()
