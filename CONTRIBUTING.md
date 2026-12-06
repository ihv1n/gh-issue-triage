# Contributing to gh-issue-triage

Thank you for your interest in contributing! This project welcomes contributions of all kinds — bug fixes, features, documentation, tests, and ideas.

## Getting started

1. **Fork** the repository and clone your fork locally.
2. **Create a virtual environment** and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set environment variables** for local testing:

   ```bash
   export GITHUB_TOKEN=ghp_your_github_pat
   export LLM_API_KEY=sk_your_llm_key
   export LLM_BASE_URL=https://api.openai.com/v1   # optional
   export LLM_MODEL=gpt-3.5-turbo                  # optional
   ```

4. **Run the triage tool** on a test repo:

   ```bash
   python triage_tool.py --repo ihv1n/gh-issue-triage --limit 5
   ```

## Pull request guidelines

- Keep PRs **small and focused** — one logical change per PR.
- Write **clear commit messages** following conventional commits (e.g. `feat:`, `fix:`, `docs:`).
- Update **documentation** if your change affects user-facing behavior.
- Add **tests** for new functionality (test file coming soon).
- Ensure code passes linting (run `python -m flake8 .` if available).

## Code style

- Follow **PEP 8** for Python formatting.
- Use **type hints** on all public functions.
- Write **docstrings** for modules, classes, and public methods.

## Reporting issues

- Search existing issues first to avoid duplicates.
- Use the bug report template for bugs.
- Provide steps to reproduce, expected vs actual behavior, and environment details.

## Feature requests

- Open a discussion or issue with the `enhancement` label.
- Explain the use case and why it would benefit maintainers.

## Security

For security vulnerabilities, please see [SECURITY.md](SECURITY.md).

## Code of conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Be respectful and inclusive.

---

Thank you for helping make gh-issue-triage better!