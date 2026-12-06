#!/usr/bin/env python3
"""
gh-issue-triage: AI-powered GitHub issue triage CLI.

Classifies, summarizes, and labels GitHub issues using LLMs.
"""

import argparse
import json
import sys
from typing import List, Dict

from github_client import GitHubClient, GitHubIssue
from classifier import Classifier
from db import TriageDB


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="AI-powered GitHub issue triage tool",
    )
    parser.add_argument(
        "--repo",
        required=True,
        help="GitHub repo in owner/name format (e.g. ihv1n/gh-issue-triage)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Max number of issues to triage (0 = all open issues)",
    )
    parser.add_argument(
        "--auto-label",
        action="store_true",
        help="Apply classification labels on GitHub",
    )
    parser.add_argument(
        "--auto-comment",
        action="store_true",
        help="Post triage summary as a comment on each issue",
    )
    parser.add_argument(
        "--output",
        help="Export triage results to JSON file",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Classify without making any changes on GitHub or DB",
    )
    return parser


def format_result(issue: GitHubIssue, classification: Dict) -> str:
    type_str = classification.get("type", "unknown")
    priority_str = classification.get("priority", "medium")
    summary_str = classification.get("summary", "No summary")
    labels = classification.get("suggested_labels", [])

    return (
        f"\nIssue #{issue.number}: {issue.title}\n"
        f"  Type:      {type_str}\n"
        f"  Priority:  {priority_str}\n"
        f"  Summary:   {summary_str}\n"
        f"  Labels:    {', '.join(labels) if labels else 'none'}\n"
    )


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        github = GitHubClient(repo=args.repo)
        classifier = Classifier()
        db = None if args.dry_run else TriageDB()

        issues: List[GitHubIssue] = github.fetch_open_issues(limit=args.limit)

        if not issues:
            print("No open issues found.")
            return 0

        print(f"Triageing {len(issues)} issue(s) from {args.repo}...\n")

        results = []
        for issue in issues:
            classification = classifier.classify(issue.title, issue.body)

            result = {
                "issue_number": issue.number,
                "title": issue.title,
                "type": classification.get("type"),
                "priority": classification.get("priority"),
                "summary": classification.get("summary"),
                "suggested_labels": classification.get("suggested_labels", []),
            }
            results.append(result)

            print(format_result(issue, classification))

            if not args.dry_run:
                # Store locally
                db.store_triage(
                    issue_number=issue.number,
                    title=issue.title,
                    issue_type=classification.get("type", ""),
                    priority=classification.get("priority", ""),
                    summary=classification.get("summary", ""),
                    labels=classification.get("suggested_labels", []),
                )

                # Apply labels on GitHub
                if args.auto_label:
                    labels = classification.get("suggested_labels", [])
                    if labels:
                        github.add_labels(issue.number, labels)

                # Post comment on GitHub
                if args.auto_comment:
                    comment = (
                        f"🤖 **AI Triage**\n"
                        f"- **Type:** {classification.get('type')}\n"
                        f"- **Priority:** {classification.get('priority')}\n"
                        f"- **Summary:** {classification.get('summary')}\n"
                    )
                    github.add_comment(issue.number, comment)

        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2)
            print(f"\nResults exported to {args.output}")

        if not args.dry_run and db:
            db.close()

        print("\nTriage complete.")
        return 0

    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())