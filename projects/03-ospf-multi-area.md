# Project 3: OSPF Multi-Area Network

**Level:** 🟡 Intermediate  
**Tools:** GNS3 / Cisco IOS  
**Time:** ~60 minutes  
**Prerequisites:** [OSPF](../intermediate/ospf.md), [IP Addressing & Subnetting](../basics/ip-addressing-subnetting.md)

---

## Objective

Design and configure a **multi-area OSPF** topology. By the end, you will:
- Configure OSPF in multiple areas
- Verify proper OSPF adjacencies and LSA exchange
- Configure route summarisation at Area Border Routers
- Understand the role of backbone (Area 0)

---

## Topology

```
Area 1 (10.1.0.0/16)            Area 0 (Backbone)           Area 2 (10.2.0.0/16)
                                                             
  [R3]─────[R4]                                            [R6]─────[R7]
    \       /                                                \       /
     \     /     10.0.12.0/30   10.0.23.0/30               \     /
      [R1]──────────[R2]──────────────[R5]──────────────────[R5]
    (ABR)                           (ABR)
  10.1.1.0/30  10.1.2.0/30    10.0.34.0/30  10.2.1.0/30  10.2.2.0/30
```

### Simplified Topology (3-router, 3-area)

```
        Area 1                Area 0               Area 2
                                                
  [R1]─────────────[R2 ABR]─────────────[R3 ABR]─────────────[R4]
  10.1.1.0/24      10.0.12.0/30         10.0.23.0/30         10.2.1.0/24
  (internal)       (backbone)           (backbone)           (internal)
```

**IP Address Plan:**

| Link | Network | R_left IP | R_right IP |
|------|---------|-----------|------------|
| R1 LAN | 10.1.1.0/24 | R1: 10.1.1.1/24 | — |
| R1–R2 | 10.0.12.0/30 | R1: 10.0.12.1/30 | R2: 10.0.12.2/30 |
| R2–R3 | 10.0.23.0/30 | R2: 10.0.23.1/30 | R3: 10.0.23.2/30 |
| R3–R4 | 10.0.34.0/30 | R3: 10.0.34.1/30 | R4: 10.0.34.2/30 |
| R4 LAN | 10.2.1.0/24 | R4: 10.2.1.1/24 | — |

**Loopbacks (used as Router IDs):**

| Router | Loopback | Area |
|--------|----------|------|
| R1 | 1.1.1.1/32 | Area 1 |
| R2 | 2.2.2.2/32 | Area 0 (ABR) |
| R3 | 3.3.3.3/32 | Area 0 (ABR) |
| R4 | 4.4.4.4/32 | Area 2 |

---

## Step 1: Configure IP Addresses

### R1

```
R1(config)# interface Loopback0
R1(config-if)# ip address 1.1.1.1 255.255.255.255
R1(config-if)# exit

R1(config)# interface GigabitEthernet0/0
R1(config-if)# description LAN Area1
R1(config-if)# ip address 10.1.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit

R1(config)# interface GigabitEthernet0/1
R1(config-if)# description Link to R2
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
```

### R2 (ABR — Area 0 and Area 1)

```
R2(config)# interface Loopback0
R2(config-if)# ip address 2.2.2.2 255.255.255.255

R2(config)# interface GigabitEthernet0/0
R2(config-if)# description Link to R1 (Area 1)
R2(config-if)# ip address 10.0.12.2 255.255.255.252
R2(config-if)# no shutdown

R2(config)# interface GigabitEthernet0/1
R2(config-if)# description Link to R3 (Area 0)
R2(config-if)# ip address 10.0.23.1 255.255.255.252
R2(config-if)# no shutdown
```

### R3 (ABR — Area 0 and Area 2)

```
R3(config)# interface Loopback0
R3(config-if)# ip address 3.3.3.3 255.255.255.255

R3(config)# interface GigabitEthernet0/0
R3(config-if)# description Link to R2 (Area 0)
R3(config-if)# ip address 10.0.23.2 255.255.255.252
R3(config-if)# no shutdown

R3(config)# interface GigabitEthernet0/1
R3(config-if)# description Link to R4 (Area 2)
R3(config-if)# ip address 10.0.34.1 255.255.255.252
R3(config-if)# no shutdown
```

### R4

```
R4(config)# interface Loopback0
R4(config-if)# ip address 4.4.4.4 255.255.255.255

R4(config)# interface GigabitEthernet0/0
R4(config-if)# description LAN Area2
R4(config-if)# ip address 10.2.1.1 255.255.255.0
R4(config-if)# no shutdown

R4(config)# interface GigabitEthernet0/1
R4(config-if)# description Link to R3
R4(config-if)# ip address 10.0.34.2 255.255.255.252
R4(config-if)# no shutdown
```

---

## Step 2: Configure OSPF

### R1 (Area 1 only)

```
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# auto-cost reference-bandwidth 10000
R1(config-router)# network 1.1.1.1 0.0.0.0 area 1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 1
R1(config-router)# network 10.0.12.0 0.0.0.3 area 1
R1(config-router)# passive-interface GigabitEthernet0/0    ! no Hellos on LAN
```

### R2 (ABR — Area 1 toward R1, Area 0 toward R3)

```
R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# auto-cost reference-bandwidth 10000
R2(config-router)# network 2.2.2.2 0.0.0.0 area 0
R2(config-router)# network 10.0.12.0 0.0.0.3 area 1
R2(config-router)# network 10.0.23.0 0.0.0.3 area 0
! Route summarisation for Area 1 at the ABR
R2(config-router)# area 1 range 10.1.0.0 255.255.0.0
```

### R3 (ABR — Area 0 toward R2, Area 2 toward R4)

```
R3(config)# router ospf 1
R3(config-router)# router-id 3.3.3.3
R3(config-router)# auto-cost reference-bandwidth 10000
R3(config-router)# network 3.3.3.3 0.0.0.0 area 0
R3(config-router)# network 10.0.23.0 0.0.0.3 area 0
R3(config-router)# network 10.0.34.0 0.0.0.3 area 2
! Route summarisation for Area 2 at the ABR
R3(config-router)# area 2 range 10.2.0.0 255.255.0.0
```

### R4 (Area 2 only)

```
R4(config)# router ospf 1
R4(config-router)# router-id 4.4.4.4
R4(config-router)# auto-cost reference-bandwidth 10000
R4(config-router)# network 4.4.4.4 0.0.0.0 area 2
R4(config-router)# network 10.2.1.0 0.0.0.255 area 2
R4(config-router)# network 10.0.34.0 0.0.0.3 area 2
R4(config-router)# passive-interface GigabitEthernet0/0
```

---

## Step 3: Verify OSPF

```
! Check OSPF neighbor adjacencies (should be FULL)
R2# show ip ospf neighbor

Neighbor ID     Pri   State           Dead Time   Address         Interface
1.1.1.1           1   FULL/DR         00:00:35    10.0.12.1       Gi0/0
3.3.3.3           1   FULL/-          00:00:39    10.0.23.2       Gi0/1

! Check routing table — should see inter-area routes (O IA)
R1# show ip route ospf

      10.0.0.0/8 is variably subnetted
O IA  10.0.23.0/30 [110/2] via 10.0.12.2, 00:05:10, GigabitEthernet0/1
O IA  10.2.0.0/16 [110/3] via 10.0.12.2, 00:05:10, GigabitEthernet0/1  ← summarised!

! Check LSDB
R2# show ip ospf database summary

! Verify end-to-end connectivity
R1# ping 10.2.1.1 source 10.1.1.1
```

---

## Troubleshooting

| Problem | Command | Fix |
|---------|---------|-----|
| No OSPF neighbors | `show ip ospf neighbor` | Check same area, Hello/Dead timers, MTU |
| Routes missing | `show ip route ospf` | Check `network` statements cover the interface |
| Routes not summarised | `show ip route` on R1 | Verify `area X range` on ABR |
| Wrong Router ID | `show ip ospf` | Set `router-id` manually, then `clear ip ospf process` |

---

## What You Learned

- How OSPF areas reduce LSA flooding (Type 1/2 stay within area)
- How ABRs inject **Type 3 Summary LSAs** into other areas
- How route summarisation at ABRs reduces routing table size
- The mandatory role of **Area 0 (backbone)**

---

## Next Steps

- Add external routes with redistribution (ASBR role)
- Configure stub/totally stubby areas
- Proceed to → [Project 4: BGP Peering](04-bgp-peering.md)
