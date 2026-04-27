# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-04-27

### Added

- **Core Architecture**: Modular plugin system with dynamic auto-discovery of plugins.
- **Plugin: WHOIS** — Full WHOIS lookup for domains and IPs using `python-whois`.
- **Plugin: IP-API** — IP geolocation, ISP, and ASN data from `ip-api.com`.
- **Plugin: IPInfo** — IP geolocation and hostname data from `ipinfo.io`.
- **Plugin: VirusTotal** — IP reputation analysis via VirusTotal API v3. Requires API key.
- **Plugin: GreyNoise** — Internet noise classification via GreyNoise Community API. Requires API key.
- **Plugin: Port Scanner** — Nmap-based port scanning with three profiles:
  - `common` — Scans most common ports (21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389, 8080).
  - `extended` — Scans all 65535 ports with faster timing.
  - `specific` — User-defined port list.
- **Service & OS Detection** — Nmap `-sV` and `-O` flags for version and OS fingerprinting.
- **Interactive TUI** — Menu-driven text interface using `rich` and `prompt_toolkit`.
- **CLI Mode** — Full command-line support with `argparse`.
- **DNS Resolution** — Automatic hostname-to-IP resolution across all plugins for consistent results.
- **Resolved IP Display** — Shows the resolved IP address when scanning a domain name.
- **Ping Bypass** — Automatically prompts to retry with `-Pn` when hosts block ICMP probes.
- **Plugin Execution Order** — WHOIS runs first, port scanner runs last.
- **Progress Indicators** — Animated spinners during plugin execution.
- **API Key Management** — Secure key storage via `.env` file using `python-dotenv`.
- **Project Documentation** — README, CONTRIBUTING, CHANGELOG, SECURITY, and LICENSE files.
