import socket
import time
from typing import List, Dict, Tuple


def check_telnet_credentials(
    ip_address: str,
    port: int = 23,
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
    
    print(f"[*] Testing Telnet credentials on {ip_address}:{port}")
    
    for username, password in credentials:
        sock = None
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            sock.connect((ip_address, port))
            
            time.sleep(0.5)
            initial_data = sock.recv(1024).decode('ascii', errors='ignore')
            
            if "login:" in initial_data.lower() or "username:" in initial_data.lower():
                sock.sendall((username + "\n").encode('ascii'))
                time.sleep(0.5)
                
                password_prompt = sock.recv(1024).decode('ascii', errors='ignore')
                
                if "password:" in password_prompt.lower():
                    sock.sendall((password + "\n").encode('ascii'))
                    time.sleep(1)
                    
                    response = sock.recv(2048).decode('ascii', errors='ignore')
                    
                    if ("incorrect" not in response.lower() and 
                        "failed" not in response.lower() and
                        "invalid" not in response.lower() and
                        ("$" in response or "#" in response or ">" in response)):
                        result['vulnerable'] = True
                        result['matched_credentials'].append((username, password))
                        print(f"[!] Telnet vulnerable - Credentials found: {username}:{password}")
            
            sock.close()
            
        except socket.timeout:
            result['error'] = "Connection timeout"
            if sock:
                sock.close()
            break
            
        except socket.error as e:
            result['error'] = f"Connection error: {str(e)}"
            if sock:
                sock.close()
            break
            
        except Exception as e:
            result['error'] = f"Unexpected error: {str(e)}"
            if sock:
                sock.close()
            break
    
    if not result['vulnerable'] and not result['error']:
        print(f"[-] No weak Telnet credentials found on {ip_address}")
    
    return result


def generate_telnet_recommendations(is_open: bool, is_vulnerable: bool) -> List[str]:
    recommendations = []
    
    if is_open:
        recommendations.append("CRITICAL: Disable Telnet service immediately")
        recommendations.append("Use SSH instead of Telnet for secure remote access")
        recommendations.append("Telnet transmits all data including passwords in plain text")
        
        if is_vulnerable:
            recommendations.extend([
                "Default credentials are active - change immediately if Telnet cannot be disabled",
                "Device is at high risk of unauthorized access"
            ])
    
    return recommendations
