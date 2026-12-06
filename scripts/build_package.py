"""Build source distribution and wheel for gh-issue-triage."""

import subprocess
import sys
from pathlib import Path


def run(cmd, cwd=None):
    """Run a shell command and stream output."""
    print(f"$ {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        print(f"Command failed with exit code {result.returncode}")
        sys.exit(result.returncode)


def main():
    repo_root = Path(__file__).resolve().parent.parent
    dist_dir = repo_root / "dist"

    # Clean old build artifacts first
    for pattern in ["dist/*", "build/*", "*.egg-info"]:
        for path in repo_root.glob(pattern):
            if path.is_dir():
                import shutil
                shutil.rmtree(path)
            else:
                path.unlink()
    print("Cleaned old build artifacts.")

    # Build sdist + wheel
    run("python -m build --sdist --wheel .", cwd=repo_root)

    print("\nBuild complete. Files in dist/:")
    for path in sorted(dist_dir.iterdir()):
        print(f"  {path.name}  ({path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
