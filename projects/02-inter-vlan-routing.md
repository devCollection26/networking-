# Project 2: Inter-VLAN Routing

**Level:** 🟡 Intermediate  
**Tools:** GNS3 / Cisco Packet Tracer  
**Time:** ~45 minutes  
**Prerequisites:** [Project 1 — Basic LAN Setup](01-basic-lan-setup.md), [VLANs & Trunking](../intermediate/vlans-trunking.md)

---

## Objective

Configure **inter-VLAN routing** so that devices in different VLANs can communicate through a Layer 3 device. Two methods will be covered:
1. **Router-on-a-Stick** — using a single router interface with sub-interfaces
2. **Layer 3 Switch (SVI)** — using a multilayer switch

---

## Topology

```
               [Router R1]
                    │
               Trunk (802.1Q)
               Fa0/0 (all VLANs)
                    │
              [Switch SW1]
             /           \
     Access VLAN 10    Access VLAN 20
          │                  │
        [PC1]              [PC2]
    192.168.10.10/24   192.168.20.10/24
```

**Address Plan:**

| VLAN | Name | Network | Gateway |
|------|------|---------|---------|
| VLAN 10 | SALES | 192.168.10.0/24 | 192.168.10.1 |
| VLAN 20 | ENGINEERING | 192.168.20.0/24 | 192.168.20.1 |

| Device | Interface | IP Address | VLAN |
|--------|-----------|-----------|------|
| R1 | Fa0/0.10 | 192.168.10.1/24 | 10 |
| R1 | Fa0/0.20 | 192.168.20.1/24 | 20 |
| PC1 | NIC | 192.168.10.10/24 | 10 |
| PC2 | NIC | 192.168.20.10/24 | 20 |

---

## Method 1: Router-on-a-Stick

### Step 1: Configure VLANs on the Switch

```
SW1> enable
SW1# configure terminal

! Create VLANs
SW1(config)# vlan 10
SW1(config-vlan)# name SALES
SW1(config-vlan)# exit

SW1(config)# vlan 20
SW1(config-vlan)# name ENGINEERING
SW1(config-vlan)# exit

! Configure access ports
SW1(config)# interface FastEthernet0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# spanning-tree portfast
SW1(config-if)# exit

SW1(config)# interface FastEthernet0/2
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 20
SW1(config-if)# spanning-tree portfast
SW1(config-if)# exit

! Configure trunk to router
SW1(config)# interface FastEthernet0/24
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# exit

SW1(config)# end
SW1# write memory
```

**Verify:**
```
SW1# show vlan brief
SW1# show interfaces trunk
```

---

### Step 2: Configure Router Sub-interfaces

```
R1> enable
R1# configure terminal

! Enable the physical interface (no IP on physical interface)
R1(config)# interface FastEthernet0/0
R1(config-if)# no shutdown
R1(config-if)# exit

! VLAN 10 sub-interface
R1(config)# interface FastEthernet0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# exit

! VLAN 20 sub-interface
R1(config)# interface FastEthernet0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
R1(config-subif)# exit

R1(config)# end
R1# write memory
```

**Verify:**
```
R1# show ip interface brief
R1# show interfaces FastEthernet0/0.10
```

---

### Step 3: Configure PCs

**PC1 (VLAN 10):**
```
PC1> ip 192.168.10.10/24 192.168.10.1
```

**PC2 (VLAN 20):**
```
PC2> ip 192.168.20.10/24 192.168.20.1
```

---

### Step 4: Test Inter-VLAN Routing

```
! PC1 pings PC2 (different VLAN — must go through router)
PC1> ping 192.168.20.10
84 bytes from 192.168.20.10 icmp_seq=1 ttl=63 time=1.8 ms

! PC1 pings gateway
PC1> ping 192.168.10.1
84 bytes from 192.168.10.1 icmp_seq=1 ttl=255 time=0.9 ms

! Traceroute to see the path (note TTL=63 means it went through a router hop)
PC1> trace 192.168.20.10
trace to 192.168.20.10, 8 hops max
  1  192.168.10.1  0.982 ms    ← Router
  2  192.168.20.10  1.542 ms   ← Destination
```

---

## Method 2: Layer 3 Switch with SVIs

Instead of a router, use a **multilayer switch** (e.g., Cisco 3560/3750).

```
! Enable IP routing on the switch
SW3L(config)# ip routing

! Create SVI (Switch Virtual Interface) for each VLAN
SW3L(config)# interface vlan 10
SW3L(config-if)# ip address 192.168.10.1 255.255.255.0
SW3L(config-if)# no shutdown
SW3L(config-if)# exit

SW3L(config)# interface vlan 20
SW3L(config-if)# ip address 192.168.20.1 255.255.255.0
SW3L(config-if)# no shutdown
SW3L(config-if)# exit
```

**Verify:**
```
SW3L# show ip route
SW3L# show interfaces vlan 10
```

---

## Comparison: Router-on-a-Stick vs Layer 3 Switch

| Feature | Router-on-a-Stick | Layer 3 Switch |
|---------|------------------|----------------|
| Hardware | Router + Switch | Single L3 switch |
| Performance | Limited by router CPU | Hardware-based switching (ASICs) |
| Cost | Higher (two devices) | Lower (one device) |
| Scalability | Limited by sub-interfaces | Scales to hundreds of VLANs |
| Best for | Small networks, labs | Enterprise deployments |

---

## Troubleshooting

| Problem | Check |
|---------|-------|
| Ping fails between VLANs | `show ip route` on router — both networks present? |
| Sub-interface down | Physical interface up? `no shutdown` on both? |
| VLAN not in switch database | `show vlan brief` — VLAN exists and active? |
| Trunk not passing VLAN | `show interfaces trunk` — VLAN in allowed list? |

---

## What You Learned

- How to create VLANs and configure access/trunk ports
- How router-on-a-stick uses sub-interfaces and 802.1Q encapsulation
- How Layer 3 switches use SVIs to route between VLANs
- How inter-VLAN routing adds a router hop (TTL decremented)

---

## Next Steps

- Scale to multiple areas → [Project 3: OSPF Multi-Area](03-ospf-multi-area.md)
- Understand trunking in depth → [VLANs & Trunking](../intermediate/vlans-trunking.md)
