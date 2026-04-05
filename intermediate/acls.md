# Access Control Lists (ACLs)

## Overview

**ACLs (Access Control Lists)** are ordered rule sets applied to router/switch interfaces that **permit or deny** traffic based on matching criteria. They are used for:

- Security (traffic filtering)
- NAT (defining inside hosts)
- QoS (classifying traffic)
- Route filtering (in routing protocols)
- Triggered debugging

---

## ACL Types

| Type | Number Range | Matches On |
|------|-------------|-----------|
| **Standard** (IPv4) | 1–99, 1300–1999 | Source IP only |
| **Extended** (IPv4) | 100–199, 2000–2699 | Source IP, Destination IP, Protocol, Port |
| **Named** | Any name | Same as standard/extended but named |
| **IPv6** | Named only | IPv6 source/destination + protocol/port |

---

## Standard ACL

Matches **source IP address only**. Place close to the **destination**.

```
! Numbered standard ACL — permit host 192.168.1.10, deny all others
access-list 10 permit host 192.168.1.10
access-list 10 deny any

! Named standard ACL (preferred)
ip access-list standard ALLOW_SALES
  permit 192.168.10.0 0.0.0.255
  deny any

! Apply to interface
interface GigabitEthernet0/1
  ip access-group ALLOW_SALES in     ! inbound = filter traffic coming IN
  ! or
  ip access-group ALLOW_SALES out    ! outbound = filter traffic going OUT
```

---

## Extended ACL

Matches source, destination, protocol, and ports. Place close to the **source**.

```
! Numbered extended ACL
access-list 110 permit tcp 192.168.1.0 0.0.0.255 any eq 80
access-list 110 permit tcp 192.168.1.0 0.0.0.255 any eq 443
access-list 110 deny ip any any

! Named extended ACL (preferred)
ip access-list extended WEB_ONLY
  permit tcp 192.168.1.0 0.0.0.255 any eq 80
  permit tcp 192.168.1.0 0.0.0.255 any eq 443
  permit tcp 192.168.1.0 0.0.0.255 any eq 22
  permit icmp 192.168.1.0 0.0.0.255 any
  deny ip any any log          ! Log dropped packets
```

### Common Protocol Keywords

| Keyword | Protocol | Port |
|---------|----------|------|
| `tcp` | TCP | — |
| `udp` | UDP | — |
| `icmp` | ICMP | — |
| `eq 80` | TCP/UDP | HTTP |
| `eq 443` | TCP/UDP | HTTPS |
| `eq 22` | TCP | SSH |
| `eq 23` | TCP | Telnet |
| `eq 53` | TCP/UDP | DNS |
| `eq 25` | TCP | SMTP |
| `range 1024 65535` | TCP/UDP | Ephemeral ports |

---

## Wildcard Masks

Wildcard masks are the inverse of subnet masks and used in ACLs:
- **0** = must match
- **1** = don't care (wildcard)

```
Subnet mask:   255.255.255.0
Wildcard mask: 0.0.0.255

Examples:
  host 10.1.1.1          → matches exactly 10.1.1.1
  10.1.1.0 0.0.0.255     → matches 10.1.1.0/24
  any                     → matches all (0.0.0.0 255.255.255.255)
  10.0.0.0 0.255.255.255 → matches 10.0.0.0/8
```

---

## Implicit Deny

Every ACL ends with an **implicit `deny any`** that is not shown in the config. If no rule matches, traffic is dropped.

> **Best Practice:** Always add an explicit `deny any log` at the end so dropped traffic is logged.

---

## ACL Placement Guidelines

| ACL Type | Placement |
|----------|-----------|
| Standard | Close to **destination** (can't filter by destination, so place it far from source to avoid over-blocking) |
| Extended | Close to **source** (can filter specifically, so block early to save bandwidth) |

### Direction

```
Router Interface
  ┌──────────────────────────────┐
  │  IN (inbound)  │ OUT (outbound) │
  │  ← traffic     │  → traffic   │
  └──────────────────────────────┘

  ip access-group ACL_NAME in    ! filter traffic entering the interface
  ip access-group ACL_NAME out   ! filter traffic leaving the interface
```

- **Inbound ACL** — evaluated BEFORE routing; more efficient (drops early)
- **Outbound ACL** — evaluated AFTER routing

---

## Protecting VTY Lines (SSH/Telnet Access)

```
! Create an ACL to only allow SSH from management subnet
ip access-list standard MGMT_ACCESS
  permit 192.168.100.0 0.0.0.255
  deny any log

! Apply to VTY lines
line vty 0 4
  access-class MGMT_ACCESS in
  transport input ssh
```

---

## IPv6 ACLs

```
ipv6 access-list BLOCK_IPV6_TELNET
  deny tcp any any eq 23
  permit ipv6 any any

interface GigabitEthernet0/1
  ipv6 traffic-filter BLOCK_IPV6_TELNET in
```

---

## Verification Commands

```
! Show all ACLs and match counts
show access-lists

! Show a specific ACL
show access-lists WEB_ONLY

! Show ACLs applied to interfaces
show ip interface GigabitEthernet0/1

! Show running ACL configuration
show running-config | section access-list
show running-config | section ip access-list

! Clear ACL hit counts
clear access-list counters
```

---

## Key Takeaways

- ACLs are **ordered** — first match wins; order matters!
- Every ACL has an implicit **deny all** at the end
- **Standard ACLs** — filter source only; place near destination
- **Extended ACLs** — filter source, destination, protocol, port; place near source
- Use **named ACLs** (easier to edit and document)
- Apply only **one ACL per interface per direction per protocol**
- Always include a **deny log** at the end to track blocked traffic

---

## Further Reading

- [Cisco ACL Configuration Guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_data_acl/configuration/xe-16/sec-data-acl-xe-16-book.html)
- [RFC 3704 — Ingress Filtering for Multi-homed Networks](https://tools.ietf.org/html/rfc3704)
