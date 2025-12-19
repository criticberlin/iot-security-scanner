import nmap
from typing import List, Dict


def discover_network(subnet: str) -> List[Dict[str, str]]:
    discovered_devices = []
    
    try:
        nm = nmap.PortScanner()
        print(f"[*] Scanning subnet: {subnet}")
        
        nm.scan(hosts=subnet, arguments='-sn -T4')
        
        for host in nm.all_hosts():
            if nm[host].state() == 'up':
                device_info = {
                    'ip': host,
                    'mac': '',
                    'vendor': '',
                    'hostname': ''
                }
                
                if 'addresses' in nm[host]:
                    if 'mac' in nm[host]['addresses']:
                        device_info['mac'] = nm[host]['addresses']['mac']
                
                if 'vendor' in nm[host]:
                    mac_addr = device_info['mac']
                    if mac_addr and mac_addr in nm[host]['vendor']:
                        device_info['vendor'] = nm[host]['vendor'][mac_addr]
                
                if 'hostnames' in nm[host] and nm[host]['hostnames']:
                    device_info['hostname'] = nm[host]['hostnames'][0]['name']
                
                discovered_devices.append(device_info)
                print(f"[+] Found device: {host}")
        
        print(f"[*] Discovery complete. Found {len(discovered_devices)} device(s)")
        
    except Exception as e:
        print(f"[!] Error during network discovery: {e}")
    
    return discovered_devices


def get_device_label(device_info: Dict[str, str]) -> str:
    ip = device_info.get('ip', 'Unknown')
    vendor = device_info.get('vendor', '')
    hostname = device_info.get('hostname', '')
    
    if hostname:
        return f"{hostname} ({ip})"
    elif vendor:
        return f"{vendor} Device ({ip})"
    else:
        return f"IoT Device ({ip})"
