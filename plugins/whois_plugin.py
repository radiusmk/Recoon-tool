import whois
from plugins.base_plugin import BasePlugin

class WhoisPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "whois"

    @property
    def description(self) -> str:
        return "Gathers complete WHOIS records for a domain or IP using python-whois"

    def run(self, target: str, **kwargs) -> dict:
        try:
            w = whois.whois(target)
            data = {}
            
            # Iterate through all available attributes returned by python-whois
            for key, value in w.items():
                if value and key != "text":
                    formatted_key = key.replace('_', ' ').title()
                    
                    if isinstance(value, list):
                        data[formatted_key] = ", ".join(str(v) for v in value)
                    else:
                        data[formatted_key] = str(value)
            
            # If no structured data is found, but raw text exists
            if not data and w.text:
                 data["Raw Info"] = "Raw data available but not parsed."
                 
            if not data:
                 return {"success": False, "error": "No WHOIS data could be retrieved for this target."}

            return {"success": True, "data": data}
            
        except Exception as e:
            return {"success": False, "error": f"WHOIS error: {str(e)}"}
