# Project 1: Basic LAN Setup

**Level:** 🟢 Beginner  
**Tools:** GNS3 / Cisco Packet Tracer  
**Time:** ~30 minutes

---

## Objective

Build a small Local Area Network (LAN) from scratch. By the end of this lab, you will have:
- Configured IP addresses on routers and PCs
- Verified connectivity using `ping`
- Understood basic switch and router operation

---

## Topology

```
          192.168.1.1/24
              [Router R1]
                   │
                   │ Fa0/0
                   │
             [Switch SW1]
            /     │     \
           /      │      \
         Fa0/1  Fa0/2   Fa0/3
          │      │        │
        [PC1]  [PC2]    [PC3]
    .10/24  .11/24   .12/24
```

**Address Plan:**

| Device | Interface | IP Address | Subnet Mask | Gateway |
|--------|-----------|-----------|-------------|---------|
| R1 | Fa0/0 | 192.168.1.1 | 255.255.255.0 | — |
| PC1 | NIC | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 |
| PC2 | NIC | 192.168.1.11 | 255.255.255.0 | 192.168.1.1 |
| PC3 | NIC | 192.168.1.12 | 255.255.255.0 | 192.168.1.1 |

---

## Step-by-Step Instructions

### Step 1: Add Devices in GNS3/Packet Tracer

1. Open your simulation tool
2. Drag one **Router** (e.g., Cisco 2911), one **Switch** (e.g., Cisco 2960), and three **PCs**
3. Connect:
   - Router Fa0/0 → Switch Fa0/1 (uplink)
   - Switch Fa0/1 → PC1
   - Switch Fa0/2 → PC2
   - Switch Fa0/3 → PC3
4. Use **straight-through** cables for PC→Switch and **straight-through** for Switch→Router (on managed switches)

---

### Step 2: Configure the Router

Open the Router's CLI console and enter:

```
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface FastEthernet0/0
R1(config-if)# description LAN Interface
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# end
R1# write memory
```

**Verify:**
```
R1# show interface FastEthernet0/0
R1# show ip interface brief
```

Expected output:
```
Interface          IP-Address      OK? Method Status   Protocol
FastEthernet0/0    192.168.1.1     YES manual up       up
```

---

### Step 3: Configure the Switch (Optional — for managed switch)

A basic switch works without configuration. For management access, configure a management IP:

```
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
SW1(config)# interface vlan 1
SW1(config-if)# ip address 192.168.1.2 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# exit
SW1(config)# ip default-gateway 192.168.1.1
SW1(config)# end
SW1# write memory
```

---

### Step 4: Configure PC IP Addresses

In Packet Tracer, click each PC → Desktop → IP Configuration.

Or in GNS3 using VPCS (Virtual PC Simulator):

**PC1:**
```
PC1> ip 192.168.1.10/24 192.168.1.1
PC1> show
```

**PC2:**
```
PC2> ip 192.168.1.11/24 192.168.1.1
```

**PC3:**
```
PC3> ip 192.168.1.12/24 192.168.1.1
```

---

### Step 5: Verify Connectivity

**Ping from PC1 to PC2:**
```
PC1> ping 192.168.1.11
84 bytes from 192.168.1.11 icmp_seq=1 ttl=64 time=0.5 ms
84 bytes from 192.168.1.11 icmp_seq=2 ttl=64 time=0.4 ms
```

**Ping from PC1 to Router:**
```
PC1> ping 192.168.1.1
84 bytes from 192.168.1.1 icmp_seq=1 ttl=255 time=1.2 ms
```

**Ping from PC1 to PC3:**
```
PC1> ping 192.168.1.12
```

**Check MAC address table on switch:**
```
SW1# show mac address-table
```

---

## Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| Interface shows "down/down" | No cable or wrong cable | Check physical connections |
| Interface shows "up/down" | Other end not configured | Configure and `no shutdown` both ends |
| Ping fails between PCs | Wrong IP/mask | Verify addresses are in the same /24 |
| Ping fails to router | Wrong default gateway | Set gateway to 192.168.1.1 |

---

## What You Learned

- How to configure IP addresses on router interfaces
- How switches forward frames using MAC address tables
- How to verify connectivity with `ping`
- How to check interface status with `show ip interface brief`

---

## Next Steps

- Add a second subnet and configure routing → [Project 2: Inter-VLAN Routing](02-inter-vlan-routing.md)
- Learn about subnetting → [IP Addressing & Subnetting](../basics/ip-addressing-subnetting.md)
