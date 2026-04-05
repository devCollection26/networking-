# Project 4: BGP Peering Lab

**Level:** 🔴 Advanced  
**Tools:** GNS3 / Cisco IOS  
**Time:** ~90 minutes  
**Prerequisites:** [BGP](../advanced/bgp.md), [OSPF](../intermediate/ospf.md)

---

## Objective

Establish **eBGP** (external BGP) and **iBGP** (internal BGP) sessions between autonomous systems. By the end, you will:
- Configure eBGP peering between two autonomous systems
- Configure iBGP peering within an AS
- Advertise and filter prefixes with BGP
- Manipulate BGP path attributes

---

## Topology

```
AS 65001                                    AS 65002
┌──────────────────────────┐          ┌──────────────────────────┐
│                          │          │                          │
│  [R1]──────iBGP──────[R2]│          │  [R4]──────iBGP──────[R5]│
│    │         Loopback    │          │    │         Loopback    │
│  LAN1      10.255.1.0/24 │          │  LAN4      10.255.2.0/24 │
│ 10.1.1.0/24              │          │ 10.2.1.0/24              │
│          [R2]──eBGP──[R3]│          │                          │
│          203.0.113.1  .2 │          │                          │
└──────────────────────────┘          └──────────────────────────┘

R2 (AS 65001) and R3 (AS 65002) are the eBGP peers
```

### Simplified Topology (2 ASes, 4 routers)

```
AS 65001                      AS 65002
                                        
[R1]─────[R2]═══eBGP═══[R3]─────[R4]
  .1      .2   203.0.113.x  .1     .1
10.1.1  10.255            10.255  10.2.1
         (iBGP            (iBGP
         R1-R2)           R3-R4)
```

**Address Plan:**

| Link | Network | Left IP | Right IP |
|------|---------|---------|---------|
| R1 LAN | 10.1.1.0/24 | R1: 10.1.1.1/24 | — |
| R1–R2 (OSPF) | 10.255.1.0/30 | R1: 10.255.1.1/30 | R2: 10.255.1.2/30 |
| R2–R3 (eBGP) | 203.0.113.0/30 | R2: 203.0.113.1/30 | R3: 203.0.113.2/30 |
| R3–R4 (OSPF) | 10.255.2.0/30 | R3: 10.255.2.1/30 | R4: 10.255.2.2/30 |
| R4 LAN | 10.2.1.0/24 | R4: 10.2.1.1/24 | — |

**Loopbacks:**

| Router | Loopback | AS |
|--------|----------|-----|
| R1 | 1.1.1.1/32 | 65001 |
| R2 | 2.2.2.2/32 | 65001 |
| R3 | 3.3.3.3/32 | 65002 |
| R4 | 4.4.4.4/32 | 65002 |

---

## Step 1: Configure IP Addresses

Configure all IP addresses per the address plan (refer to [Project 3](03-ospf-multi-area.md) for the pattern). Configure loopbacks on all routers.

---

## Step 2: Configure IGP (OSPF) Within Each AS

### AS 65001 — R1 and R2

```
! R1
router ospf 1
  router-id 1.1.1.1
  network 1.1.1.1 0.0.0.0 area 0
  network 10.1.1.0 0.0.0.255 area 0
  network 10.255.1.0 0.0.0.3 area 0
  passive-interface GigabitEthernet0/0

! R2
router ospf 1
  router-id 2.2.2.2
  network 2.2.2.2 0.0.0.0 area 0
  network 10.255.1.0 0.0.0.3 area 0
```

### AS 65002 — R3 and R4

```
! R3
router ospf 1
  router-id 3.3.3.3
  network 3.3.3.3 0.0.0.0 area 0
  network 10.255.2.0 0.0.0.3 area 0

! R4
router ospf 1
  router-id 4.4.4.4
  network 4.4.4.4 0.0.0.0 area 0
  network 10.2.1.0 0.0.0.255 area 0
  network 10.255.2.0 0.0.0.3 area 0
  passive-interface GigabitEthernet0/0
```

**Verify OSPF:**
```
R2# show ip ospf neighbor
R2# show ip route ospf
```

---

## Step 3: Configure eBGP Between R2 and R3

```
! R2 — in AS 65001, peering with R3 in AS 65002
router bgp 65001
  bgp router-id 2.2.2.2
  !
  ! eBGP peer — R3
  neighbor 203.0.113.2 remote-as 65002
  neighbor 203.0.113.2 description eBGP-to-AS65002
  !
  ! Advertise the AS 65001 LAN
  network 10.1.1.0 mask 255.255.255.0
```

```
! R3 — in AS 65002, peering with R2 in AS 65001
router bgp 65002
  bgp router-id 3.3.3.3
  !
  ! eBGP peer — R2
  neighbor 203.0.113.1 remote-as 65001
  neighbor 203.0.113.1 description eBGP-to-AS65001
  !
  ! Advertise the AS 65002 LAN (via R4 — need static or redistribution)
  network 10.2.1.0 mask 255.255.255.0
```

**Verify eBGP:**
```
R2# show bgp summary
R2# show ip bgp
R2# show ip route bgp
```

Expected:
```
R2# show bgp summary
Neighbor        V    AS MsgRcvd MsgSent   TblVer  InQ OutQ Up/Down  State/PfxRcd
203.0.113.2     4 65002      15      14        3    0    0 00:08:32        1
```

---

## Step 4: Configure iBGP Within Each AS

iBGP distributes BGP routes received from eBGP to all routers within the AS.

```
! R2 — iBGP peer with R1 (use loopbacks for stability)
router bgp 65001
  neighbor 1.1.1.1 remote-as 65001           ! iBGP — same AS
  neighbor 1.1.1.1 update-source Loopback0
  neighbor 1.1.1.1 next-hop-self             ! set next-hop to self for iBGP

! R1 — iBGP peer with R2
router bgp 65001
  bgp router-id 1.1.1.1
  neighbor 2.2.2.2 remote-as 65001
  neighbor 2.2.2.2 update-source Loopback0
  neighbor 2.2.2.2 next-hop-self
```

```
! R3 — iBGP peer with R4
router bgp 65002
  neighbor 4.4.4.4 remote-as 65002
  neighbor 4.4.4.4 update-source Loopback0
  neighbor 4.4.4.4 next-hop-self

! R4 — iBGP peer with R3
router bgp 65002
  bgp router-id 4.4.4.4
  neighbor 3.3.3.3 remote-as 65002
  neighbor 3.3.3.3 update-source Loopback0
  neighbor 3.3.3.3 next-hop-self
```

**Verify iBGP:**
```
R1# show bgp summary
R1# show ip bgp
R1# show ip route bgp
```

---

## Step 5: Test End-to-End Connectivity

```
! R1 should be able to reach R4's LAN
R1# ping 10.2.1.1 source 10.1.1.1
!!!!!

! Trace the path
R1# traceroute 10.2.1.1 source 10.1.1.1
  1  10.255.1.2 (R2)
  2  203.0.113.2 (R3)
  3  10.255.2.2 (R4)
  4  10.2.1.1
```

---

## Step 6: BGP Path Manipulation

### Influence Outbound with Local Preference

```
! Prefer routes learned via R3 (AS65002) — set higher local preference
route-map PREFER_R3 permit 10
  set local-preference 200

router bgp 65001
  neighbor 203.0.113.2 route-map PREFER_R3 in
```

### Influence Inbound with AS Path Prepending

```
! Make AS65001 appear longer so AS65002 prefers alternative path
route-map PREPEND_OUT permit 10
  set as-path prepend 65001 65001

router bgp 65001
  neighbor 203.0.113.2 route-map PREPEND_OUT out
```

### Filter Prefixes with Prefix-Lists

```
! Only advertise 10.1.1.0/24 to AS65002
ip prefix-list ADVERTISE_ONLY seq 10 permit 10.1.1.0/24

router bgp 65001
  neighbor 203.0.113.2 prefix-list ADVERTISE_ONLY out
```

---

## Verification Commands

```
! Show BGP table
show ip bgp

! Show BGP summary (neighbor states)
show bgp summary

! Show specific prefix and path details
show ip bgp 10.2.1.0

! Show routes advertised to a neighbor
show ip bgp neighbors 203.0.113.2 advertised-routes

! Show routes received from a neighbor
show ip bgp neighbors 203.0.113.2 received-routes

! Show routes in the routing table
show ip route bgp

! Verify AS path
show ip bgp regexp _65002_
```

---

## What You Learned

- How eBGP establishes TCP sessions between different ASes
- How iBGP propagates external routes within an AS
- The importance of `next-hop-self` in iBGP
- How to use `route-maps`, `prefix-lists`, and BGP attributes for path control

---

## Next Steps

- Study → [BGP](../advanced/bgp.md) for full attribute reference
- Add a third AS and practice multi-homing
- Implement BGP communities for scalable policy management
