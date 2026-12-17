"""Opt-in regression test for the packaged Linux application, without a venv."""
import os
from pathlib import Path
import shutil
import subprocess
import time
import unittest


@unittest.skipUnless(os.environ.get('INSTRUMENT_EXECUTABLE') and os.environ.get('DISPLAY')
                     and shutil.which('xwininfo'), 'Set INSTRUMENT_EXECUTABLE and DISPLAY; requires xwininfo')
class ExecutableTests(unittest.TestCase):
    def test_packaged_application_opens_in_clean_environment(self):
        executable = Path(os.environ['INSTRUMENT_EXECUTABLE']).resolve()
        env = {key: os.environ[key] for key in ('HOME', 'DISPLAY', 'XAUTHORITY') if key in os.environ}
        env.update(PATH='/usr/bin:/bin', LANG='C.UTF-8')
        process = subprocess.Popen([str(executable)], cwd=Path.home(), env=env,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        ready = False
        try:
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline and process.poll() is None:
                window = subprocess.run(['xwininfo', '-name', 'Instrument Advisor'], env=env,
                                        capture_output=True, text=True, timeout=2)
                if window.returncode == 0 and 'IsViewable' in window.stdout:
                    ready = True
                    break
                time.sleep(0.05)
            if not ready:
                if process.poll() is None:
                    process.terminate()
                stdout, stderr = process.communicate(timeout=5)
                self.fail(f'No packaged GUI appeared.\n{stdout}\n{stderr}')
        finally:
            if process.poll() is None:
                process.terminate()
            process.communicate(timeout=5)
