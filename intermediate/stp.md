# Spanning Tree Protocol (STP)

## Overview

**STP (Spanning Tree Protocol)** is a Layer 2 protocol that prevents **switching loops** in networks with redundant paths. Loops cause **broadcast storms** that can bring down an entire network.

- Original: **STP** (802.1D) — convergence 30–50 seconds
- Improved: **RSTP** (802.1w) — convergence 1–5 seconds
- Per-VLAN: **PVST+** (Cisco) — separate STP instance per VLAN
- Modern: **MSTP** (802.1s) — multiple VLANs mapped to instances

---

## The Problem: Switching Loops

```
     Switch A
    /        \
   /          \
Switch B ─── Switch C
```

Without STP, a broadcast frame from Switch B to Switch A would:
1. Switch A floods to Switch C
2. Switch C floods back to Switch B
3. Switch B floods back to Switch A
4. Infinite loop → **broadcast storm** → network failure

---

## STP Operation

STP builds a **loop-free logical tree** by:
1. Electing a **Root Bridge** — the reference point for the tree
2. Selecting **Root Ports** — best path toward Root Bridge on each non-root switch
3. Selecting **Designated Ports** — best port on each segment toward Root Bridge
4. **Blocking** all other ports

### Step 1: Root Bridge Election

Every switch starts with a **Bridge ID (BID)** = Priority (2 bytes) + MAC address (6 bytes)

- Default priority: **32768**
- Lowest BID wins → Root Bridge
- Best practice: **manually set** the root bridge with a low priority

```
! Set this switch as primary root for VLAN 1
spanning-tree vlan 1 root primary
! or manually:
spanning-tree vlan 1 priority 4096
```

### Step 2: Root Port Selection

On each non-root switch, the port with the **lowest path cost** to the Root Bridge becomes the **Root Port**.

| Link Speed | STP Cost (802.1D) | RSTP Cost (802.1w) |
|------------|------------------|-------------------|
| 10 Mbps | 100 | 2,000,000 |
| 100 Mbps | 19 | 200,000 |
| 1 Gbps | 4 | 20,000 |
| 10 Gbps | 2 | 2,000 |

Tiebreakers (in order):
1. Lowest **root path cost**
2. Lowest **sender BID**
3. Lowest **sender port ID**

### Step 3: Designated Port Selection

On each network segment, the port with the lowest path cost to the Root Bridge becomes the **Designated Port**. The other port is **Blocked**.

---

## STP Port States

### 802.1D (Classic STP) States

```
Blocking → Listening → Learning → Forwarding → Disabled
   15s          15s                  ↑ normal operation
           (timers)
```

| State | Learns MACs | Forwards Frames | Description |
|-------|------------|-----------------|-------------|
| **Blocking** | No | No | Loop prevention; listens to BPDUs |
| **Listening** | No | No | 15s; participates in STP election |
| **Learning** | Yes | No | 15s; builds MAC table |
| **Forwarding** | Yes | Yes | Normal operation |
| **Disabled** | No | No | Administratively shut down |

### 802.1w (RSTP) Port Roles

| Role | Description |
|------|-------------|
| **Root Port** | Best path to root bridge |
| **Designated Port** | Forwards traffic on a segment |
| **Alternate Port** | Backup to root port (replaces Blocking) |
| **Backup Port** | Redundant designated port |
| **Disabled** | Administratively down |

RSTP achieves fast convergence (~1s) through **proposal/agreement** handshake instead of timers.

---

## BPDU (Bridge Protocol Data Unit)

STP uses **BPDUs** to exchange topology information.

| BPDU Field | Description |
|-----------|-------------|
| Root BID | Current Root Bridge |
| Root Path Cost | Accumulated cost to Root |
| Sender BID | This switch's BID |
| Port ID | Sending port |
| Hello Time | 2s (default) |
| Max Age | 20s (default) |
| Forward Delay | 15s (default) |

---

## STP Security Features

### PortFast

Immediately transitions access ports to Forwarding, skipping Listening and Learning.

```
! Enable on an interface
interface GigabitEthernet0/1
  spanning-tree portfast

! Enable globally on all access ports
spanning-tree portfast default
```

> Only use on ports connected to end hosts, never on trunk ports.

### BPDU Guard

If a PortFast port receives a BPDU, it is immediately **err-disabled** (shut down). Prevents rogue switches.

```
interface GigabitEthernet0/1
  spanning-tree portfast
  spanning-tree bpduguard enable

! Enable globally
spanning-tree portfast bpduguard default
```

### Root Guard

Prevents a port from becoming a Root Port, protecting the elected Root Bridge.

```
interface GigabitEthernet0/24
  spanning-tree guard root
```

### Loop Guard

Protects against unidirectional link failures by moving the port to loop-inconsistent state instead of Forwarding if BPDUs stop.

```
interface GigabitEthernet0/24
  spanning-tree guard loop
! or globally:
spanning-tree loopguard default
```

---

## Verification Commands

```
! Show STP status for a VLAN
show spanning-tree vlan 1

! Show STP summary
show spanning-tree summary

! Show STP on a specific interface
show spanning-tree interface GigabitEthernet0/1

! Check for err-disabled ports
show interfaces status err-disabled
```

---

## Key Takeaways

- STP prevents Layer 2 loops by blocking redundant ports
- **RSTP (802.1w)** is the modern version with sub-second convergence
- Always **manually set** the Root Bridge — don't rely on default priorities
- Use **PortFast + BPDU Guard** on all access ports
- Use **Root Guard** on ports that should never become Root Ports

---

## Further Reading

- [IEEE 802.1D — STP](https://standards.ieee.org/standard/802_1D-2004.html)
- [IEEE 802.1w — RSTP](https://standards.ieee.org/standard/802_1w-2001.html)
- [Cisco STP Guide](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/5234-5.html)
