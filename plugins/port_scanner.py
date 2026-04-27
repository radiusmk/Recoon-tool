import nmap
from plugins.base_plugin import BasePlugin

class PortScannerPlugin(BasePlugin):
    @property
    def name(self) -> str:
        return "port_scanner"

    @property
    def description(self) -> str:
        return "Performs port scanning and service detection using Nmap"

    def run(self, target: str, **kwargs) -> dict:
        scan_type = kwargs.get('scan_type', 'common')
        specific_ports = kwargs.get('ports', None)

        try:
            nm = nmap.PortScanner()
        except nmap.PortScannerError:
             return {"success": False, "error": "Nmap not found. Is it installed on your system?"}

        # Determine arguments
        arguments = "-sV -O" # Service version and OS detection
        if kwargs.get('skip_ping'):
            arguments += " -Pn"

        ports = None

        if scan_type == 'specific' and specific_ports:
            ports = specific_ports
        elif scan_type == 'common':
            ports = "21,22,23,25,53,80,110,143,443,445,3389,8080"
        elif scan_type == 'extended':
             arguments += " -p- -T4" # All ports, faster timing

        try:
            # Note: OS detection requires root/admin privileges
            if ports:
                nm.scan(target, ports, arguments=arguments)
            else:
                 nm.scan(target, arguments=arguments)

            if target not in nm.all_hosts():
                return {"success": False, "error": f"Host {target} seems down or blocking ping probes."}
            
            host_info = nm[target]
            results = {
                "state": host_info.state(),
                "open_ports": [],
                "os_matches": []
            }

            # Extract OS info
            if 'osmatch' in host_info:
                for os in host_info['osmatch']:
                    results['os_matches'].append({
                        "name": os['name'],
                        "accuracy": os['accuracy']
                    })

            # Extract Ports and Services
            for proto in host_info.all_protocols():
                lport = host_info[proto].keys()
                for port in sorted(lport):
                    port_state = host_info[proto][port]
                    if port_state['state'] == 'open':
                         results['open_ports'].append({
                             "port": port,
                             "protocol": proto,
                             "service": port_state.get('name', 'unknown'),
                             "version": port_state.get('version', '')
                         })

            return {"success": True, "data": results}

        except Exception as e:
            return {"success": False, "error": str(e)}
