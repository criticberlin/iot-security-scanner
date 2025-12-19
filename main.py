#!/usr/bin/env python3

import sys
import json
import os
from scanner import (
    discover_network,
    scan_ports,
    check_ssh_credentials,
    check_telnet_credentials,
    analyze_risk,
    generate_report
)
from scanner.discovery import get_device_label
from scanner.reporter import print_summary_report, format_device_report
from scanner.risk_engine import generate_summary_statistics


def load_credentials(filepath: str = "data/default_credentials.json"):
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            return [(c['username'], c['password']) for c in data['credentials']]
    except Exception as e:
        print(f"[!] Error loading credentials: {e}")
        return []


def scan_device(device_info, credentials):
    ip = device_info['ip']
    
    print(f"\n{'='*70}")
    print(f"Scanning: {get_device_label(device_info)}")
    print(f"{'='*70}")
    
    port_results = scan_ports(ip)
    
    device_data = {
        **device_info,
        'device_label': get_device_label(device_info),
        'open_ports': port_results['open_ports'],
        'services': port_results['services'],
        'ssh_vulnerable': False,
        'telnet_vulnerable': False,
        'telnet_open': False
    }
    
    if 22 in port_results['open_ports']:
        ssh_result = check_ssh_credentials(ip, credentials=credentials)
        device_data['ssh_vulnerable'] = ssh_result['vulnerable']
        if ssh_result['vulnerable']:
            device_data['ssh_matched_creds'] = ssh_result['matched_credentials']
    
    if 23 in port_results['open_ports']:
        device_data['telnet_open'] = True
        telnet_result = check_telnet_credentials(ip, credentials=credentials)
        device_data['telnet_vulnerable'] = telnet_result['vulnerable']
        if telnet_result['vulnerable']:
            device_data['telnet_matched_creds'] = telnet_result['matched_credentials']
    
    risk_analysis = analyze_risk(device_data)
    device_data.update(risk_analysis)
    
    return device_data


def main():
    print("\n" + "="*70)
    print(" IoT Home Network Security Scanner")
    print(" Cyper Information Security Course Final Project")
    print("="*70 + "\n")
    
    if len(sys.argv) < 2:
        print("Usage: python main.py <subnet>")
        print("Example: python main.py 192.168.1.0/24")
        sys.exit(1)
    
    subnet = sys.argv[1]
    
    print(f"[*] Target Subnet: {subnet}")
    print(f"[*] This scan is for educational and defensive purposes only\n")
    
    credentials = load_credentials()
    print(f"[*] Loaded {len(credentials)} credential pairs for testing\n")
    
    print("Network Discovery")
    print("-" * 70)
    devices = discover_network(subnet)
    
    if not devices:
        print("\n[!] No devices found on the network")
        print("[*] Scan complete\n")
        sys.exit(0)
    
    print("Vulnerability Scanning")
    print("-" * 70)
    
    scan_results = []
    for device in devices:
        try:
            result = scan_device(device, credentials)
            scan_results.append(result)
        except Exception as e:
            print(f"[!] Error scanning {device['ip']}: {e}")
            continue
    
    print("Report Generation")
    print("-" * 70)
    
    summary = generate_summary_statistics(scan_results)
    
    formatted_results = [format_device_report(device) for device in scan_results]
    
    report_path = generate_report(formatted_results, summary)
    
    print_summary_report(scan_results, summary)
    
    print(f"[*] Full report saved to: {report_path}")
    print(f"[*] Scan completed successfully\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Scan interrupted by user")
        print("[*] Exiting...\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] Fatal error: {e}")
        sys.exit(1)
