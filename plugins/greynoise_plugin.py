import requests
import socket
from plugins.base_plugin import BasePlugin
from config import Config

class GreyNoisePlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "greynoise"

    @property
    def description(self) -> str:
        return "Checks GreyNoise Community API for IP noise/classification (Requires API Key)"

    def run(self, target: str, **kwargs) -> dict:
        api_key = Config.GREYNOISE_API_KEY
        if not api_key:
            return {"success": False, "error": "GreyNoise API key is not configured in .env"}

        try:
            ip_target = socket.gethostbyname(target)
        except socket.gaierror:
            return {"success": False, "error": f"Could not resolve {target} to an IP address"}

        url = f"https://api.greynoise.io/v3/community/{ip_target}"
        headers = {
            "accept": "application/json",
            "key": api_key
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 401:
                return {"success": False, "error": "Invalid GreyNoise API Key or Unauthorized"}
            elif response.status_code == 404:
                return {"success": True, "data": {"Message": "No noise or RIOT data found for this IP on GreyNoise"}}
            elif response.status_code == 429:
                return {"success": False, "error": "GreyNoise Rate limit exceeded"}

            response.raise_for_status()
            data = response.json()
            
            # The Community API usually returns fields like ip, noise, riot, classification, name, link, message.
            result_data = {}
            if data.get("classification"):
                result_data["Classification"] = data.get("classification")
            if data.get("name"):
                result_data["Actor Name"] = data.get("name")
            if data.get("noise") is not None:
                result_data["Is Noise"] = data.get("noise")
            if data.get("riot") is not None:
                result_data["Is RIOT (Benign)"] = data.get("riot")
            if data.get("message"):
                result_data["Message"] = data.get("message")
            
            # Fallback if no specific fields were captured
            if not result_data:
                result_data["Raw Output"] = str(data)

            return {
                "success": True,
                "data": result_data
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
