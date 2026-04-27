import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from prompt_toolkit.shortcuts import radiolist_dialog, input_dialog
from rich.prompt import Confirm
from plugin_manager import PluginManager

console = Console()

def display_results(plugin_name, result):
    if not result['success']:
        console.print(f"[bold red]Error in {plugin_name}:[/bold red] {result.get('error')}")
        return

    data = result.get('data', {})
    
    if plugin_name == 'port_scanner':
        console.print(Panel(f"[bold blue]Nmap Scan Results[/bold blue]"))
        console.print(f"Host State: {data.get('state')}")
        
        if data.get('os_matches'):
            console.print("\n[bold]OS Matches:[/bold]")
            for os in data['os_matches'][:3]: # Show top 3
                console.print(f"- {os['name']} (Accuracy: {os['accuracy']}%)")

        if data.get('open_ports'):
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("Port")
            table.add_column("Protocol")
            table.add_column("Service")
            table.add_column("Version")
            
            for p in data['open_ports']:
                table.add_row(str(p['port']), p['protocol'], p['service'], p['version'])
            console.print(table)
        else:
             console.print("[yellow]No open ports found.[/yellow]")
             
    else:
        # Generic display for OSINT tools
        table = Table(title=f"Results from {plugin_name}", show_header=True, header_style="bold green")
        table.add_column("Property")
        table.add_column("Value")
        
        for key, value in data.items():
            table.add_row(str(key), str(value))
        
        console.print(table)


def run_tui():
    console.print(Panel("[bold cyan]Welcome to the Recon Tool[/bold cyan]\nInteractive Mode", expand=False))
    
    target = input_dialog(
        title='Target Selection',
        text='Please enter the IP address or hostname to scan:',
    ).run()

    if not target:
        console.print("[red]No target provided. Exiting.[/red]")
        return

    manager = PluginManager()
    plugins = manager.get_all_plugins()
    
    choices = [
        ('all', 'Run All Plugins'),
        ('osint', 'Run OSINT Only (ip_api, ipinfo, virustotal)'),
        ('nmap', 'Run Nmap Port Scan Only')
    ]
    
    action = radiolist_dialog(
        title="Scan Type",
        text="What kind of scan would you like to perform?",
        values=choices
    ).run()

    if not action:
        return

    # Nmap specific options
    scan_kwargs = {}
    if action in ['all', 'nmap']:
        nmap_choices = [
            ('common', 'Common Ports (Fast)'),
            ('extended', 'Extended Scan (All Ports, Slower)'),
            ('specific', 'Specific Ports')
        ]
        scan_type = radiolist_dialog(
            title="Nmap Options",
            text="Select Nmap scan profile:",
            values=nmap_choices
        ).run()
        
        if not scan_type:
            return
            
        scan_kwargs['scan_type'] = scan_type
        if scan_type == 'specific':
            ports = input_dialog(
                title='Specific Ports',
                text='Enter ports separated by comma (e.g., 22,80,443):',
            ).run()
            scan_kwargs['ports'] = ports

    def plugin_sort_key(item):
        name = item[0]
        if name == 'whois': return 0
        if name == 'port_scanner': return 99
        return 50

    with console.status(f"[bold green]Scanning target {target}...[/bold green]") as status:
        for name, plugin in sorted(plugins.items(), key=plugin_sort_key):
            if action == 'osint' and name == 'port_scanner':
                continue
            if action == 'nmap' and name != 'port_scanner':
                continue
                
            status.update(f"[bold green]Running {name}...[/bold green]")
            result = plugin.run(target, **scan_kwargs)

            if not result.get('success') and 'blocking ping probes' in result.get('error', ''):
                retry = Confirm.ask(f"\n[bold yellow]The host {target} is blocking ping probes. Do you want to retry the scan ignoring ping (-Pn)?[/bold yellow]")
                if retry:
                    scan_kwargs['skip_ping'] = True
                    status.update(f"[bold green]Retrying {name} without ping (-Pn)...[/bold green]")
                    result = plugin.run(target, **scan_kwargs)

            display_results(name, result)


def main():
    import socket
    parser = argparse.ArgumentParser(description="Modular Reconnaissance Tool")
    parser.add_argument("-t", "--target", help="Target IP or hostname")
    parser.add_argument("--interactive", action="store_true", help="Launch interactive TUI mode")
    parser.add_argument("--scan", nargs="?", const="common", metavar="TYPE_OR_PORTS", 
                        help="Enable Nmap scanning. Use '--scan common' (default), '--scan extended', or specify ports e.g. '--scan 22,80,443'")
    
    args = parser.parse_args()

    if args.interactive or not args.target:
        run_tui()
    else:
        # Basic CLI mode
        target = args.target
        console.print(f"[bold cyan]Scanning target: {target}[/bold cyan]")
        try:
            resolved_ip = socket.gethostbyname(target)
            if resolved_ip != target:
                console.print(f"[bold cyan]Resolved IP: {resolved_ip}[/bold cyan]")
        except socket.gaierror:
            console.print(f"[bold red]Could not resolve {target}[/bold red]")

        manager = PluginManager()
        
        def plugin_sort_key(item):
            name = item[0]
            if name == 'whois': return 0
            if name == 'port_scanner': return 99
            return 50
            
        for name, plugin in sorted(manager.get_all_plugins().items(), key=plugin_sort_key):
            if name == 'port_scanner' and not args.scan:
                continue

            console.print(f"\n[bold yellow]--- Running {name} ---[/bold yellow]")
            
            scan_kwargs = {}
            if name == 'port_scanner' and args.scan:
                if args.scan.lower() == 'common':
                    scan_kwargs['scan_type'] = 'common'
                elif args.scan.lower() == 'extended':
                    scan_kwargs['scan_type'] = 'extended'
                else:
                    scan_kwargs['scan_type'] = 'specific'
                    scan_kwargs['ports'] = args.scan

            with console.status(f"[bold green]Waiting for {name} to finish...[/bold green]"):
                result = plugin.run(target, **scan_kwargs)
                
            if not result.get('success') and 'blocking ping probes' in result.get('error', ''):
                retry = Confirm.ask(f"\n[bold yellow]The host {target} is blocking ping probes. Do you want to retry the scan ignoring ping (-Pn)?[/bold yellow]")
                if retry:
                    scan_kwargs['skip_ping'] = True
                    with console.status(f"[bold green]Retrying {name} without ping (-Pn)...[/bold green]"):
                        result = plugin.run(target, **scan_kwargs)
                        
            display_results(name, result)

if __name__ == "__main__":
    main()
