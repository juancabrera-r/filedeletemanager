import os, sys, subprocess
from pathlib import Path
import pytest

def run_cli(args, project_root: Path | None = None):
    if project_root is None:
        project_root = Path(__file__).resolve().parents[1]

    env = os.environ.copy()
    # Poner src AL PRINCIPIO del PYTHONPATH
    env["PYTHONPATH"] = str(project_root / "src") + os.pathsep + env.get("PYTHONPATH", "")
    env["FILEDELETEMANAGER_DEBUG"] = "1"

    cmd = [sys.executable, "-m", "filedeletemanager.cli"] + args
    return subprocess.run(cmd, cwd=str(project_root), capture_output=True, text=True, env=env)

@pytest.fixture
def cli_runner():
    def _run(args, project_root: Path | None = None):
        return run_cli(args, project_root=project_root)
    return _run
