# 🔍 Recoon Tool

A modular Python-based reconnaissance tool for gathering intelligence about websites and IP addresses. Built with a plugin architecture that makes it easy to extend with new data sources.

---

## ✨ Features

- **Modular Plugin Architecture** — Add or remove reconnaissance modules without touching the core code.
- **WHOIS Lookup** — Full domain/IP registration data.
- **IP Geolocation** — Location data via [ip-api.com](https://ip-api.com) and [ipinfo.io](https://ipinfo.io).
- **IP Reputation** — Threat intelligence from [VirusTotal](https://www.virustotal.com) and [GreyNoise](https://www.greynoise.io).
- **Port Scanning** — Nmap-powered scanning with multiple profiles (common, extended, specific ports).
- **Service & OS Detection** — Identify running services and operating systems on target hosts.
- **Interactive TUI** — User-friendly text interface with menus, progress indicators, and formatted tables.
- **Smart DNS Resolution** — Automatically resolves hostnames to IPs for consistent results across all plugins.
- **Ping Bypass** — Automatically offers to retry scans with `-Pn` when hosts block ICMP probes.

## 📋 Prerequisites

- **Python 3.8+**
- **Nmap** (optional, required only for port scanning) — [Download here](https://nmap.org/download.html)

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/radiusmk/Recoon-tool.git
cd Recoon-tool
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` with your keys:

```env
VIRUSTOTAL_API_KEY=your_virustotal_key_here
GREYNOISE_API_KEY=your_greynoise_key_here
```

> **Where to get free API keys:**
> - VirusTotal: [https://www.virustotal.com/gui/join-us](https://www.virustotal.com/gui/join-us)
> - GreyNoise Community: [https://www.greynoise.io/plans/community](https://www.greynoise.io/plans/community)

### 5. Install Nmap (optional)

For port scanning functionality, install Nmap on your system:

- **Windows**: Download the installer from [nmap.org](https://nmap.org/download.html)
- **Linux (Debian/Ubuntu)**: `sudo apt install nmap`
- **macOS**: `brew install nmap`

## 📖 Usage

### Interactive Mode (TUI)

Launch without arguments or with `--interactive` to get a guided menu:

```bash
python main.py
python main.py --interactive
```

The TUI will guide you through:
1. Entering the target IP or hostname
2. Choosing which modules to run (All, OSINT only, or Nmap only)
3. Selecting the Nmap scan profile (if applicable)

### Command Line Mode (CLI)

#### Basic OSINT scan (no port scanning)

```bash
python main.py -t example.com
```

#### OSINT + Port scan (common ports)

```bash
python main.py -t example.com --scan
python main.py -t example.com --scan common
```

#### Extended port scan (all 65535 ports)

```bash
python main.py -t example.com --scan extended
```

#### Scan specific ports only

```bash
python main.py -t example.com --scan 22,80,443,8080
```

### CLI Reference

| Argument | Description |
|---|---|
| `-t`, `--target` | Target IP address or hostname |
| `--interactive` | Launch interactive TUI mode |
| `--scan [TYPE]` | Enable Nmap scanning. Options: `common` (default), `extended`, or a comma-separated list of ports |
| `-h`, `--help` | Show help message |

## 🧩 Plugins

| Plugin | Source | API Key Required | Description |
|---|---|---|---|
| `whois` | python-whois | No | Domain registration and WHOIS records |
| `ip_api` | ip-api.com | No | IP geolocation, ISP, and ASN info |
| `ipinfo` | ipinfo.io | No | IP geolocation and hostname data |
| `virustotal` | virustotal.com | **Yes** | IP reputation and threat analysis |
| `greynoise` | greynoise.io | **Yes** | Internet noise classification (benign/malicious) |
| `port_scanner` | Nmap | No (requires Nmap binary) | Port scanning, service and OS detection |

### Execution Order

1. **WHOIS** — Domain/IP registration data (runs first)
2. **OSINT modules** — ip_api, ipinfo, virustotal, greynoise
3. **Port Scanner** — Nmap scan (runs last, only when explicitly requested)

## 🔌 Creating a Custom Plugin

Create a new file in the `plugins/` directory that extends `BasePlugin`:

```python
from plugins.base_plugin import BasePlugin

class MyCustomPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "my_plugin"

    @property
    def description(self) -> str:
        return "Description of what this plugin does"

    def run(self, target: str, **kwargs) -> dict:
        # Your logic here
        return {
            "success": True,
            "data": {
                "Key": "Value"
            }
        }
```

The plugin will be **automatically discovered** and loaded at runtime — no registration needed.

## 📁 Project Structure

```
Recoon-tool/
├── main.py                  # Entry point (CLI + TUI)
├── plugin_manager.py        # Dynamic plugin loader
├── config.py                # Environment/config management
├── requirements.txt         # Python dependencies
├── .env.example             # API key template
├── .gitignore               # Git ignore rules
├── plugins/
│   ├── __init__.py
│   ├── base_plugin.py       # Abstract base class for plugins
│   ├── whois_plugin.py      # WHOIS lookup
│   ├── ip_api.py            # ip-api.com integration
│   ├── ipinfo.py            # ipinfo.io integration
│   ├── virustotal.py        # VirusTotal API
│   ├── greynoise_plugin.py  # GreyNoise Community API
│   └── port_scanner.py      # Nmap wrapper
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
└── LICENSE
```

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## ⚠️ Disclaimer

This tool is intended for **authorized security testing and educational purposes only**. Always ensure you have explicit permission before scanning any target. Unauthorized scanning may violate laws and regulations in your jurisdiction. The authors assume no liability for misuse of this tool.
