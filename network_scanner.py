import nmap
import datetime

def scan_network(network="192.168.1.0/24"):
    print(f"[{datetime.datetime.now()}] 🚀 Starting Advanced Network Scan on {network}")
    print("=" * 70)
    
    nm = nmap.PortScanner()
    # Scan with service detection on top 20 ports
    nm.scan(hosts=network, arguments='-sV -T4 --top-ports 20')
    
    print(f"✅ Found {len(nm.all_hosts())} devices online\n")
    
    for host in sorted(nm.all_hosts(), key=lambda x: [int(i) for i in x.split('.')]):
        hostname = nm[host].hostname() or "Unknown"
        print(f"🔍 {host:15} → {hostname}")
        
        if 'tcp' in nm[host]:
            open_ports = []
            for port in sorted(nm[host]['tcp'].keys()):
                if nm[host]['tcp'][port]['state'] == 'open':
                    service = nm[host]['tcp'][port]['name']
                    version = nm[host]['tcp'][port]['product'] or ''
                    open_ports.append(f"Port {port} ({service} {version})")
            
            if open_ports:
                for p in open_ports:
                    print(f"   └── {p}")
            else:
                print("   └── No common ports open")
        else:
            print("   └── No common ports open")
        
        print("-" * 60)
    
    print(f"\n🏁 Scan completed at {datetime.datetime.now()}")

if __name__ == "__main__":
    scan_network()