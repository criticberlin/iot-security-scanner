import paramiko
from typing import List, Dict, Tuple
import socket


def check_ssh_credentials(
    ip_address: str,
    port: int = 22,
    credentials: List[Tuple[str, str]] = None,
    timeout: int = 5
) -> Dict[str, any]:
    if credentials is None:
        credentials = []
    
    result = {
        'vulnerable': False,
        'matched_credentials': [],
        'error': None
    }
    
    if not credentials:
        return result
    
    print(f"[*] Testing SSH credentials on {ip_address}:{port}")
    
    for username, password in credentials:
        try:
            client = paramiko.SSHClient()
            client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            client.connect(
                hostname=ip_address,
                port=port,
                username=username,
                password=password,
                timeout=timeout,
                look_for_keys=False,
                allow_agent=False,
                banner_timeout=timeout
            )
            
            result['vulnerable'] = True
            result['matched_credentials'].append((username, password))
            print(f"[!] SSH vulnerable - Credentials found: {username}:{password}")
            
            client.close()
            
        except paramiko.AuthenticationException:
            continue
            
        except (socket.timeout, socket.error, TimeoutError) as e:
            result['error'] = f"Connection error: {str(e)}"
            break
            
        except Exception as e:
            result['error'] = f"Unexpected error: {str(e)}"
            break
    
    if not result['vulnerable'] and not result['error']:
        print(f"[-] No weak SSH credentials found on {ip_address}")
    
    return result


def generate_ssh_recommendations(is_vulnerable: bool) -> List[str]:
    recommendations = []
    
    if is_vulnerable:
        recommendations.extend([
            "Immediately change default SSH credentials",
            "Use strong, unique passwords or SSH key authentication",
            "Disable password authentication in favor of key-based auth",
            "Consider implementing fail2ban or similar brute-force protection",
            "Restrict SSH access to specific IP addresses if possible"
        ])
    else:
        recommendations.extend([
            "Ensure SSH uses key-based authentication",
            "Keep SSH server software up to date",
            "Consider changing SSH port from default 22",
            "Implement rate limiting for SSH connections"
        ])
    
    return recommendations
