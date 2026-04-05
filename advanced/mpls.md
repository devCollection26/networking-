# MPLS — Multi-Protocol Label Switching

## Overview

**MPLS (Multi-Protocol Label Switching)** is a high-performance data-carrying technique that directs data based on short **labels** rather than long network addresses. This speeds up and simplifies traffic flows across networks.

MPLS sits between Layer 2 and Layer 3 — often called **Layer 2.5**.

---

## Why MPLS?

| Traditional IP Routing | MPLS |
|----------------------|------|
| Each router does full IP lookup | First router assigns a label; subsequent routers just swap labels |
| Longest prefix match at every hop | O(1) label lookup at each hop |
| Traffic engineering is complex | Built-in traffic engineering (MPLS-TE) |
| QoS requires per-hop classification | Labels include EXP bits for QoS |

---

## MPLS Label

A 32-bit label is inserted between Layer 2 and Layer 3 headers:

```
┌──────────────────────────────────────────┐
│ Ethernet Header (L2)                     │
├──────────────────────────────────────────┤
│ MPLS Label (32 bits)                     │
│  ┌─────────────────┬───┬─┬──────────────┐│
│  │ Label (20 bits) │EXP│S│  TTL (8 bits)││
│  └─────────────────┴───┴─┴──────────────┘│
├──────────────────────────────────────────┤
│ IP Header (L3)                           │
├──────────────────────────────────────────┤
│ Payload                                  │
└──────────────────────────────────────────┘
```

| Field | Bits | Description |
|-------|------|-------------|
| **Label** | 20 | The forwarding label value (0–1,048,575) |
| **EXP** | 3 | Experimental / Traffic Class (QoS) |
| **S** | 1 | Bottom of Stack (1 = last label) |
| **TTL** | 8 | Time to Live |

---

## MPLS Terminology

| Term | Meaning |
|------|---------|
| **LSR** (Label Switch Router) | Core MPLS router that swaps labels |
| **LER** (Label Edge Router) | Edge router that pushes/pops labels |
| **Ingress LER** | Entry point; assigns the initial label |
| **Egress LER** | Exit point; removes the label |
| **LSP** (Label Switch Path) | End-to-end path defined by labels |
| **FEC** (Forwarding Equivalence Class) | Group of packets forwarded the same way |
| **LDP** (Label Distribution Protocol) | Protocol to distribute labels between LSRs |
| **RSVP-TE** | Resource Reservation Protocol for TE; used in MPLS-TE |

---

## MPLS Forwarding

```
         Ingress LER      LSR          Egress LER
              │             │               │
Packet (IP) ──▶ push 200  ──▶ swap 200→300 ──▶ pop 300 ──▶ Packet (IP)
              │             │               │
           Lookup FEC    Label table      PHP
```

### Label Operations

| Operation | Description |
|-----------|-------------|
| **Push** | Add a label to the packet (ingress) |
| **Swap** | Replace current label with a new one (transit) |
| **Pop** | Remove the label (egress) |
| **PHP** | Penultimate Hop Popping — egress-1 router pops label so egress just does IP lookup |

---

## MPLS L3VPN

**MPLS L3VPN** (RFC 4364) is the most common MPLS application. It enables multiple customers to share the same SP backbone while maintaining separate routing tables.

```
Customer A Site 1                  Customer A Site 2
  10.1.0.0/24                         10.2.0.0/24
       │                                    │
[CE-A1]──[PE-A]══════════════════[PE-B]──[CE-A2]
                      SP Core
              [P]════════[P]

Customer B Site 1                  Customer B Site 2
  10.1.0.0/24 (same range!)           10.2.0.0/24
       │                                    │
[CE-B1]──[PE-C]══════════════════[PE-D]──[CE-B2]
```

Key components:
- **CE** (Customer Edge) — customer router, unaware of MPLS
- **PE** (Provider Edge) — service provider edge router; maintains per-customer VRF
- **P** (Provider core) — core LSR, only sees MPLS labels

Each customer has a **VRF (Virtual Routing and Forwarding)** table on the PE:

```
! Create VRF for Customer A
ip vrf CUSTOMER_A
  rd 65001:100
  route-target export 65001:100
  route-target import 65001:100

! Assign interface to VRF
interface GigabitEthernet0/0
  ip vrf forwarding CUSTOMER_A
  ip address 10.1.0.1 255.255.255.0
```

---

## MPLS Traffic Engineering (MPLS-TE)

MPLS-TE allows explicit path control — route traffic along specific paths rather than shortest path.

```
! Constrained SPF (CSPF) calculates explicit path
! RSVP-TE signals the LSP and reserves bandwidth

interface Tunnel1
  ip unnumbered Loopback0
  tunnel destination 4.4.4.4
  tunnel mode mpls traffic-eng
  tunnel mpls traffic-eng bandwidth 100000   ! 100 Mbps
  tunnel mpls traffic-eng path-option 1 explicit name PATH1
  tunnel mpls traffic-eng path-option 2 dynamic

ip explicit-path name PATH1 enable
  next-address 10.0.0.2
  next-address 10.0.0.6
```

---

## Verification Commands

```
! Show MPLS forwarding table (LFIB)
show mpls forwarding-table

! Show LDP neighbors
show mpls ldp neighbor

! Show LDP bindings
show mpls ldp bindings

! Show VRF routing table
show ip route vrf CUSTOMER_A

! Show MPLS-TE tunnels
show mpls traffic-eng tunnels

! Show RSVP neighbors
show ip rsvp neighbor
```

---

## Key Takeaways

- MPLS uses **labels** for fast forwarding without per-hop IP lookups
- The **ingress LER** assigns labels; **transit LSRs** swap them; **egress LER** removes them
- **MPLS L3VPN** is the primary use case — isolating customer traffic on shared infrastructure
- **MPLS-TE** enables traffic engineering beyond shortest-path routing
- **LDP** distributes labels; **RSVP-TE** distributes labels with bandwidth reservation

---

## Further Reading

- [RFC 3031 — MPLS Architecture](https://tools.ietf.org/html/rfc3031)
- [RFC 4364 — MPLS L3VPN](https://tools.ietf.org/html/rfc4364)
- [RFC 3209 — RSVP-TE](https://tools.ietf.org/html/rfc3209)
