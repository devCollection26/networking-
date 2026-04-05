# OSPF — Open Shortest Path First

## Overview

**OSPF (Open Shortest Path First)** is a **link-state** Interior Gateway Protocol (IGP) defined in **RFC 2328**. It is widely used in enterprise and service provider networks.

| Feature | Value |
|---------|-------|
| Protocol Type | Link-state |
| Algorithm | Dijkstra's SPF |
| Metric | Cost (based on bandwidth) |
| Administrative Distance | 110 |
| Transport | IP Protocol 89 |
| Multicast Addresses | 224.0.0.5 (all OSPF routers), 224.0.0.6 (DR/BDR) |
| Version | OSPFv2 (IPv4), OSPFv3 (IPv6) |

---

## How OSPF Works

1. **Discover Neighbours** — exchange Hello packets; form adjacencies
2. **Exchange LSAs** — routers share Link State Advertisements describing their connections
3. **Build LSDB** — all routers in an area build an identical Link State Database
4. **Run SPF** — each router independently runs Dijkstra's algorithm on the LSDB
5. **Install Routes** — best paths installed in the routing table

---

## OSPF Hello Protocol

OSPF routers send **Hello packets** every `Hello interval` (default 10s on broadcast, 30s on NBMA).

Neighbours form an adjacency when these parameters match:
- Hello and Dead intervals
- Area ID
- Authentication
- Stub area flags
- MTU (optional)

### Neighbour States

```
Down → Init → 2-Way → ExStart → Exchange → Loading → Full
```

| State | Meaning |
|-------|---------|
| **Down** | No Hellos received |
| **Init** | Hello received but our Router ID not in it |
| **2-Way** | Bidirectional communication; DR/BDR election happens here |
| **ExStart** | Master/slave negotiation for DBD exchange |
| **Exchange** | Exchanging Database Description (DBD) packets |
| **Loading** | Requesting missing LSAs with LSR/LSU |
| **Full** | LSDB synchronised; fully adjacent |

---

## DR and BDR Election

On **multi-access networks** (Ethernet), OSPF elects a **Designated Router (DR)** and **Backup DR (BDR)** to reduce the number of adjacencies.

```
Without DR/BDR: n*(n-1)/2 adjacencies
With DR/BDR: n-1 adjacencies (each router adjacent only to DR/BDR)
```

### Election Criteria (in order)
1. Highest **OSPF priority** (default 1; 0 = not eligible)
2. Highest **Router ID** (highest loopback IP, then highest interface IP)

```
! Set OSPF priority (higher = more likely to become DR)
interface GigabitEthernet0/1
  ip ospf priority 100

! Prevent becoming DR/BDR
interface GigabitEthernet0/1
  ip ospf priority 0
```

---

## OSPF Areas

OSPF uses a **two-level hierarchy** to scale:

```
                    ┌──────────────────────┐
                    │   Area 0 (Backbone)  │
                    │  R1 ─── R2 ─── R3   │
                    └───┬──────────────┬───┘
                        │              │
              ┌─────────┴──┐      ┌───┴─────────┐
              │   Area 1   │      │   Area 2    │
              │ R4─R5─R6  │      │  R7─R8─R9  │
              └────────────┘      └─────────────┘
```

| Router Type | Role |
|-------------|------|
| **Internal Router** | All interfaces in one area |
| **ABR (Area Border Router)** | Connects multiple areas; summarises routes |
| **ASBR (AS Boundary Router)** | Redistributes routes from other protocols |
| **Backbone Router** | Has at least one interface in Area 0 |

### Area Types

| Area Type | Description |
|-----------|-------------|
| **Backbone (Area 0)** | Required; all other areas connect here |
| **Standard** | Receives all LSA types |
| **Stub** | No external LSAs (Type 5); uses default route |
| **Totally Stubby** | No external or inter-area LSAs; Cisco proprietary |
| **NSSA** | Like stub but allows limited external routes (Type 7) |

---

## OSPF Cost

OSPF cost = **Reference Bandwidth / Interface Bandwidth**

Default reference bandwidth = 100 Mbps

| Interface Speed | Cost |
|----------------|------|
| 10 Mbps | 10 |
| 100 Mbps | 1 |
| 1 Gbps | 1 (same as 100M — problematic!) |
| 10 Gbps | 1 |

> **Best Practice:** Increase reference bandwidth for high-speed interfaces:
> ```
> router ospf 1
>   auto-cost reference-bandwidth 10000    ! 10 Gbps
> ```

---

## Basic Configuration (Cisco IOS)

```
! Enable OSPF process 1
router ospf 1
  router-id 1.1.1.1                        ! Recommended: manually set Router ID
  network 192.168.1.0 0.0.0.255 area 0    ! Wildcard mask
  network 10.0.0.0 0.0.0.3 area 0
  passive-interface GigabitEthernet0/0     ! Don't send Hellos on this interface
  auto-cost reference-bandwidth 10000

! Interface-level OSPF (preferred in OSPFv3 style)
interface GigabitEthernet0/1
  ip ospf 1 area 0
  ip ospf cost 5
  ip ospf hello-interval 5
  ip ospf dead-interval 20
```

### Route Summarisation at ABR

```
router ospf 1
  area 1 range 10.1.0.0 255.255.0.0    ! Summarise Area 1 routes
```

---

## Verification Commands

```
! Show OSPF neighbor table
show ip ospf neighbor

! Show OSPF routes in routing table
show ip route ospf

! Show LSDB
show ip ospf database

! Show OSPF interface details
show ip ospf interface GigabitEthernet0/1

! Show OSPF process details
show ip ospf
```

---

## OSPF Authentication

```
! MD5 authentication on interface
interface GigabitEthernet0/1
  ip ospf authentication message-digest
  ip ospf message-digest-key 1 md5 MySecretKey

! Area-wide authentication
router ospf 1
  area 0 authentication message-digest
```

---

## Key Takeaways

- OSPF is a **link-state** protocol — routers know the full topology
- **Area 0** (backbone) is mandatory; all areas must connect to it
- OSPF elects a **DR/BDR** on broadcast networks to reduce flooding
- Adjust **reference bandwidth** to accurately reflect modern link speeds
- Use **passive-interface** on non-routing interfaces (user-facing)
- Manually set **Router IDs** for deterministic behaviour

---

## Further Reading

- [RFC 2328 — OSPFv2](https://tools.ietf.org/html/rfc2328)
- [RFC 5340 — OSPFv3 for IPv6](https://tools.ietf.org/html/rfc5340)
- [Cisco OSPF Design Guide](https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/7039-1.html)
