def check(level, files, run):
    if level == 'focused':
        run('npm', 'test', '--', 'test/contracts.test.ts')
        return
    run('python3', 'checks/push_test.py')
    run('npm', 'run', 'verify', timeout=600)
