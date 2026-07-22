import subprocess
import sys
from pathlib import Path


def test_main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    result = subprocess.run(
        [sys.executable, "-m", "{{cookiecutter.repo_name}}", "10"],
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    assert result.returncode == 0
    assert int(result.stdout.strip()) == 55
