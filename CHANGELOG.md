# Changelog

All notable changes to miniClaw will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- GitHub issue templates for bugs and feature requests
- Pull request template
- `SUPPORT.md` for public support routing
- `.editorconfig` and `.gitattributes` for repository consistency
- GitHub Actions CI workflow for repository health checks
- `scripts/repo_health_check.py` for lightweight open-source validation
- Public release rules that exclude the 12 lesson files under `sessions/`

### Changed
- Expanded `README.md` and `README.zh.md` with project status and collaboration guidance
- Expanded `CONTRIBUTING.md` with verification steps, commit conventions, and release checklist
- Expanded `SECURITY.md` with clearer disclosure expectations and version support policy
- Expanded `.gitignore` to exclude common local development artifacts

### Removed
- Committed cache artifacts such as `.DS_Store` and `__pycache__` outputs from the tracked project tree

## [0.1.0] - 2026-04-16

### Added
- Initial release of miniClaw teaching project
- 12 progressive Python sessions covering AI agent systems patterns
- Bilingual support (English and Chinese)
- Complete workspace configuration system
- Session topics: Agent Loop, Tool Use, Sessions & Context, Channels, Gateway & Routing, Intelligence, Heartbeat & Cron, Delivery, Resilience (Retry & Protection), Observability, Concurrency
- Example integrations: Telegram, Feishu
- Open-source documentation: LICENSE, CODE_OF_CONDUCT, SECURITY, CONTRIBUTING
