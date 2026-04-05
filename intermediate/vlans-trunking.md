# VLANs & Trunking

## Overview

A **VLAN (Virtual Local Area Network)** is a logical segmentation of a physical network at Layer 2. VLANs allow you to separate devices into different broadcast domains regardless of their physical location on the switch.

---

## Why VLANs?

| Problem | VLAN Solution |
|---------|--------------|
| Too many broadcast packets | Each VLAN is its own broadcast domain |
| Security — all devices on same network | Isolate departments (Sales, HR, Engineering) |
| Scalability — adding switches extends broadcast | VLANs span switches via trunks |
| QoS — voice and data mixed | Separate voice VLAN with QoS markings |

---

## VLAN Types

| Type | Description |
|------|-------------|
| **Data VLAN** | Carries user-generated traffic |
| **Native VLAN** | Untagged traffic on a trunk (default: VLAN 1) |
| **Management VLAN** | Used for remote switch management (SSH/Telnet) |
| **Voice VLAN** | Dedicated to VoIP traffic |

---

## 802.1Q Tagging

When a frame crosses a **trunk link**, a **4-byte 802.1Q tag** is inserted into the Ethernet frame header:

```
Original Ethernet Frame:
┌──────────┬──────────┬─────────┬──────────────┐
│Dest. MAC │ Src. MAC │  Type  │   Payload    │
└──────────┴──────────┴─────────┴──────────────┘

802.1Q Tagged Frame:
┌──────────┬──────────┬─────────────────────────┬─────────┬──────────────┐
│Dest. MAC │ Src. MAC │ 802.1Q Tag (4 bytes)    │  Type  │   Payload    │
│          │          │ TPID=0x8100 | PCP | DEI │ VLAN ID│              │
└──────────┴──────────┴─────────────────────────┴─────────┴──────────────┘
```

- **TPID** — Tag Protocol Identifier (0x8100 = 802.1Q)
- **PCP** — Priority Code Point (3 bits, QoS)
- **DEI** — Drop Eligible Indicator
- **VID** — VLAN ID (12 bits, values 1–4094)

---

## Access vs Trunk Ports

| Port Type | Traffic | Tagging | Connected to |
|-----------|---------|---------|--------------|
| **Access** | Single VLAN | Untagged | End hosts (PC, printer) |
| **Trunk** | Multiple VLANs | 802.1Q tagged | Other switches, routers |

---

## Cisco IOS Configuration

### Creating VLANs

```
Switch# configure terminal
Switch(config)# vlan 10
Switch(config-vlan)# name SALES
Switch(config-vlan)# exit
Switch(config)# vlan 20
Switch(config-vlan)# name ENGINEERING
Switch(config-vlan)# exit
```

### Access Port

```
Switch(config)# interface GigabitEthernet0/1
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 10
Switch(config-if)# exit
```

### Trunk Port

```
Switch(config)# interface GigabitEthernet0/24
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk encapsulation dot1q     ! (older platforms)
Switch(config-if)# switchport trunk allowed vlan 10,20,30
Switch(config-if)# switchport trunk native vlan 99          ! non-default native VLAN
Switch(config-if)# exit
```

### Verification

```
Switch# show vlan brief
Switch# show interfaces trunk
Switch# show interfaces GigabitEthernet0/1 switchport
```

---

## Native VLAN Security

The **native VLAN** carries untagged frames on a trunk. **VLAN hopping attacks** exploit the native VLAN:

1. Attacker on VLAN 1 (default native) sends double-tagged frames
2. First switch strips the outer tag (VLAN 1)
3. Second switch forwards the inner tag to the target VLAN

**Mitigation:**
```
! Change native VLAN from default (1) to unused VLAN
switchport trunk native vlan 999

! Explicitly tag native VLAN
vlan dot1q tag native

! Disable DTP (dynamic trunking) on access ports
switchport nonegotiate
switchport mode access
```

---

## VTP (VLAN Trunking Protocol)

VTP propagates VLAN definitions across all switches in a domain, reducing manual configuration.

| Mode | Description |
|------|-------------|
| **Server** | Creates, modifies, deletes VLANs; propagates changes |
| **Client** | Receives VLAN info; cannot create VLANs |
| **Transparent** | Forwards VTP but keeps its own VLAN database |
| **Off** | Does not participate in VTP |

> **Warning:** A switch with a higher revision number can wipe all VLANs on a domain. Always reset the revision number before adding a switch to a production network.

---

## Key Takeaways

- VLANs create logical network segmentation at Layer 2
- **Access ports** connect end devices; **trunk ports** carry multiple VLANs
- **802.1Q** tagging identifies VLAN membership across trunk links
- Change the native VLAN from VLAN 1 to prevent VLAN hopping attacks
- Use VTP carefully — a misconfigured revision number can delete all VLANs

---

## Further Reading

- [IEEE 802.1Q Standard](https://standards.ieee.org/standard/802_1Q-2018.html)
- [RFC 5517 — Cisco Systems' Private VLANs](https://tools.ietf.org/html/rfc5517)
- [Cisco VTP Guide](https://www.cisco.com/c/en/us/support/docs/lan-switching/vtp/10558-21.html)
