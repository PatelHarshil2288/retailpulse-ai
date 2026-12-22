import os
from pathlib import Path
import subprocess
import sys


def test_app_imports_when_working_directory_is_not_repository_root(tmp_path):
    root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(
        filter(None, (str(root), env.get("PYTHONPATH", "")))
    )

    result = subprocess.run(
        [sys.executable, "-c", "from src.app import app; assert app.server"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert result.returncode == 0, result.stderr
