# NAT & PAT — Network Address Translation

## Overview

**NAT (Network Address Translation)** modifies IP address information in packet headers as they transit a router. It was developed to conserve IPv4 address space by allowing many private (RFC 1918) addresses to share a single public IP.

**PAT (Port Address Translation)**, also called **NAT Overload**, extends NAT by using port numbers to track multiple simultaneous sessions, allowing thousands of hosts to share one public IP.

---

## NAT Types

| Type | Description | Use Case |
|------|-------------|---------|
| **Static NAT** | One-to-one mapping (private ↔ public) | Servers needing a fixed public IP |
| **Dynamic NAT** | Pool of public IPs assigned dynamically | Organisations with multiple public IPs |
| **PAT / NAT Overload** | Many-to-one using port numbers | Most home/enterprise internet access |

---

## NAT Terminology

| Term | Meaning |
|------|---------|
| **Inside Local** | Private IP of inside device (e.g., 192.168.1.10) |
| **Inside Global** | Public IP seen by the outside world (e.g., 203.0.113.5) |
| **Outside Global** | Public IP of the destination server |
| **Outside Local** | How the outside host appears to the inside (usually same as Outside Global) |

```
 Inside Network            NAT Router           Outside Network
 192.168.1.10 ──────────── 203.0.113.5 ─────── 8.8.8.8
 (Inside Local)            (Inside Global)      (Outside Global)
```

---

## Static NAT

One-to-one mapping — every outside connection to the public IP is always forwarded to the same inside host.

```
! Cisco IOS — Static NAT
ip nat inside source static 192.168.1.100 203.0.113.100

interface GigabitEthernet0/0
  ip nat inside               ! Internal interface

interface GigabitEthernet0/1
  ip nat outside              ! External interface
```

---

## Dynamic NAT

Uses a **pool** of public addresses assigned first-come-first-served.

```
! Define the pool of public IPs
ip nat pool PUBLIC_POOL 203.0.113.1 203.0.113.10 netmask 255.255.255.240

! Define which inside hosts can be translated
access-list 1 permit 192.168.1.0 0.0.0.255

! Map the ACL to the pool
ip nat inside source list 1 pool PUBLIC_POOL

interface GigabitEthernet0/0
  ip nat inside

interface GigabitEthernet0/1
  ip nat outside
```

---

## PAT (NAT Overload)

Thousands of inside hosts share **one public IP** — differentiated by unique source port numbers.

```
! Using the interface's IP as the public address
ip nat inside source list 1 interface GigabitEthernet0/1 overload

! Or using a pool
ip nat inside source list 1 pool PUBLIC_POOL overload

access-list 1 permit 192.168.1.0 0.0.0.255

interface GigabitEthernet0/0
  ip nat inside
interface GigabitEthernet0/1
  ip nat outside
```

### How PAT Works

```
Before NAT (outbound):
  Src: 192.168.1.10:54321  Dst: 8.8.8.8:53

After PAT translation:
  Src: 203.0.113.5:10001   Dst: 8.8.8.8:53

NAT Table:
  Inside Local          Inside Global         Outside
  192.168.1.10:54321 ↔ 203.0.113.5:10001 ↔  8.8.8.8:53
  192.168.1.11:63210 ↔ 203.0.113.5:10002 ↔  8.8.8.8:53
```

---

## Port Forwarding (Static PAT)

Forwards incoming connections on a specific port to an inside server.

```
! Forward incoming TCP port 80 to internal web server
ip nat inside source static tcp 192.168.1.100 80 203.0.113.5 80

! Forward incoming TCP port 443 to same server
ip nat inside source static tcp 192.168.1.100 443 203.0.113.5 443

! Forward RDP (3389) to internal desktop
ip nat inside source static tcp 192.168.1.50 3389 203.0.113.5 3389
```

---

## NAT and IPv6

NAT was created to work around IPv4 address exhaustion. With **IPv6** (128-bit addresses), NAT is not needed because every device can have a globally unique public address. However:

- **NAT64** allows IPv6-only hosts to communicate with IPv4 servers
- **NPTv6** (Network Prefix Translation) is used in some IPv6 scenarios for privacy/multihoming

---

## Verification Commands

```
! Show NAT translation table
show ip nat translations

! Show NAT translation table in verbose detail
show ip nat translations verbose

! Show NAT statistics
show ip nat statistics

! Clear NAT translation table
clear ip nat translation *

! Debug NAT in real time
debug ip nat
```

---

## Limitations of NAT

| Limitation | Description |
|-----------|-------------|
| **Breaks end-to-end** | Applications that embed IP addresses fail (FTP, SIP, H.323) |
| **Performance** | Router must inspect and modify every packet |
| **Stateful** | NAT table must track all sessions; table can overflow |
| **Troubleshooting** | Hard to trace issues when addresses are translated |
| **Security illusion** | NAT is not a firewall; it only hides internal addresses |

Application Layer Gateways (ALG) fix some protocol issues (e.g., FTP ALG).

---

## Key Takeaways

- **Static NAT** = one-to-one mapping, good for servers
- **PAT/NAT Overload** = many-to-one, used for most internet access
- Always mark interfaces as `ip nat inside` or `ip nat outside`
- Use `show ip nat translations` to verify NAT is working
- NAT does **not** replace a firewall

---

## Further Reading

- [RFC 1918 — Private Address Space](https://tools.ietf.org/html/rfc1918)
- [RFC 3022 — Traditional IP NAT](https://tools.ietf.org/html/rfc3022)
- [RFC 2663 — NAT Terminology](https://tools.ietf.org/html/rfc2663)
