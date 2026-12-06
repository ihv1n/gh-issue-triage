"""Publish gh-issue-triage to PyPI.

Usage:
    python scripts/publish_to_pypi.py           # upload to PyPI (asks to confirm)
    python scripts/publish_to_pypi.py --test    # upload to TestPyPI first

Environment:
    TWINE_PASSWORD  - your PyPI API token (or pass --password)
    PYPI_TOKEN      - alternative name for the same token
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd, cwd=None):
    print(f"$ {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        print(f"Command failed with exit code {result.returncode}")
        sys.exit(result.returncode)


def confirm(prompt):
    answer = input(f"{prompt} (y/N): ").strip().lower()
    return answer in ("y", "yes")


def get_token(args):
    if args.password:
        return args.password
    token = os.getenv("TWINE_PASSWORD") or os.getenv("PYPI_TOKEN")
    if not token:
        print("No PyPI token found.")
        print("Set TWINE_PASSWORD or PYPI_TOKEN, or pass --password <token>")
        sys.exit(1)
    return token


def build_first(args):
    if not args.skip_build:
        print("Building package first...")
        run("python scripts/build_package.py")


def upload(repo, token, dist_files):
    """Upload files to the given PyPI repository using twine."""
    files = " ".join(str(f) for f in dist_files)
    cmd = (
        f'python -m twine upload --repository {repo} --username __token__ '
        f'--password "{token}" {files}'
    )
    run(cmd)


def main():
    parser = argparse.ArgumentParser(
        description="Publish gh-issue-triage to PyPI"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Upload to TestPyPI first, then confirm PyPI upload",
    )
    parser.add_argument(
        "--skip-build",
        action="store_true",
        help="Skip building; upload whatever is already in dist/",
    )
    parser.add_argument(
        "--password",
        help="PyPI API token (overrides TWINE_PASSWORD / PYPI_TOKEN)",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    dist_dir = repo_root / "dist"

    dist_files = sorted(dist_dir.glob("*"))
    if not dist_files:
        print("No files found in dist/. Build first, or run without --skip-build.")
        sys.exit(1)

    token = get_token(args)
    build_first(args)
    dist_files = sorted(dist_dir.glob("*"))

    print("\nFiles to upload:")
    for f in dist_files:
        print(f"  {f.name}")

    if args.test:
        print("\n--- TestPyPI upload ---")
        if not confirm("Upload to TestPyPI?"):
            print("Aborted.")
            sys.exit(0)
        upload("testpypi", token, dist_files)
        print("\nTestPyPI upload complete.")
        print("Install from TestPyPI with:")
        print("  pip install --index-url https://test.pypi.org/simple/ gh-issue-triage")

    print("\n--- PyPI upload ---")
    if not confirm("Upload to PyPI (public)?"):
        print("Aborted before PyPI upload.")
        sys.exit(0)
    upload("pypi", token, dist_files)
    print("\nPublished to PyPI!")
    print("Install with:  pip install gh-issue-triage")


if __name__ == "__main__":
    main()
