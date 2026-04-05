# BGP — Border Gateway Protocol

## Overview

**BGP (Border Gateway Protocol)** is the routing protocol of the internet. It is a **path-vector** protocol that exchanges reachability information between **Autonomous Systems (AS)**.

| Feature | Value |
|---------|-------|
| Protocol Type | Path-vector (exterior gateway) |
| RFC | RFC 4271 |
| Transport | TCP port 179 |
| Administrative Distance | eBGP: 20, iBGP: 200 |
| Metric | AS path length (plus many attributes) |
| Version | BGP-4 (current) |

---

## BGP Types

| Type | Peers | Description |
|------|-------|-------------|
| **eBGP** (External BGP) | Different ASes | Between different organisations or ISPs |
| **iBGP** (Internal BGP) | Same AS | Between routers in the same organisation |

```
AS 65001                AS 65002               AS 65003
 R1 ──── eBGP ──── R2 ──── eBGP ──── R3
 R1 ── iBGP ── R4        R2 ── iBGP ── R5
```

---

## Autonomous System (AS)

An AS is a collection of IP networks under a single administrative domain that presents a unified routing policy to the internet.

| AS Number Range | Type |
|----------------|------|
| 1 – 64511 | Public ASes (IANA assigned) |
| 64512 – 65534 | Private ASes (RFC 6996) |
| 65535 | Reserved |
| 131072 – 4199999999 | 4-byte public ASes |

---

## BGP Path Attributes

BGP selects the best path using a series of **path attributes**:

| Attribute | Type | Description |
|-----------|------|-------------|
| **Weight** | Cisco-proprietary | Highest preferred; local to router |
| **Local Preference** | Well-known | Highest preferred; shared within AS |
| **Locally Originated** | — | Prefers locally originated routes |
| **AS Path** | Well-known | Shortest AS path preferred; also loop prevention |
| **Origin** | Well-known | IGP > EGP > Incomplete |
| **MED** | Optional | Multi-exit discriminator; lowest preferred |
| **eBGP over iBGP** | — | Prefers eBGP-learned routes |
| **IGP metric** | — | Lowest metric to NEXT_HOP preferred |
| **Router ID** | — | Lowest RID as tiebreaker |

### BGP Best Path Selection Mnemonic

**W**e **L**ove **O**ranges **A**s **O**ranges **M**ean **P**ure **R**efreshment

- **W**eight (highest)
- **L**ocal Preference (highest)
- **O**riginated locally
- **A**S Path (shortest)
- **O**rigin (IGP < EGP < ?)
- **M**ED (lowest)
- **P**eering type (eBGP > iBGP)
- **R**outer ID (lowest)

---

## Basic BGP Configuration (Cisco IOS)

### eBGP Peering

```
! Router in AS 65001
router bgp 65001
  bgp router-id 1.1.1.1
  neighbor 203.0.113.2 remote-as 65002          ! eBGP peer
  neighbor 203.0.113.2 description ISP-Uplink
  neighbor 203.0.113.2 ebgp-multihop 2          ! if not directly connected
  !
  network 198.51.100.0 mask 255.255.255.0        ! advertise this network
```

### iBGP Peering (Full Mesh)

```
! R1 in AS 65001
router bgp 65001
  bgp router-id 1.1.1.1
  neighbor 10.0.0.2 remote-as 65001             ! iBGP peer (same AS)
  neighbor 10.0.0.2 update-source Loopback0     ! use stable loopback
  neighbor 10.0.0.3 remote-as 65001
  neighbor 10.0.0.3 update-source Loopback0
```

### Route Reflector (avoids iBGP full mesh)

iBGP requires a **full mesh** (every router peers with every other). Route Reflectors break this requirement:

```
! Configure R2 as Route Reflector
router bgp 65001
  neighbor 10.0.0.1 remote-as 65001
  neighbor 10.0.0.1 route-reflector-client     ! R1 is a client
  neighbor 10.0.0.3 remote-as 65001
  neighbor 10.0.0.3 route-reflector-client     ! R3 is a client
```

---

## BGP Route Manipulation

### Local Preference (prefer outbound path)

```
! Set high local preference for routes from preferred peer
route-map PREFER_ISP1 permit 10
  set local-preference 200

router bgp 65001
  neighbor 203.0.113.2 route-map PREFER_ISP1 in
```

### AS Path Prepending (influence inbound traffic)

```
! Make AS 65001 look longer to make this path less preferred
route-map AS_PREPEND permit 10
  set as-path prepend 65001 65001 65001

router bgp 65001
  neighbor 203.0.113.6 route-map AS_PREPEND out
```

### MED (influence inbound on multi-homed connections to same AS)

```
route-map SET_MED permit 10
  set metric 100

router bgp 65001
  neighbor 203.0.113.2 route-map SET_MED out
```

---

## BGP Communities

Communities are 32-bit tags attached to routes, used to group routes and apply policies.

```
! Set community on outbound route
route-map TAG_ROUTE permit 10
  set community 65001:100

! Match community in another policy
ip community-list 1 permit 65001:100

route-map MATCH_COMMUNITY permit 10
  match community 1
  set local-preference 150
```

Well-known communities:
| Community | Value | Meaning |
|-----------|-------|---------|
| `no-export` | 0xFFFFFF01 | Do not advertise outside AS |
| `no-advertise` | 0xFFFFFF02 | Do not advertise to any peer |
| `internet` | 0x0 | Advertise normally |

---

## Verification Commands

```
! Show BGP neighbors and state
show bgp summary
show ip bgp summary

! Show BGP table
show ip bgp

! Show specific prefix
show ip bgp 198.51.100.0

! Show BGP neighbors detail
show bgp neighbors 203.0.113.2

! Show BGP advertised routes
show ip bgp neighbors 203.0.113.2 advertised-routes

! Show BGP received routes
show ip bgp neighbors 203.0.113.2 received-routes

! Show BGP routes in routing table
show ip route bgp
```

---

## Key Takeaways

- BGP is the **inter-domain** routing protocol of the internet
- **eBGP** = between ASes; **iBGP** = within an AS
- BGP selects paths using **attributes**, not just hop count
- Use **route-maps** to influence path selection
- Use **Route Reflectors** to avoid iBGP full mesh
- BGP is policy-driven — understand your traffic engineering goals first

---

## Further Reading

- [RFC 4271 — BGP-4](https://tools.ietf.org/html/rfc4271)
- [RFC 4456 — BGP Route Reflection](https://tools.ietf.org/html/rfc4456)
- [RFC 1997 — BGP Communities](https://tools.ietf.org/html/rfc1997)
- [BGP Best Practices (RIPE)](https://www.ripe.net/publications/docs/ripe-714)
