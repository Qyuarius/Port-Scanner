import socket
import sys
from datetime import datetime

def scan_port(host, port, timeout=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0  
    except socket.error:
        return False

def scan_target(host, start_port=1, end_port=1024):
    print(f"\nScanning target: {host}")
    print(f"Port range: {start_port} - {end_port}")
    print(f"Waktu mulai: {datetime.now()}")
    print("-" * 40)

    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(host, port):
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"
            print(f"[OPEN] Port {port:5d}  →  {service}")
            open_ports.append(port)

    print("-" * 40)
    print(f"Selesai. {len(open_ports)} port terbuka ditemukan.")
    return open_ports

if __name__ == "__main__":
    target = input("Masukkan host target :")
    scan_target(target, start_port=1, end_port=1024)