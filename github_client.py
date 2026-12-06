import os
import requests
from typing import List, Optional, Dict
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class GitHubIssue:
    number: int
    title: str
    body: Optional[str]
    user: Dict


class GitHubClient:
    def __init__(self, repo: str):
        self.repo = repo
        self.token = os.getenv("GITHUB_TOKEN")
        if not self.token:
            raise ValueError("GITHUB_TOKEN environment variable is required")
        self.base_url = "https://api.github.com"
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "gh-issue-triage"
        })

    def _request(self, method: str, url: str, json_body: Optional[dict] = None) -> Dict:
        response = self.session.request(method, url, json=json_body)
        response.raise_for_status()
        return response.json()

    def _paginate(self, url: str) -> List[Dict]:
        items = []
        while url:
            data = self._request("GET", url)
            items.extend(data.get("items", []))
            if "next" in data:
                url = data["next"]
            else:
                url = None
        return items

    def fetch_open_issues(self, limit: int = 0) -> List[GitHubIssue]:
        url = f"{self.base_url}/repos/{self.repo}/issues"
        params: Dict = {"state": "open", "per_page": 100}
        if limit > 0:
            params["per_page"] = min(limit, 100)
        data = self._request("GET", url, params=params)
        if limit > 0:
            data = data[:limit]
        return [GitHubIssue(**issue) for issue in data]

    def add_labels(self, issue_number: int, labels: List[str]) -> None:
        url = f"{self.base_url}/repos/{self.repo}/issues/{issue_number}/labels"
        self._request("PUT", url, json_body={"labels": labels})

    def add_comment(self, issue_number: int, body: str) -> None:
        url = f"{self.base_url}/repos/{self.repo}/issues/{issue_number}/comments"
        self._request("POST", url, json_body={"body": body})