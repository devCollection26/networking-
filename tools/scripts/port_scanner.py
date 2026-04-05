#!/usr/bin/env python3
"""
Port Scanner
============
Scan TCP ports on a target host to discover open services.

Usage:
    # Scan common ports (default)
    python port_scanner.py 192.168.1.1

    # Scan a specific port range
    python port_scanner.py 192.168.1.1 --start 1 --end 1024

    # Scan specific ports
    python port_scanner.py 192.168.1.1 --ports 22,80,443,8080,3306

    # Increase timeout
    python port_scanner.py 192.168.1.1 --timeout 2

    # Increase concurrency
    python port_scanner.py 192.168.1.1 --workers 200
"""

import argparse
import ipaddress
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

# Common ports with service names
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    69: "TFTP",
    80: "HTTP",
    110: "POP3",
    119: "NNTP",
    123: "NTP",
    135: "MS-RPC",
    137: "NetBIOS-NS",
    138: "NetBIOS-DGM",
    139: "NetBIOS-SSN",
    143: "IMAP",
    161: "SNMP",
    162: "SNMP-Trap",
    443: "HTTPS",
    445: "SMB",
    465: "SMTPS",
    514: "Syslog",
    587: "SMTP-Submission",
    636: "LDAPS",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "Oracle",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    8888: "Jupyter",
    9200: "Elasticsearch",
    27017: "MongoDB",
}


def scan_port(host: str, port: int, timeout: float) -> tuple[int, bool, str]:
    """
    Attempt a TCP connection to host:port.
    Returns (port, is_open, banner).
    """
    try:
        with socket.create_connection((host, port), timeout=timeout) as sock:
            sock.settimeout(timeout)
            try:
                sock.sendall(b"\r\n")
                banner = sock.recv(1024).decode("utf-8", errors="replace").strip()
            except Exception:
                banner = ""
            return port, True, banner
    except (ConnectionRefusedError, OSError, socket.timeout):
        return port, False, ""


def resolve_host(target: str) -> str:
    """Resolve hostname to IP address."""
    try:
        ipaddress.ip_address(target)
        return target
    except ValueError:
        try:
            return socket.gethostbyname(target)
        except socket.gaierror:
            print(f"Error: Cannot resolve host '{target}'")
            sys.exit(1)


def scan(
    target: str,
    ports: list[int],
    timeout: float = 1.0,
    max_workers: int = 100,
) -> list[dict]:
    """
    Scan a list of ports on the target host.
    Returns a list of dicts with open port details.
    """
    ip = resolve_host(target)
    start_time = datetime.now()

    print(f"\n{'='*55}")
    print(f"  Port Scanner")
    print(f"{'='*55}")
    print(f"  Target : {target} ({ip})")
    print(f"  Ports  : {len(ports)} ports")
    print(f"  Timeout: {timeout}s per port")
    print(f"  Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*55}\n")

    open_ports: list[dict] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(scan_port, ip, port, timeout): port
            for port in ports
        }
        completed = 0
        for future in as_completed(futures):
            port, is_open, banner = future.result()
            completed += 1
            if is_open:
                service = COMMON_PORTS.get(port, "Unknown")
                open_ports.append({"port": port, "service": service, "banner": banner})
                banner_display = f" | {banner[:50]}" if banner else ""
                print(f"  [OPEN] {port:<6} {service:<20}{banner_display}")

    elapsed = (datetime.now() - start_time).total_seconds()

    print(f"\n{'='*55}")
    print(f"  Scan complete in {elapsed:.2f}s")
    print(f"  {len(open_ports)} open port(s) found out of {len(ports)} scanned")
    print(f"{'='*55}\n")

    return sorted(open_ports, key=lambda x: x["port"])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="TCP Port Scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument(
        "--ports",
        help="Comma-separated list of specific ports to scan (overrides --start/--end)",
    )
    parser.add_argument(
        "--timeout", type=float, default=1.0, help="TCP connection timeout in seconds (default: 1.0)"
    )
    parser.add_argument(
        "--workers", type=int, default=100, help="Number of parallel threads (default: 100)"
    )
    parser.add_argument(
        "--common", action="store_true", help="Scan only common well-known ports"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.common:
        ports = list(COMMON_PORTS.keys())
    elif args.ports:
        try:
            ports = [int(p.strip()) for p in args.ports.split(",")]
        except ValueError:
            print("Error: --ports must be a comma-separated list of integers (e.g., 22,80,443)")
            sys.exit(1)
    else:
        if args.start < 1 or args.end > 65535 or args.start > args.end:
            print("Error: ports must be between 1 and 65535, and start <= end")
            sys.exit(1)
        ports = list(range(args.start, args.end + 1))

    scan(args.target, ports, timeout=args.timeout, max_workers=args.workers)


if __name__ == "__main__":
    main()
