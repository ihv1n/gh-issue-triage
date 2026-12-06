# gh-issue-triage

AI-powered GitHub issue triage tool that classifies, summarizes, and labels issues using LLMs — so maintainers spend less time sorting and more time fixing.

[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![AI/LLM-powered](https://img.shields.io/badge/AI-LLM--powered-orange.svg)](README.md)
[![GitHub issues](https://img.shields.io/github/issues/ihv1n/gh-issue-triage.svg)](https://github.com/ihv1n/gh-issue-triage/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/ihv1n/gh-issue-triage.svg)](https://github.com/ihv1n/gh-issue-triage/pulls)

---

## Table of contents

- [What it does](#what-it-does)
- [Features](#features)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [Usage examples](#usage-examples)
- [Project structure](#project-structure)
- [Helper scripts](#helper-scripts)
- [CI / Scheduled triage](#ci-scheduled-triage)
- [Contributing](#contributing)
- [License](#license)
- [Security](#security)

---

## What it does

`gh-issue-triage` is a command-line tool that reads open issues from a GitHub repository, uses an LLM to classify them (bug, enhancement, question, discussion, duplicate), summarize them in one sentence, assign a priority (high/medium/low), and optionally apply labels and post comments back to GitHub.

Triage decisions are stored in a local SQLite database for audit trails.

---

## Features

- **Classify** issues into: bug, enhancement, question, discussion, or duplicate
- **Summarize** long issue descriptions into one clear sentence
- **Prioritize** issues (high / medium / low) based on keywords and context
- **Auto-label** issues on GitHub with classification and priority tags
- **Auto-comment** triage results directly on issues
- **Store** triage history locally in SQLite for audit trails
- **Configure** any OpenAI-compatible LLM endpoint (OpenAI, local models, etc.)

---

## Quick start

### 1. Clone and install

```bash
git clone https://github.com/ihv1n/gh-issue-triage.git
cd gh-issue-triage
pip install -r requirements.txt
```

### 2. Set up authentication

You need a GitHub Personal Access Token with `repo` scope:

```bash
# bash / zsh
export GITHUB_TOKEN=ghp_your_token_here

# Windows PowerShell
$env:GITHUB_TOKEN = "ghp_your_token_here"
```

You also need an LLM API key. The tool works with any OpenAI-compatible endpoint:

```bash
export LLM_API_KEY=sk-your-llm-key
export LLM_BASE_URL=https://api.openai.com/v1    # optional, defaults to OpenAI
export LLM_MODEL=gpt-3.5-turbo                   # optional
```

Or copy `.env.example` to `.env` and fill in your tokens:

```bash
cp .env.example .env
# edit .env with your keys
```

### 3. Run triage

```bash
# Classify all open issues (dry run — no changes on GitHub)
python triage_tool.py --repo ihv1n/gh-issue-triage

# Auto-label and auto-comment on GitHub
python triage_tool.py --repo ihv1n/gh-issue-triage --auto-label --auto-comment

# Limit to last 10 issues
python triage_tool.py --repo ihv1n/gh-issue-triage --limit 10

# Export results to JSON
python triage_tool.py --repo ihv1n/gh-issue-triage --output results.json
```

---

## Configuration

| Environment variable | Required | Default | Description |
|----------------------|----------|---------|-------------|
| `GITHUB_TOKEN` | Yes | — | GitHub Personal Access Token with `repo` scope |
| `LLM_API_KEY` | Yes | — | LLM API key (any OpenAI-compatible endpoint) |
| `LLM_BASE_URL` | No | `https://api.openai.com/v1` | LLM API base URL |
| `LLM_MODEL` | No | `gpt-3.5-turbo` | LLM model name |

---

## Usage examples

```bash
# Dry run: classify without touching GitHub or the database
python triage_tool.py --repo owner/repo --dry-run

# Label and comment on up to 20 recent issues
python triage_tool.py --repo owner/repo --limit 20 --auto-label --auto-comment

# Export triage results for your records
python triage_tool.py --repo owner/repo --output triage-results.json
```

### Example output

```
Issue #42: App crashes on startup
  Type:      bug
  Priority:  high
  Summary:   Startup crash on Windows
  Labels:    bug, priority-high
```

---

## Project structure

```
gh-issue-triage/
├── triage_tool.py       # Main CLI entry point
├── github_client.py     # GitHub API wrapper
├── classifier.py        # LLM classification logic
├── db.py                # SQLite storage layer
├── requirements.txt     # Python dependencies
├── pyproject.toml       # Package metadata (pip installable)
├── .env.example         # Copy to .env and fill in your tokens
├── .gitignore
├── scripts/
│   ├── setup.py             # One-time local setup (deps + .env)
│   ├── create_labels.py     # Creates standard GitHub labels
│   ├── build_package.py     # Builds sdist + wheel
│   └── publish_to_pypi.py   # Publishes to PyPI / TestPyPI
├── .github/workflows/triage.yml   # Scheduled CI triage
├── LICENSE
├── CONTRIBUTING.md
└── SECURITY.md
```

---

## Helper scripts

| Command | What it does |
|---------|-------------|
| `python scripts/setup.py` | Installs deps, creates `.env` from `.env.example` |
| `python scripts/setup.py --create-labels` | Setup + create standard GitHub labels |
| `python scripts/create_labels.py --repo owner/repo` | Creates triage labels on GitHub |
| `python scripts/build_package.py` | Builds sdist + wheel into `dist/` |
| `python scripts/publish_to_pypi.py` | Publishes to TestPyPI → confirms → publishes to PyPI |

### First time setup

```bash
git clone https://github.com/ihv1n/gh-issue-triage.git
cd gh-issue-triage
python scripts/setup.py
# edit .env with your tokens
python scripts/create_labels.py --repo ihv1n/gh-issue-triage
python triage_tool.py --repo ihv1n/gh-issue-triage --limit 5
```

---

## CI / Scheduled triage

The `.github/workflows/triage.yml` workflow runs triage on a daily schedule and can auto-label new issues. See the workflow file for configuration.

---

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup instructions and guidelines.

## License

MIT License. See [LICENSE](LICENSE) for details.

## Security

Please see [SECURITY.md](SECURITY.md) for our security policy and responsible disclosure process.

---

Built with care for open-source maintainers.