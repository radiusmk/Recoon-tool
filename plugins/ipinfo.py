import requests
import socket
from plugins.base_plugin import BasePlugin

class IpInfoPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "ipinfo"

    @property
    def description(self) -> str:
        return "Gathers geolocation and network data using ipinfo.io"

    def run(self, target: str, **kwargs) -> dict:
        try:
            ip_target = socket.gethostbyname(target)
        except socket.gaierror:
            return {"success": False, "error": f"Could not resolve {target} to an IP address"}

        url = f"https://ipinfo.io/{ip_target}/json"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if 'error' in data:
                return {"success": False, "error": data['error'].get('message', 'Unknown error')}

            return {
                "success": True,
                "data": {
                    "IP": data.get("ip"),
                    "Hostname": data.get("hostname"),
                    "City": data.get("city"),
                    "Region": data.get("region"),
                    "Country": data.get("country"),
                    "Location": data.get("loc"),
                    "Organization": data.get("org"),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
