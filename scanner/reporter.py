import json
from datetime import datetime
from typing import List, Dict
import os


def generate_report(
    scan_results: List[Dict[str, any]],
    summary: Dict[str, any],
    output_path: str = None
) -> str:
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"reports/scan_report_{timestamp}.json"
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    report = {
        'project_info': {
            'title': 'IoT Home Network Security Scanner',
            'course': 'Cyber Information Security Course Final Project',
            'university': 'El Sewedy University Of Technology - SU TECH'
        },
        'scan_metadata': {
            'timestamp': datetime.now().isoformat(),
            'scanner_version': '1.0.0',
            'purpose': 'Educational IoT Security Assessment'
        },
        'summary': summary,
        'devices': scan_results
    }
    
    with open(output_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n[*] Report generated: {output_path}")
    
    return output_path


def print_summary_report(scan_results: List[Dict[str, any]], summary: Dict[str, any]):
    print("\n" + "="*70)
    print("IoT Home Network Security Scanner")
    print("Cyber Information Security Course Final Project")
    print("="*70)
    
    print(f"\nTotal Devices Scanned: {summary['total_devices']}")
    print(f"Vulnerable Devices: {summary['vulnerable_devices']}")
    print(f"Devices with Telnet Enabled: {summary['telnet_enabled_count']}")
    
    print("\nRisk Distribution:")
    risk_dist = summary['risk_distribution']
    print(f"  Critical: {risk_dist['critical']}")
    print(f"  High:     {risk_dist['high']}")
    print(f"  Medium:   {risk_dist['medium']}")
    print(f"  Low:      {risk_dist['low']}")
    print(f"  None:     {risk_dist['none']}")
    
    print("\n" + "-"*70)
    print("DEVICE DETAILS")
    print("-"*70)
    
    for idx, device in enumerate(scan_results, 1):
        print(f"\n[Device {idx}] {device.get('device_label', 'Unknown Device')}")
        print(f"  IP Address: {device.get('ip', 'N/A')}")
        print(f"  MAC Address: {device.get('mac', 'N/A')}")
        print(f"  Risk Level: {device.get('risk_level', 'Unknown')}")
        
        open_ports = device.get('open_ports', [])
        if open_ports:
            print(f"  Open Ports: {', '.join(map(str, open_ports))}")
        else:
            print(f"  Open Ports: None detected")
        
        issues = device.get('issues', [])
        if issues:
            print(f"  Security Issues:")
            for issue in issues:
                print(f"    - {issue}")
        
        recommendations = device.get('recommendations', [])
        if recommendations:
            print(f"  Recommendations:")
            for rec in recommendations[:3]:
                print(f"    - {rec}")
            if len(recommendations) > 3:
                print(f"    ... and {len(recommendations) - 3} more")
    
    print("\n" + "="*70)
    print("Scan Complete - Full report saved to JSON file")
    print("="*70 + "\n")


def format_device_report(device: Dict[str, any]) -> Dict[str, any]:
    return {
        'device_label': device.get('device_label', 'Unknown Device'),
        'ip_address': device.get('ip', ''),
        'mac_address': device.get('mac', ''),
        'vendor': device.get('vendor', ''),
        'hostname': device.get('hostname', ''),
        'open_ports': device.get('open_ports', []),
        'services': device.get('services', {}),
        'security_assessment': {
            'risk_level': device.get('risk_level', 'None'),
            'risk_score': device.get('risk_score', 0),
            'issues_found': device.get('issues', []),
            'ssh_vulnerable': device.get('ssh_vulnerable', False),
            'telnet_vulnerable': device.get('telnet_vulnerable', False),
            'telnet_open': device.get('telnet_open', False)
        },
        'recommendations': device.get('recommendations', [])
    }
