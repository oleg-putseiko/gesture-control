# Security Policy

## Supported Versions

Currently, the following branches and versions are supported with security updates. As the project evolves, older versions may reach end-of-life (EOL).

| Version | Supported          | Notes |
| ------- | ------------------ | ----- |
| `1.x.x` | :white_check_mark: | Main stable releases |
| `canary`| :white_check_mark: | Active pre-release builds (e.g., `v1.0.0-canary.x`) |
| `< 1.0` | :x:                | Legacy development and alpha builds |

## Reporting a Vulnerability

Security is a top priority. If you discover a potential security vulnerability in the core engine or any of the official plugins, please **do not** open a public issue.

Instead, please report it using one of the following private channels:

1. **GitHub Private Vulnerability Reporting:** Go to the [Security Advisories](../../security/advisories) tab of this repository and click "Report a vulnerability".
2. **Direct Email:** Send a detailed email to [oleg.putseiko@gmail.com](mailto:oleg.putseiko@gmail.com).

### What to Include in Your Report
To help triage and fix the issue quickly, please include:
* A detailed description of the vulnerability and its potential impact.
* Exact steps to reproduce the issue.
* Your environment details (OS, Python version, Node.js version).
* Any proof-of-concept (PoC) scripts, if applicable.

You should expect an initial response or acknowledgment within 48-72 hours. If the vulnerability is confirmed, a patch will be developed and released prior to public disclosure.

## Scope & Third-Party Dependencies

This policy covers the core application architecture, API, and all official plugins maintained within this repository. 

Vulnerabilities originating from third-party upstream dependencies (e.g., OpenCV, MediaPipe, npm modules) are automatically monitored and patched via GitHub Dependabot. However, if you discover a way these dependencies are being *misused* within the project to create an exploit, please report it following the steps above.
