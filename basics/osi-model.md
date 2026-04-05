# OSI Model

## Overview

The **Open Systems Interconnection (OSI)** model is a conceptual framework that standardises how different network systems communicate. It divides communication into **7 layers**, each with a specific role.

---

## The 7 Layers

```
┌─────────────────────────────────┐
│  Layer 7 — Application          │  HTTP, FTP, SMTP, DNS
├─────────────────────────────────┤
│  Layer 6 — Presentation         │  SSL/TLS, encryption, compression
├─────────────────────────────────┤
│  Layer 5 — Session              │  NetBIOS, RPC, session management
├─────────────────────────────────┤
│  Layer 4 — Transport            │  TCP, UDP — segments
├─────────────────────────────────┤
│  Layer 3 — Network              │  IP, ICMP, routing — packets
├─────────────────────────────────┤
│  Layer 2 — Data Link            │  Ethernet, MAC addresses — frames
├─────────────────────────────────┤
│  Layer 1 — Physical             │  Cables, signals, bits
└─────────────────────────────────┘
```

---

## Layer Details

### Layer 1 — Physical
- Deals with raw bit transmission over a physical medium (copper, fibre, wireless)
- Defines electrical/optical signals, cable types, and pin layouts
- Examples: Ethernet cable (Cat5e/Cat6), fibre optic, Wi-Fi radio signals

### Layer 2 — Data Link
- Responsible for node-to-node delivery within the same network
- Uses **MAC addresses** to identify devices
- Divided into two sublayers:
  - **LLC** (Logical Link Control) — error checking and flow control
  - **MAC** (Media Access Control) — addressing and channel access
- Examples: Ethernet, Wi-Fi (802.11), PPP

### Layer 3 — Network
- Handles logical addressing and routing between different networks
- Uses **IP addresses** (IPv4/IPv6)
- Routers operate at this layer
- Examples: IP, ICMP, OSPF, BGP

### Layer 4 — Transport
- Provides end-to-end communication, error recovery, and flow control
- **TCP** — connection-oriented, reliable, ordered delivery
- **UDP** — connectionless, fast, no guaranteed delivery
- Uses **port numbers** to identify applications

### Layer 5 — Session
- Manages and controls the dialogue (session) between two computers
- Handles session establishment, maintenance, and termination
- Examples: NetBIOS, RPC, NFS

### Layer 6 — Presentation
- Translates data between the application and network formats
- Handles encryption, decryption, and data compression
- Examples: SSL/TLS, JPEG, MPEG, ASCII

### Layer 7 — Application
- The layer closest to the end user
- Provides network services directly to user applications
- Examples: HTTP/HTTPS, FTP, SMTP, DNS, SSH

---

## Data Encapsulation

As data travels **down** the OSI stack (sending), each layer adds its own header (and sometimes trailer). This is called **encapsulation**.

```
Application data
→ [L7 Header] + Data                    (Message)
→ [L6 Header] + [L7 Header] + Data     (Message)
→ [L5 Header] + ...                     (Message)
→ [L4 Header] + ...                     (Segment)
→ [L3 Header] + ...                     (Packet)
→ [L2 Header] + ... + [L2 Trailer]      (Frame)
→ 01010101...                            (Bits)
```

As data travels **up** the OSI stack (receiving), each layer strips its header — this is called **de-encapsulation**.

---

## OSI vs TCP/IP

| OSI Layer | TCP/IP Layer |
|-----------|-------------|
| Application (7) | Application |
| Presentation (6) | Application |
| Session (5) | Application |
| Transport (4) | Transport |
| Network (3) | Internet |
| Data Link (2) | Network Access |
| Physical (1) | Network Access |

---

## Key Takeaways

- The OSI model is a **reference model**, not a strict implementation
- It helps in **troubleshooting** by isolating which layer a problem occurs at
- Most real-world networking follows the **TCP/IP model**, but OSI terminology is universally used
- Mnemonic (top-down): **All People Seem To Need Data Processing**
- Mnemonic (bottom-up): **Please Do Not Throw Sausage Pizza Away**

---

## Further Reading

- [RFC 1122 — Requirements for Internet Hosts](https://tools.ietf.org/html/rfc1122)
- [Cisco: OSI Model Overview](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13769-5.html)
