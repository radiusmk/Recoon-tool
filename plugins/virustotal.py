import requests
import socket
from plugins.base_plugin import BasePlugin
from config import Config

class VirusTotalPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "virustotal"

    @property
    def description(self) -> str:
        return "Checks IP reputation using VirusTotal API (Requires API Key)"

    def run(self, target: str, **kwargs) -> dict:
        api_key = Config.VIRUSTOTAL_API_KEY
        if not api_key:
            return {"success": False, "error": "VirusTotal API key is not configured in .env"}

        try:
            ip_target = socket.gethostbyname(target)
        except socket.gaierror:
            return {"success": False, "error": f"Could not resolve {target} to an IP address"}

        url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_target}"
        headers = {
            "accept": "application/json",
            "x-apikey": api_key
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 401:
                return {"success": False, "error": "Invalid VirusTotal API Key"}
            elif response.status_code == 404:
                return {"success": True, "data": {"Message": "No data found for this IP on VirusTotal"}}
            
            response.raise_for_status()
            data = response.json()
            
            attributes = data.get('data', {}).get('attributes', {})
            stats = attributes.get('last_analysis_stats', {})
            
            return {
                "success": True,
                "data": {
                    "Harmless": stats.get("harmless", 0),
                    "Malicious": stats.get("malicious", 0),
                    "Suspicious": stats.get("suspicious", 0),
                    "Undetected": stats.get("undetected", 0),
                    "Reputation Score": attributes.get("reputation", 0)
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
