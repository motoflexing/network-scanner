import nmap
import datetime

def scan_network(network="192.168.1.0/24"):
    print(f"[{datetime.datetime.now()}] Starting FULL scan on {network}\n")
    
    nm = nmap.PortScanner()
    # -sV = service/version detection, -T4 = faster, --top-ports 20 = common ports only
    nm.scan(hosts=network, arguments='-sV -T4 --top-ports 20')
    
    print(f"Found {len(nm.all_hosts())} devices online:\n")
    
    for host in sorted(nm.all_hosts(), key=lambda x: [int(i) for i in x.split('.')]):
        hostname = nm[host].hostname() or "Unknown"
        print(f"🔍 {host:15} → {hostname}")
        
        if nm[host].state() == 'up':
            open_ports = nm[host].all_protocols()
            if 'tcp' in nm[host]:
                for port in sorted(nm[host]['tcp'].keys()):
                    service = nm[host]['tcp'][port]['name']
                    version = nm[host]['tcp'][port]['product'] or ''
                    print(f"   └── Port {port:5} open → {service} {version}")
        
        print("-" * 60)
    
    print(f"\nScan completed at {datetime.datetime.now()}")

if __name__ == "__main__":
    scan_network()