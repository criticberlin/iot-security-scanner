import nmap
from typing import List, Dict


IOT_PORTS = {
    22: 'SSH',
    23: 'Telnet',
    80: 'HTTP',
    443: 'HTTPS',
    8080: 'HTTP-Alt',
    8443: 'HTTPS-Alt'
}


def scan_ports(ip_address: str, ports: List[int] = None) -> Dict[str, any]:
    if ports is None:
        ports = list(IOT_PORTS.keys())
    
    port_string = ','.join(map(str, ports))
    
    scan_result = {
        'ip': ip_address,
        'open_ports': [],
        'services': {}
    }
    
    try:
        nm = nmap.PortScanner()
        print(f"[*] Scanning ports on {ip_address}...")
        
        nm.scan(hosts=ip_address, ports=port_string, arguments='-T4 -sV')
        
        if ip_address in nm.all_hosts():
            for proto in nm[ip_address].all_protocols():
                ports_list = nm[ip_address][proto].keys()
                
                for port in ports_list:
                    port_state = nm[ip_address][proto][port]['state']
                    
                    if port_state == 'open':
                        scan_result['open_ports'].append(port)
                        
                        service_name = nm[ip_address][proto][port].get('name', 'unknown')
                        product = nm[ip_address][proto][port].get('product', '')
                        version = nm[ip_address][proto][port].get('version', '')
                        
                        service_info = service_name
                        if product:
                            service_info = f"{product}"
                            if version:
                                service_info += f" {version}"
                        
                        scan_result['services'][port] = service_info
                        print(f"[+] Port {port} open: {service_info}")
        
        if scan_result['open_ports']:
            print(f"[*] Found {len(scan_result['open_ports'])} open port(s)")
        else:
            print(f"[-] No open ports found")
            
    except Exception as e:
        print(f"[!] Error scanning {ip_address}: {e}")
    
    return scan_result


def get_port_description(port: int) -> str:
    return IOT_PORTS.get(port, f"Port {port}")
