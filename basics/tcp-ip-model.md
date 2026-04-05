# TCP/IP Model

## Overview

The **TCP/IP model** (also called the Internet model) is the practical networking framework that the modern internet is built upon. Unlike the OSI model (which is primarily a reference model), the TCP/IP model is the actual protocol suite in use today.

It has **4 layers**:

```
┌─────────────────────────────────┐
│  Layer 4 — Application          │  HTTP, FTP, DNS, SMTP, SSH
├─────────────────────────────────┤
│  Layer 3 — Transport            │  TCP, UDP
├─────────────────────────────────┤
│  Layer 2 — Internet             │  IP, ICMP, ARP
├─────────────────────────────────┤
│  Layer 1 — Network Access       │  Ethernet, Wi-Fi, PPP
└─────────────────────────────────┘
```

---

## Layer Details

### Layer 1 — Network Access (Link)
- Combines OSI Layers 1 and 2
- Handles physical transmission and local network addressing (MAC addresses)
- Protocols: Ethernet, Wi-Fi (802.11), ARP

### Layer 2 — Internet
- Corresponds to OSI Layer 3
- Responsible for logical addressing and routing between networks
- The **IP** protocol lives here
- ICMP (ping, traceroute) also lives here

### Layer 3 — Transport
- Same as OSI Layer 4
- Provides end-to-end communication between applications

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented | Connectionless |
| Reliability | Reliable (ACKs) | Unreliable |
| Order | Ordered delivery | No ordering |
| Speed | Slower | Faster |
| Use case | HTTP, FTP, SSH | DNS, DHCP, streaming |

### Layer 4 — Application
- Combines OSI Layers 5, 6, and 7
- User-facing protocols that applications use to communicate

| Protocol | Port | Purpose |
|----------|------|---------|
| HTTP | 80 | Web browsing |
| HTTPS | 443 | Secure web browsing |
| FTP | 21 | File transfer |
| SSH | 22 | Secure shell access |
| DNS | 53 | Name resolution |
| DHCP | 67/68 | IP assignment |
| SMTP | 25 | Email sending |
| POP3 | 110 | Email receiving |
| IMAP | 143 | Email access |
| Telnet | 23 | Remote access (insecure) |
| SNMP | 161 | Network management |

---

## TCP Three-Way Handshake

Before data transfer, TCP establishes a connection using a three-way handshake:

```
Client                     Server
  │                           │
  │──── SYN ──────────────────▶│   (1) Client sends SYN (Synchronise)
  │                           │
  │◀─── SYN-ACK ──────────────│   (2) Server responds with SYN-ACK
  │                           │
  │──── ACK ──────────────────▶│   (3) Client acknowledges — connection established
  │                           │
  │══════ Data Transfer ══════│
```

### TCP Connection Termination (Four-Way)

```
Client                     Server
  │──── FIN ──────────────────▶│
  │◀─── ACK ──────────────────│
  │◀─── FIN ──────────────────│
  │──── ACK ──────────────────▶│
```

---

## IP Packet Structure

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
├─┴─┴─┴─┼─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┤
│Version│  IHL  │Type of Service│         Total Length          │
├───────┴───────┴───────────────┼───────────────────────────────┤
│         Identification        │Flags│    Fragment Offset      │
├───────────────────────────────┼─────┴───────────────────────┬─┤
│  Time to Live │    Protocol   │        Header Checksum       │
├───────────────┴───────────────┴──────────────────────────────┤
│                       Source IP Address                       │
├───────────────────────────────────────────────────────────────┤
│                    Destination IP Address                     │
└───────────────────────────────────────────────────────────────┘
```

**Key fields:**
- **TTL (Time to Live)** — decremented by 1 at each hop; prevents infinite loops
- **Protocol** — indicates the transport protocol (6=TCP, 17=UDP, 1=ICMP)
- **Source/Destination IP** — logical addresses for routing

---

## TCP Segment Structure

```
┌─────────────────────┬──────────────────────┐
│   Source Port       │  Destination Port    │
├─────────────────────┴──────────────────────┤
│              Sequence Number               │
├────────────────────────────────────────────┤
│           Acknowledgment Number            │
├─────────┬──┬─┬─┬─┬─┬─┬─────────────────────┤
│Data Off.│  │U│A│P│R│S│F│    Window Size    │
├─────────┴──┴─┴─┴─┴─┴─┴─┴───────────────────┤
│             Checksum     │  Urgent Pointer  │
└──────────────────────────────────────────────┘
```

---

## Key Takeaways

- The TCP/IP model is the **real-world implementation** of networking
- **IP** provides addressing and routing; **TCP/UDP** provides transport services
- Understanding port numbers is crucial for firewall rules and troubleshooting
- The **three-way handshake** is fundamental to understanding TCP connections

---

## Further Reading

- [RFC 793 — Transmission Control Protocol](https://tools.ietf.org/html/rfc793)
- [RFC 768 — User Datagram Protocol](https://tools.ietf.org/html/rfc768)
- [RFC 791 — Internet Protocol](https://tools.ietf.org/html/rfc791)
