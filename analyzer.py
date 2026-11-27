import socket
import sys

def scan_ports(target_host):
    print(f"Starting network analysis on: {target_host}")
    open_ports = []
    
    # Check common ports
    ports_to_check = [21, 22, 80, 443]
    
    for port in ports_to_check:
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        
        # Try to connect to the port
        result = s.connect_ex((target_host, port))
        
        if result == 0:
            print(f"Port {port}: OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port}: CLOSED")
            
        s.close()
        
    print(f"Analysis complete. Found {len(open_ports)} open ports.")

if __name__ == "__main__":
    # Use localhost as a safe test target
    target = "127.0.0.1"
    scan_ports(target)
