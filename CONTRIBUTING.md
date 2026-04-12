# Contributing to Gesture Control

First off, thank you for considering contributing to Gesture Control! It's people like you that make this tool better for everyone.

This document outlines the process, standards, and workflow for contributing to the project.

## 📚 Required Reading

Before you start writing code, please ensure you have read and understood the core documentation:
* **[README.md](./README.md)** (in the root directory) for the core project overview.
* **[plugins/README.md](./plugins/README.md)** for the complete guide on the plugin architecture and how to develop custom modules.

## 🛠 Prerequisites

Before you begin, ensure your development environment meets the following strict requirements:

* **Python:** `^3.12.0` (Managed via pyenv is recommended. The `.python-version` file is included in the repo).
* **Node.js:** `v24.x` (Managed via Volta. The repo contains a pinned version in `package.json`).
* **OS:** macOS or Linux recommended (Windows WSL2 is supported).

## 💻 Local Development Setup

We have streamlined the onboarding process into a single command.

1. **Fork and Clone:** Fork the repository and clone it to your local machine.
2. **Run Setup:** Run the following command in the project root:
   ```bash
   make setup
   # or: npm run setup
   ```
   *This script handles everything automatically:*
   * Creates and configures the Python virtual environment (`.venv`).
   * Generates the `.env` configuration file.
   * Installs all Node.js dependencies (`node_modules`).
   * Automatically activates the virtual environment for your current session.

## 📝 Commit Message Standard (CRITICAL)

This project uses **Automated Semantic Versioning** (`standard-version`) and enforces the [**Conventional Commits**](https://www.conventionalcommits.org/) standard via `commitlint`. 

**If your commit message does not follow the standard, your push/PR will be automatically rejected by the CI pipeline or by a maintainer during code review.**

### Format
`<type>(<optional-scope>): <subject>`

### Allowed Types:
* `feat`: A new feature (Triggers a MINOR version bump).
* `fix`: A bug fix (Triggers a PATCH version bump).
* `docs`: Documentation only changes.
* `style`: Changes that do not affect the meaning of the code.
* `refactor`: A code change that neither fixes a bug nor adds a feature.
* `perf`: A code change that improves performance.
* `test`: Adding missing tests or correcting existing tests.
* `build`: Changes that affect the build system or external dependencies.
* `ci`: Changes to our CI configuration files and scripts.
* `chore`: Other changes that don't modify src or test files.

*Note: There are no strict restrictions on scopes, but please keep them descriptive and relevant to the module you are changing (e.g., `plugins`, `registry`).*

**⚠️ IMPORTANT:** Never manually bump the version in `package.json` or create `chore(release)` commits. The CI bot handles all versioning and CHANGELOG generation.

## 🧩 Developing Plugins

When creating or modifying plugins that interact with camera frames:
* Expect the frame as a `numpy.ndarray` in **RGB** format (converted from OpenCV's default BGR).

## 🚀 Pull Request & Release Process

1. Create a new branch for your feature or fix.
2. Make your changes and commit them using the Conventional Commits standard.
3. Push your branch and open a Pull Request against the **`canary`** branch (NOT `main`).
4. Ensure all GitHub Actions checks (Linting, Tests) pass.
5. A maintainer will review your code. *Please note that PRs may be rejected or sent back for revisions if they do not follow the commit conventions, fail CI checks, or do not align with the project's architecture.*
6. **Release Cycle:** All merged Pull Requests into the `canary` branch are automatically published as a pre-release (e.g., `v1.1.0-canary.1`) via our CI pipeline. Once tested and verified by the community, maintainers will promote these changes to the `main` branch for a stable release.

## 🛡️ Security Vulnerabilities

If you discover a security issue, please **DO NOT** open a public issue. 
Refer to our [SECURITY.md](./SECURITY.md) policy in the root directory for instructions on how to securely report vulnerabilities directly to the maintainers.
