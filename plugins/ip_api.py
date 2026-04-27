import requests
import socket
from plugins.base_plugin import BasePlugin

class IpApiPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "ip_api"

    @property
    def description(self) -> str:
        return "Gathers basic IP/WHOIS info using ip-api.com"

    def run(self, target: str, **kwargs) -> dict:
        try:
            ip_target = socket.gethostbyname(target)
        except socket.gaierror:
            return {"success": False, "error": f"Could not resolve {target} to an IP address"}

        url = f"http://ip-api.com/json/{ip_target}"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            if data.get('status') == 'success':
                return {
                    "success": True,
                    "data": {
                        "Country": data.get("country"),
                        "Region": data.get("regionName"),
                        "City": data.get("city"),
                        "ISP": data.get("isp"),
                        "Organization": data.get("org"),
                        "AS": data.get("as")
                    }
                }
            else:
                 return {"success": False, "error": data.get('message', 'Unknown error')}
        except Exception as e:
            return {"success": False, "error": str(e)}
