"""Create standard GitHub labels needed for triage.

Reads GITHUB_TOKEN from the environment and creates labels like:
bug, enhancement, question, discussion, duplicate, priority-high, priority-medium, priority-low.

Usage:
    python scripts/create_labels.py --repo owner/repo

Environment:
    GITHUB_TOKEN  - GitHub Personal Access Token with repo scope
"""

import os
import sys
from typing import List

import requests
from dotenv import load_dotenv

load_dotenv()

LABELS: List[dict] = [
    {"name": "bug", "color": "d73a4a", "description": "Something isn't working"},
    {"name": "enhancement", "color": "a2eeef", "description": "New feature or request"},
    {"name": "question", "color": "cc317c", "description": "Further information is requested"},
    {"name": "discussion", "color": "c5def5", "description": "General discussion"},
    {"name": "duplicate", "color": "cfd3d7", "description": "This issue or pull request already exists"},
    {"name": "priority-high", "color": "b60205", "description": "Needs attention soon"},
    {"name": "priority-medium", "color": "fbca04", "description": "Normal priority"},
    {"name": "priority-low", "color": "ededed", "description": "Low priority"},
]


def create_label(session, repo, label):
    url = f"https://api.github.com/repos/{repo}/labels"
    try:
        resp = session.post(url, json=label)
    except requests.RequestException as exc:
        print(f"Error creating {label['name']}: {exc}")
        return

    if resp.status_code == 201:
        print(f"Created label: {label['name']}")
    elif resp.status_code == 422:
        print(f"Label already exists: {label['name']}")
    else:
        print(f"Failed to create {label['name']}: {resp.status_code} {resp.text}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Create standard GitHub labels for triage")
    parser.add_argument("--repo", required=True, help="owner/name, e.g. ihv1n/gh-issue-triage")
    args = parser.parse_args()

    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("GITHUB_TOKEN environment variable is required")
        sys.exit(1)

    session = requests.Session()
    session.headers.update({
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "gh-issue-triage"
    })

    print(f"Creating labels for {args.repo}...")
    for label in LABELS:
        create_label(session, args.repo, label)
    print("Done.")


if __name__ == "__main__":
    main()
