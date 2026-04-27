# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| 1.0.x | ✅ Yes |

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it responsibly.

### How to Report

1. **Do NOT open a public GitHub issue** for security vulnerabilities.
2. Send an email to the maintainer with:
   - A description of the vulnerability.
   - Steps to reproduce it.
   - The potential impact.
   - Any suggested fix (if applicable).

### What to Expect

- You will receive an acknowledgment within **48 hours**.
- A fix will be prioritized and released as soon as possible.
- You will be credited in the changelog (unless you prefer to remain anonymous).

## Security Best Practices for Users

### API Keys

- **Never commit your `.env` file** to version control. The `.gitignore` is configured to exclude it.
- Use the `.env.example` file as a template — it contains only placeholder values.
- Rotate your API keys periodically.
- Use keys with the minimum required permissions.

### Nmap Usage

- Port scanning requires **explicit authorization** from the target owner.
- Some scan types (OS detection with `-O`) may require **administrator/root privileges**.
- Be aware of your local laws regarding network scanning.

### General

- Keep your Python dependencies up to date (`pip install --upgrade -r requirements.txt`).
- Only run this tool against systems you own or have explicit written permission to test.
- Review plugin source code before adding third-party plugins to your installation.
