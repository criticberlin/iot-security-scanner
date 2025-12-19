from typing import Dict, List
from enum import Enum


class RiskLevel(Enum):
    NONE = "None"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


def analyze_risk(device_data: Dict[str, any]) -> Dict[str, any]:
    risk_score = 0
    issues = []
    recommendations = []
    
    open_ports = device_data.get('open_ports', [])
    ssh_vulnerable = device_data.get('ssh_vulnerable', False)
    telnet_vulnerable = device_data.get('telnet_vulnerable', False)
    telnet_open = device_data.get('telnet_open', False)
    
    if telnet_open and telnet_vulnerable:
        risk_score += 80
        issues.append("Telnet enabled with default/weak credentials")
        recommendations.append("CRITICAL: Disable Telnet and use SSH instead")
        recommendations.append("Change default credentials immediately")
    elif telnet_open:
        risk_score += 60
        issues.append("Telnet service is enabled (insecure protocol)")
        recommendations.append("Disable Telnet - it transmits data in plain text")
        recommendations.append("Use SSH for secure remote access")
    
    if ssh_vulnerable:
        risk_score += 50
        issues.append("SSH accessible with default/weak credentials")
        recommendations.append("Change SSH credentials to strong passwords")
        recommendations.append("Enable SSH key-based authentication")
        recommendations.append("Disable password authentication")
    
    if 80 in open_ports or 8080 in open_ports:
        risk_score += 10
        issues.append("HTTP service running (unencrypted)")
        recommendations.append("Enable HTTPS for web interface")
        recommendations.append("Redirect HTTP to HTTPS")
    
    if 443 in open_ports or 8443 in open_ports:
        risk_score += 5
        recommendations.append("Ensure HTTPS uses valid certificates")
        recommendations.append("Disable weak TLS/SSL protocols and ciphers")
    
    if not open_ports:
        recommendations.append("No common services detected - device appears secure")
    
    if ssh_vulnerable or telnet_open:
        recommendations.append("Implement network segmentation for IoT devices")
        recommendations.append("Use firewall rules to restrict access")
        recommendations.append("Enable logging and monitoring")
    
    risk_level = _calculate_risk_level(risk_score)
    
    return {
        'risk_level': risk_level.value,
        'risk_score': min(risk_score, 100),
        'issues': issues,
        'recommendations': list(dict.fromkeys(recommendations))
    }


def _calculate_risk_level(score: int) -> RiskLevel:
    if score >= 80:
        return RiskLevel.CRITICAL
    elif score >= 60:
        return RiskLevel.HIGH
    elif score >= 30:
        return RiskLevel.MEDIUM
    elif score > 0:
        return RiskLevel.LOW
    else:
        return RiskLevel.NONE


def generate_summary_statistics(scan_results: List[Dict[str, any]]) -> Dict[str, any]:
    total_devices = len(scan_results)
    risk_distribution = {
        'critical': 0,
        'high': 0,
        'medium': 0,
        'low': 0,
        'none': 0
    }
    
    vulnerable_devices = 0
    telnet_enabled = 0
    
    for device in scan_results:
        risk_level = device.get('risk_level', 'None').lower()
        if risk_level in risk_distribution:
            risk_distribution[risk_level] += 1
        
        if device.get('ssh_vulnerable') or device.get('telnet_vulnerable'):
            vulnerable_devices += 1
        
        if device.get('telnet_open'):
            telnet_enabled += 1
    
    return {
        'total_devices': total_devices,
        'vulnerable_devices': vulnerable_devices,
        'telnet_enabled_count': telnet_enabled,
        'risk_distribution': risk_distribution
    }
