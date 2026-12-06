"""One-time setup for gh-issue-triage.

Checks Python version, installs dependencies, and creates a .env file from
.env.example if one doesn't already exist. Optionally creates the standard
GitHub labels needed for triage via scripts/create_labels.py.

Usage:
    python scripts/setup.py
    python scripts/setup.py --create-labels   # also create GitHub labels
"""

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


def check_python():
    major, minor = sys.version_info[:2]
    if (major, minor) < (3, 8):
        print(f"Python {major}.{minor} detected. gh-issue-triage requires Python 3.8+")
        sys.exit(1)
    print(f"Python {major}.{minor}. OK")


def install_deps():
    repo_root = Path(__file__).resolve().parent.parent
    run("python -m pip install -r requirements.txt", cwd=repo_root)


def create_env():
    repo_root = Path(__file__).resolve().parent.parent
    env_file = repo_root / ".env"
    example_file = repo_root / ".env.example"

    if env_file.exists():
        print(".env already exists — skipping.")
        return

    if example_file.exists():
        shutil.copy(example_file, env_file)
        print("Created .env from .env.example. Fill in your tokens before running.")
    else:
        # Fallback: write a minimal .env directly
        env_file.write_text(
            "# GitHub Personal Access Token (repo scope)\n"
            "GITHUB_TOKEN=ghp_your_token_here\n\n"
            "# LLM API key (OpenAI-compatible endpoint)\n"
            "LLM_API_KEY=sk_your_llm_key\n\n"
            "# LLM base URL (optional — defaults to OpenAI)\n"
            "# LLM_BASE_URL=https://api.openai.com/v1\n\n"
            "# LLM model (optional — defaults to gpt-3.5-turbo)\n"
            "# LLM_MODEL=gpt-3.5-turbo\n"
        )
        print("Created .env — fill in your tokens before running.")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Set up gh-issue-triage locally")
    parser.add_argument(
        "--create-labels",
        action="store_true",
        help="Also create standard GitHub labels via scripts/create_labels.py",
    )
    args = parser.parse_args()

    check_python()
    install_deps()
    create_env()

    print("\nSetup complete!")
    print("Next steps:")
    print("  1. Edit .env with your GITHUB_TOKEN and LLM_API_KEY")
    print("  2. Run: python triage_tool.py --repo owner/repo --limit 5")
    if args.create_labels:
        print("  3. Labels were created via scripts/create_labels.py")
    else:
        print("  3. Optionally run: python scripts/create_labels.py --repo owner/repo")


if __name__ == "__main__":
    main()
