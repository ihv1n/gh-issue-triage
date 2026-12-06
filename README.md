# gh-issue-triage

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![AI-powered](https://img.shields.io/badge/AI-LLM-powered-orange.svg)](README.md)
[![GitHub Issues](https://img.shields.io/github/issues/ihv1n/gh-issue-triage.svg)](https://github.com/ihv1n/gh-issue-triage/issues)
[![GitHub PRs](https://img.shields.io/github/issues-pr/ihv1n/gh-issue-triage.svg)](https://github.com/ihv1n/gh-issue-triage/pulls)

## What it does

gh-issue-triage is an AI-powered CLI tool that automatically classifies, summarizes, and labels GitHub repository issues using LLMs. It helps maintainers spend less time sorting issues and more time fixing them.

### Core capabilities

- Classify issues as: bug, enhancement, question, discussion, or duplicate
- Summarize long issue descriptions into one clear sentence
- Prioritize issues (high / medium / low) based on keywords and context
- Auto-label issues on GitHub with classification and priority tags
- Auto-comment triage results directly on issues
- Store triage history locally in SQLite for audit trails

---

## How it works

```
        ┌─────────────┐
        │   START     │
        └──────┬──────┘
               ▼
     ┌──────────────────┐
     │ Fetch GitHub     │
     │ issues (API)     │
     └────────┬─────────┘
              ▼
     ┌──────────────────┐
     │ Classify with    │
     │ LLM (AI model)   │
     └────────┬─────────┘
              ▼
     ┌──────────────────┐
     │ Store in SQLite  │
     │ + Optionally     │
     │ label/comment    │
     └────────┬─────────┘
              ▼
     ┌──────────────────┐
     │ Print results    │
     │ to terminal      │
     └──────────────────┘
```

---

## Quick start

### 1. Install

```bash
# Clone the repo
git clone https://github.com/ihv1n/gh-issue-triage.git
cd gh-issue-triage

# Install dependencies
pip install -r requirements.txt
```

### 2. Set up authentication

You need a GitHub Personal Access Token with `repo` scope:

```bash
export GITHUB_TOKEN=ghp_your_token_here
# Windows PowerShell:
$env:GITHUB_TOKEN = "ghp_your_token_here"
```

You also need an LLM API key. The tool supports any OpenAI-compatible endpoint:

```bash
export LLM_API_KEY=sk-your-llm-key
export LLM_BASE_URL=https://api.openai.com/v1   # optional, defaults to OpenAI
export LLM_MODEL=gpt-3.5-turbo                  # optional
```

### 3. Run triage

```bash
# Classify all open issues (dry run - no changes on GitHub)
python triage_tool.py --repo ihv1n/gh-issue-triage

# Auto-label and auto-comment on GitHub
python triage_tool.py --repo ihv1n/gh-issue-triage --auto-label --auto-comment

# Limit to last 10 issues
python triage_tool.py --repo ihv1n/gh-issue-triage --limit 10

# Export results to JSON
python triage_tool.py --repo ihv1n/gh-issue-triage --output results.json
```

---

## Example output

```
╔══════════════════════════════════════════╗
║  Issue #42: App crashes on startup      ║
╠══════════════════════════════════════════╣
║  Type:      bug                         ║
║  Priority:  high                        ║
║  Summary:   Startup crash on Windows    ║
║  Labels:    bug, priority-high          ║
╚══════════════════════════════════════════╝
```

---

## Features in detail

| Feature | Description |
|---------|-------------|
| AI Classification | LLM-powered categorization into 5 issue types |
| Smart Summaries | One-sentence summaries of long descriptions |
| Priority Detection | High/medium/low based on urgency keywords |
| Auto-Labeling | Applies `bug`, `enhancement`, `priority-*` labels on GitHub |
| Auto-Commenting | Posts triage summary as a comment on each issue |
| Local History | SQLite database stores every triage decision |
| Configurable | Works with any OpenAI-compatible LLM endpoint |

---

## Installation from pip

You can install the package directly with:

```bash
pip install gh-issue-triage
```

Or install from the source distribution:

```bash
pip install dist/gh-issue-triage-0.1.0.tar.gz
# or
pip install dist/gh-issue_triage-0.1.0-py3-none-any.whl
```

---

## Publishing to PyPI

Helper scripts in `scripts/` make building and publishing straightforward:

- `scripts/build_package.py` — builds the sdist and wheel into `dist/`
- `scripts/publish_to_pypi.py` — uploads the built files to PyPI (with confirmation)

### Publish (release)

```bash
# 1. Build the package
python scripts/build_package.py

# 2. Publish to PyPI (asks to confirm before uploading)
# Set your PyPI API token as an environment variable first:
$env:TWINE_PASSWORD = "pypi-your-token-here"   # PowerShell
export TWINE_PASSWORD="pypi-your-token-here"   # bash

python scripts/publish_to_pypi.py
```

The script uploads to TestPyPI first, asks for confirmation, then uploads to the public PyPI.

### Test publish (dry run on TestPyPI)

```bash
python scripts/publish_to_pypi.py --test
```

This uploads to TestPyPI so you can verify everything works before the public release. Install from TestPyPI with:

```bash
pip install --index-url https://test.pypi.org/simple/ gh-issue-triage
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
├── scripts/
│   ├── setup.py             # One-time local setup (deps + .env)
│   ├── create_labels.py     # Creates standard GitHub labels
│   ├── build_package.py     # Builds sdist + wheel
│   └── publish_to_pypi.py   # Publishes to PyPI / TestPyPI
├── pyproject.toml       # Package metadata
├── .env.example         # Copy to .env and fill in your tokens
├── .github/workflows/triage.yml   # Scheduled CI triage
├── README.md
├── LICENSE
├── CONTRIBUTING.md
└── SECURITY.md
```

---

## Helper scripts

Quick commands to get started and release:

| Command | What it does |
|---------|-------------|
| `python scripts/setup.py` | Installs deps, creates `.env` from `.env.example` |
| `python scripts/setup.py --create-labels` | Setup + create standard GitHub labels |
| `python scripts/create_labels.py --repo owner/repo` | Creates triage labels (bug, enhancement, priority-*, etc.) |
| `python scripts/build_package.py` | Builds sdist + wheel into `dist/` |
| `python scripts/publish_to_pypi.py` | Publishes to TestPyPI → confirms → publishes to PyPI |

### First time setup

```bash
# Clone and enter the repo
git clone https://github.com/ihv1n/gh-issue-triage.git
cd gh-issue-triage

# One-time setup
python scripts/setup.py

# Edit .env with your tokens
# Windows PowerShell:
notepad .env
# or bash:
nano .env

# Create standard GitHub labels on your repo
python scripts/create_labels.py --repo ihv1n/gh-issue-triage

# Run a dry triage (no changes on GitHub)
python triage_tool.py --repo ihv1n/gh-issue-triage --limit 5
```

---

## CI / Scheduled triage

The `.github/workflows/triage.yml` workflow runs triage on a schedule (daily) and can auto-label new issues. See the workflow file for configuration.

---

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup instructions and guidelines.

## License

MIT License. See [LICENSE](LICENSE) for details.

## Security

Please see [SECURITY.md](SECURITY.md) for our security policy and responsible disclosure process.

---

Built with care for open-source maintainers.