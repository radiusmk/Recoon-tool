# Contributing to Recoon Tool

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## 🛠️ How to Contribute

### Reporting Bugs

1. Check the [Issues](https://github.com/radiusmk/Recoon-tool/issues) page to see if the bug has already been reported.
2. If not, open a new issue with:
   - A clear and descriptive title.
   - Steps to reproduce the issue.
   - Expected behavior vs. actual behavior.
   - Your environment (OS, Python version, Nmap version if applicable).

### Suggesting Features

Open an issue with the `enhancement` label and describe:
- What the feature should do.
- Why it would be useful.
- Any relevant API documentation or references.

### Submitting Code

1. **Fork** the repository.
2. **Create a branch** for your feature or fix:
   ```bash
   git checkout -b feature/my-new-plugin
   ```
3. **Make your changes** following the coding standards below.
4. **Test your changes** thoroughly.
5. **Commit** with a clear message:
   ```bash
   git commit -m "Add: new Shodan plugin for host enumeration"
   ```
6. **Push** to your fork:
   ```bash
   git push origin feature/my-new-plugin
   ```
7. Open a **Pull Request** against the `main` branch.

## 📏 Coding Standards

- **Language**: Python 3.8+
- **Style**: Follow [PEP 8](https://peps.python.org/pep-0008/) conventions.
- **Plugin Interface**: All plugins must extend `BasePlugin` and implement:
  - `name` (property) — unique identifier string.
  - `description` (property) — short description of the plugin.
  - `run(target, **kwargs)` — must return a dict with `success` (bool) and either `data` (dict) or `error` (str).
- **Error Handling**: Plugins must catch their own exceptions and return `{"success": False, "error": "message"}` instead of raising.
- **DNS Resolution**: If your plugin queries an API that expects an IP address, resolve the target using `socket.gethostbyname()` inside the plugin.
- **API Keys**: Use `config.py` and environment variables (`.env`) for any secrets. Never hardcode keys.

## 🧩 Adding a New Plugin

1. Create a new file in `plugins/` (e.g., `plugins/my_plugin.py`).
2. Inherit from `BasePlugin`:

```python
from plugins.base_plugin import BasePlugin

class MyPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "my_plugin"

    @property
    def description(self) -> str:
        return "What this plugin does"

    def run(self, target: str, **kwargs) -> dict:
        try:
            # Your logic
            return {"success": True, "data": {"Key": "Value"}}
        except Exception as e:
            return {"success": False, "error": str(e)}
```

3. If the plugin requires an API key:
   - Add the key to `config.py` (`Config` class).
   - Add a placeholder entry to `.env.example`.
   - Document it in `README.md`.

4. The plugin will be auto-discovered — no registration needed.

## 📝 Commit Message Convention

Use prefixes to categorize your commits:

| Prefix | Usage |
|---|---|
| `Add:` | New feature or plugin |
| `Fix:` | Bug fix |
| `Update:` | Improvement to existing feature |
| `Docs:` | Documentation changes |
| `Refactor:` | Code restructuring without behavior change |
| `Remove:` | Removing a feature or file |

**Examples:**
```
Add: Shodan plugin for host enumeration
Fix: ipinfo 404 error when target is a hostname
Update: improve whois output to show all fields
Docs: update README with new plugin table
```

## ⚖️ Code of Conduct

- Be respectful and constructive in all interactions.
- This tool is intended for **authorized security testing only**. Do not submit code designed to facilitate unauthorized access.
- Respect API rate limits and terms of service of third-party providers.

## 💬 Questions?

If you have any questions, feel free to open a [Discussion](https://github.com/radiusmk/Recoon-tool/discussions) or an issue.
