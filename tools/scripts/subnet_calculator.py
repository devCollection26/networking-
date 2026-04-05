#!/usr/bin/env python3
"""
Subnet Calculator
=================
Calculate network address, broadcast address, usable host range,
and other details for any IPv4 CIDR block.

Usage:
    python subnet_calculator.py 192.168.1.0/24
    python subnet_calculator.py 10.0.0.0/8
    python subnet_calculator.py 172.16.50.0/20
"""

import ipaddress
import sys


def calculate_subnet(cidr: str) -> None:
    """Print detailed subnet information for a given CIDR block."""
    try:
        network = ipaddress.IPv4Network(cidr, strict=False)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    hosts = list(network.hosts())
    num_hosts = len(hosts)

    print(f"\n{'='*50}")
    print(f"  Subnet Information for: {cidr}")
    print(f"{'='*50}")
    print(f"  Network Address   : {network.network_address}")
    print(f"  Subnet Mask       : {network.netmask}")
    print(f"  Wildcard Mask     : {network.hostmask}")
    print(f"  Prefix Length     : /{network.prefixlen}")
    print(f"  Broadcast Address : {network.broadcast_address}")
    print(f"  First Usable Host : {hosts[0] if hosts else 'N/A'}")
    print(f"  Last Usable Host  : {hosts[-1] if hosts else 'N/A'}")
    print(f"  Usable Hosts      : {num_hosts:,}")
    print(f"  Total Addresses   : {network.num_addresses:,}")
    print(f"  Address Class     : {get_class(str(network.network_address))}")
    print(f"  Private           : {'Yes' if network.is_private else 'No'}")
    print(f"  IP Version        : IPv{network.version}")
    print(f"{'='*50}\n")


def get_class(ip: str) -> str:
    """Return the classful address class of an IPv4 address."""
    first_octet = int(ip.split(".")[0])
    if 1 <= first_octet <= 126:
        return "A"
    elif first_octet == 127:
        return "Loopback"
    elif 128 <= first_octet <= 191:
        return "B"
    elif 192 <= first_octet <= 223:
        return "C"
    elif 224 <= first_octet <= 239:
        return "D (Multicast)"
    else:
        return "E (Reserved)"


def split_subnet(cidr: str, new_prefix: int) -> None:
    """Split a network into subnets of the given prefix length."""
    try:
        network = ipaddress.IPv4Network(cidr, strict=False)
        subnets = list(network.subnets(new_prefix=new_prefix))
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    print(f"\nSplitting {cidr} into /{new_prefix} subnets ({len(subnets)} total):\n")
    print(f"  {'#':<4} {'Network':<20} {'First Host':<18} {'Last Host':<18} {'Broadcast':<18}")
    print(f"  {'-'*80}")

    for i, subnet in enumerate(subnets[:64], start=1):  # cap at 64 for display
        hosts = list(subnet.hosts())
        first = str(hosts[0]) if hosts else "N/A"
        last = str(hosts[-1]) if hosts else "N/A"
        print(f"  {i:<4} {str(subnet):<20} {first:<18} {last:<18} {str(subnet.broadcast_address):<18}")

    if len(subnets) > 64:
        print(f"  ... ({len(subnets) - 64} more subnets not shown)")


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        print("Examples:")
        print("  python subnet_calculator.py 192.168.1.0/24")
        print("  python subnet_calculator.py 10.0.0.0/8")
        sys.exit(1)

    cidr = sys.argv[1]
    calculate_subnet(cidr)

    # If a second argument is given, also show subnets split to that prefix
    if len(sys.argv) == 3:
        try:
            new_prefix = int(sys.argv[2])
            split_subnet(cidr, new_prefix)
        except ValueError:
            print(f"Error: '{sys.argv[2]}' is not a valid prefix length.")
            sys.exit(1)


if __name__ == "__main__":
    main()
