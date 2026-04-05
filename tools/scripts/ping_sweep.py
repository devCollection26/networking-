#!/usr/bin/env python3
"""
Ping Sweep
==========
Discover live hosts in an IPv4 subnet by sending ICMP echo requests.

Usage:
    python ping_sweep.py 192.168.1.0/24
    python ping_sweep.py 10.0.0.0/28

Note:
    - On Linux, run with sudo for raw ICMP (or rely on subprocess ping).
    - Uses the system 'ping' command so no extra libraries are required.
"""

import ipaddress
import subprocess
import sys
import platform
from concurrent.futures import ThreadPoolExecutor, as_completed


def ping_host(ip: str, timeout: int = 1) -> tuple[str, bool]:
    """
    Ping a single host using the system ping command.
    Returns (ip, is_alive).
    """
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", "1", "-w", str(timeout * 1000), ip]
    else:
        cmd = ["ping", "-c", "1", "-W", str(timeout), ip]

    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=timeout + 1,
        )
        return ip, result.returncode == 0
    except subprocess.TimeoutExpired:
        return ip, False


def ping_sweep(cidr: str, max_workers: int = 50, timeout: int = 1) -> list[str]:
    """
    Sweep an entire subnet and return a list of live host IP addresses.
    """
    try:
        network = ipaddress.IPv4Network(cidr, strict=False)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    hosts = list(network.hosts())
    if not hosts:
        print("No usable hosts in this network.")
        return []

    print(f"\nScanning {len(hosts)} hosts in {network} ...")
    print(f"Using {max_workers} parallel workers, {timeout}s timeout per host.\n")

    live_hosts: list[str] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(ping_host, str(ip), timeout): str(ip) for ip in hosts}
        completed = 0
        for future in as_completed(futures):
            ip, alive = future.result()
            completed += 1
            if alive:
                live_hosts.append(ip)
                print(f"  [+] {ip} is UP")
            # Progress indicator every 10%
            if completed % max(1, len(hosts) // 10) == 0:
                pct = completed * 100 // len(hosts)
                print(f"  ... {pct}% scanned ({completed}/{len(hosts)})", end="\r")

    print(" " * 60)  # clear progress line
    return sorted(live_hosts, key=lambda x: ipaddress.IPv4Address(x))


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        print("Example:")
        print("  python ping_sweep.py 192.168.1.0/24")
        sys.exit(1)

    cidr = sys.argv[1]
    live = ping_sweep(cidr)

    print(f"\n{'='*40}")
    print(f"  Sweep complete: {len(live)} host(s) up")
    print(f"{'='*40}")
    for host in live:
        print(f"  {host}")
    print()


if __name__ == "__main__":
    main()
