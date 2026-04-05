# Network Security

## Overview

Network security protects the integrity, confidentiality, and availability of network resources. It encompasses hardware, software, and policies to prevent, detect, and respond to threats.

---

## Defence in Depth

Security is most effective when applied in **multiple layers**:

```
┌─────────────────────────────────────────────────────────────┐
│  Physical Security (locks, cameras, badge access)           │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Perimeter (Firewall, IPS, DMZ)                     │   │
│  │  ┌───────────────────────────────────────────────┐  │   │
│  │  │  Network (VLANs, ACLs, 802.1X)               │  │   │
│  │  │  ┌───────────────────────────────────────┐   │  │   │
│  │  │  │  Host (antivirus, EDR, hardening)    │   │  │   │
│  │  │  │  ┌───────────────────────────────┐   │   │  │   │
│  │  │  │  │  Application (WAF, patching)  │   │   │  │   │
│  │  │  │  │  ┌───────────────────────┐   │   │   │  │   │
│  │  │  │  │  │  Data (encryption,   │   │   │   │  │   │
│  │  │  │  │  │  DLP, access control)│   │   │   │  │   │
│  │  │  │  │  └───────────────────────┘   │   │   │  │   │
│  │  │  │  └───────────────────────────────┘   │   │  │   │
│  │  │  └───────────────────────────────────────┘  │   │   │
│  │  └─────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## Firewalls

A **firewall** controls traffic between network zones based on defined rules.

### Firewall Types

| Type | How it Works |
|------|-------------|
| **Packet Filter** | Inspects headers (IP, port, protocol); stateless |
| **Stateful** | Tracks connection state; allows return traffic automatically |
| **Application Layer (NGFW)** | Deep packet inspection; understands application protocols |
| **Proxy Firewall** | Intercepts all connections; breaks client-server model |

### Firewall Zones

```
Internet ──── [Firewall] ──── DMZ ──── [Firewall] ──── Internal Network

  Untrusted           Semi-trusted              Trusted
                  (web servers, email,
                    DNS servers)
```

### Cisco ASA/IOS Firewall

```
! Zone-based firewall (Cisco IOS)
zone security OUTSIDE
zone security INSIDE
zone security DMZ

! Define zone pairs and policies
zone-pair security IN-TO-OUT source INSIDE destination OUTSIDE
  service-policy type inspect INSIDE-TO-OUTSIDE

! Class map — match traffic
class-map type inspect MATCH_HTTP
  match protocol http

! Policy map — define action
policy-map type inspect INSIDE-TO-OUTSIDE
  class MATCH_HTTP
    inspect
  class class-default
    drop log
```

---

## IDS and IPS

| System | Type | Action |
|--------|------|--------|
| **IDS** (Intrusion Detection System) | Passive | Alerts only |
| **IPS** (Intrusion Prevention System) | Inline | Blocks and alerts |

### Detection Methods

| Method | Description | Strengths | Weaknesses |
|--------|-------------|-----------|------------|
| **Signature-based** | Matches known attack patterns | Low false positives | Misses zero-days |
| **Anomaly-based** | Detects deviations from baseline | Catches new attacks | Higher false positives |
| **Policy-based** | Enforces defined rules | Precise control | Requires manual rules |

---

## Common Network Attacks

### Layer 2 Attacks

| Attack | Description | Mitigation |
|--------|-------------|-----------|
| **MAC Flooding** | Overflow switch MAC table → switch broadcasts all traffic | Port Security |
| **VLAN Hopping** | Double-tagging to access other VLANs | Change native VLAN; disable DTP |
| **ARP Spoofing** | Poison ARP cache to intercept traffic (MITM) | Dynamic ARP Inspection (DAI) |
| **DHCP Starvation** | Exhaust DHCP pool with fake requests | DHCP Snooping |
| **STP Attack** | Rogue switch wins Root Bridge election | BPDU Guard, Root Guard |

### Layer 3/4 Attacks

| Attack | Description | Mitigation |
|--------|-------------|-----------|
| **IP Spoofing** | Fake source IP address | RFC 3704 ingress filtering, uRPF |
| **DDoS** | Flood target with traffic | Rate limiting, scrubbing, anycast |
| **ICMP Flood** | Ping flood | Rate-limit ICMP, block external pings |
| **SYN Flood** | Half-open TCP connections exhaust server | SYN cookies, rate limiting |
| **Port Scanning** | Discover open ports | Firewall, IDS/IPS |

---

## 802.1X — Network Access Control

**802.1X** prevents unauthorised devices from connecting to the network.

```
  Supplicant           Authenticator         Authentication Server
  (PC/device)          (Switch/AP)           (RADIUS)
      │                     │                      │
      │─── EAPOL Start ────▶│                      │
      │◀── EAP Request ID───│                      │
      │─── EAP Response ───▶│──── RADIUS Access-Request ────▶│
      │                     │◀─── RADIUS Access-Challenge ───│
      │◀── EAP Challenge ───│                      │
      │─── EAP Response ───▶│──── RADIUS Access-Request ────▶│
      │                     │◀─── RADIUS Access-Accept  ────│
      │◀── EAP Success ─────│                      │
      │═════ Port Open ══════│                      │
```

Cisco IOS configuration:
```
aaa new-model
aaa authentication dot1x default group radius
dot1x system-auth-control

interface GigabitEthernet0/1
  dot1x port-control auto
  spanning-tree portfast
```

---

## Secure Device Management

```
! Disable Telnet; enable SSH only
line vty 0 4
  transport input ssh
  login local

! Use SSH version 2
ip ssh version 2

! Generate RSA keys (minimum 2048-bit)
crypto key generate rsa modulus 2048

! Encrypt passwords in config
service password-encryption

! Set minimum password length
security passwords min-length 12

! Set login delay on failure
login block-for 120 attempts 3 within 60

! Enable HTTPS and disable HTTP on management
ip http secure-server
no ip http server

! Protect SNMP — use SNMPv3
snmp-server group MYGROUP v3 priv
snmp-server user MYUSER MYGROUP v3 auth sha MyAuthPass priv aes 128 MyPrivPass
```

---

## Network Hardening Checklist

- [ ] Change all default credentials
- [ ] Disable unused services (CDP, LLDP, HTTP, Telnet)
- [ ] Use SNMPv3 (not v1/v2)
- [ ] Enable SSH v2 with RSA 2048-bit keys
- [ ] Apply ACLs to management interfaces
- [ ] Enable BPDU Guard and Root Guard on all access ports
- [ ] Enable DHCP Snooping and Dynamic ARP Inspection
- [ ] Use port security to limit MAC addresses per port
- [ ] Implement 802.1X for network access control
- [ ] Keep firmware/software up to date
- [ ] Log all events to a centralised SIEM
- [ ] Segment the network with VLANs and firewalls

---

## Key Takeaways

- **Defence in depth** — no single security control is sufficient
- **Firewalls** filter traffic; **IPS** actively blocks attacks
- Harden Layer 2 with **DHCP Snooping**, **DAI**, **Port Security**, **BPDU Guard**
- Use **802.1X** to authenticate devices before granting network access
- **Disable Telnet** and use SSH with strong authentication
- Centralise logs and use a **SIEM** for threat detection

---

## Further Reading

- [NIST SP 800-41 — Firewall Guidelines](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks/)
- [RFC 3704 — Ingress Filtering](https://tools.ietf.org/html/rfc3704)
