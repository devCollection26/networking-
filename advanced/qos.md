# QoS — Quality of Service

## Overview

**QoS (Quality of Service)** is a set of mechanisms to manage and prioritise network traffic, ensuring that critical applications (voice, video) receive the bandwidth, low latency, and low jitter they require.

Without QoS, all traffic is treated equally — a large file download could degrade a VoIP call on the same link.

---

## Why QoS?

| Application | Bandwidth | Latency | Jitter | Loss Tolerance |
|-------------|-----------|---------|--------|----------------|
| **VoIP** | Low (64–100 Kbps) | < 150ms | < 30ms | < 1% |
| **Video Conference** | Medium–High | < 150ms | < 30ms | < 0.1% |
| **Video Streaming** | High | Tolerant | Tolerant | Tolerant |
| **File Transfer** | Best-effort | Tolerant | Tolerant | Very tolerant |
| **Email** | Low | Tolerant | Tolerant | Very tolerant |

---

## QoS Model

### Best-Effort (No QoS)

All packets treated equally. No guarantees.

### IntServ (Integrated Services)

Per-flow reservations using **RSVP**. Scales poorly for large networks.

### DiffServ (Differentiated Services)

Traffic is classified into classes and marked. Routers apply per-class treatment. **Most common** enterprise model.

---

## DSCP Markings

**DSCP (Differentiated Services Code Point)** is a 6-bit field in the IP header's TOS byte used to mark packets.

```
IP Header:
┌──────────────────────────────────────────┐
│ ... │ DSCP (6-bit) │ ECN (2-bit) │ ... │
└──────────────────────────────────────────┘
```

### Per-Hop Behaviours (PHB)

| Class | DSCP Value | Decimal | Use Case |
|-------|------------|---------|---------|
| **EF** (Expedited Forwarding) | 101110 | 46 | VoIP, real-time |
| **CS7** | 111000 | 56 | Routing protocols |
| **CS6** | 110000 | 48 | Network control |
| **AF41** | 100010 | 34 | Interactive video |
| **AF31** | 011010 | 26 | Streaming video |
| **AF21** | 010010 | 18 | Transactional data |
| **AF11** | 001010 | 10 | Bulk data |
| **CS0/BE** | 000000 | 0 | Best effort (default) |

### Layer 2 Marking — 802.1p (CoS)

3-bit **Class of Service (CoS)** field in the 802.1Q VLAN tag:

| CoS Value | Traffic Type |
|-----------|-------------|
| 7 | Network control |
| 5 | Voice |
| 4 | Video conferencing |
| 3 | Call signalling |
| 2 | High-priority data |
| 1 | Medium-priority data |
| 0 | Best effort |

---

## QoS Mechanisms

### 1. Classification & Marking

Identify traffic and mark it close to the source.

```
! Cisco IOS — class-map for voice traffic
class-map match-any VOICE
  match protocol rtp                    ! RTP (real-time transport)
  match dscp ef                         ! already marked EF

class-map match-any CALL_SIGNALLING
  match protocol sip
  match protocol h323

class-map match-any VIDEO
  match dscp af41
```

### 2. Queuing

Multiple queues with different scheduling priorities.

```
! Policy-map with LLQ (Low Latency Queuing) for voice
policy-map WAN_QOS
  class VOICE
    priority 1000         ! Strict priority queue (LLQ), 1 Mbps guaranteed
  class VIDEO
    bandwidth 2000        ! Guaranteed 2 Mbps (CBWFQ)
  class class-default
    fair-queue            ! WFQ for everything else
```

| Queuing Method | Description |
|----------------|-------------|
| **FIFO** | First In, First Out; no prioritisation |
| **PQ** (Priority Queuing) | 4 queues; strict priority |
| **WFQ** (Weighted Fair Queuing) | Automatic fair sharing weighted by IP precedence |
| **CBWFQ** (Class-Based WFQ) | WFQ per class; guaranteed bandwidth per class |
| **LLQ** | CBWFQ + strict priority queue for voice |

### 3. Shaping and Policing

| Mechanism | Action on Excess | Burstable | Use Case |
|-----------|-----------------|-----------|---------|
| **Policing** | Drop or re-mark | Yes (CBS) | Enforce SLA inbound |
| **Shaping** | Delay (buffer) | Yes | Match egress to contracted rate |

```
! Traffic shaping — smooth output to 1 Mbps
policy-map SHAPE_1M
  class class-default
    shape average 1000000    ! 1 Mbps

! Traffic policing — drop if over 5 Mbps
policy-map POLICE_5M
  class class-default
    police rate 5000000 bps burst 1000000 byte
      conform-action transmit
      exceed-action drop
```

### 4. Congestion Avoidance — WRED

**WRED (Weighted Random Early Detection)** proactively drops packets before queues fill completely, preventing TCP synchronisation (global synchronisation).

```
policy-map WAN_QOS
  class BULK_DATA
    bandwidth 500
    random-detect dscp-based
```

---

## QoS Configuration Example (End-to-End)

```
! Step 1: Classify and mark at access layer (trust boundary)
class-map match-any VOICE
  match protocol rtp
class-map match-any SIGNALLING
  match protocol sip

policy-map MARK_AND_QUEUE
  class VOICE
    set dscp ef
    priority percent 20
  class SIGNALLING
    set dscp cs3
    bandwidth percent 5
  class class-default
    fair-queue

! Step 2: Apply to interface
interface GigabitEthernet0/1
  service-policy output MARK_AND_QUEUE

! Step 3: Trust DSCP markings from downstream device
interface GigabitEthernet0/0
  mls qos trust dscp     ! (Layer 3 switch)
```

---

## Verification Commands

```
! Show policy-map applied to interface
show policy-map interface GigabitEthernet0/1

! Show class-map definitions
show class-map

! Show queue statistics
show interfaces GigabitEthernet0/1 | include queue

! Show WRED statistics
show queueing random-detect
```

---

## Key Takeaways

- QoS is essential for **voice and video** — these are sensitive to latency and jitter
- Use **DiffServ** (DSCP markings) — it's the modern, scalable approach
- Mark traffic at the **trust boundary** (edge of your network)
- Use **LLQ** to give voice an absolute priority queue
- **Policing** drops excess traffic; **shaping** buffers it — choose based on direction
- Monitor queue drops with `show policy-map interface` to tune your config

---

## Further Reading

- [RFC 2474 — DiffServ Field](https://tools.ietf.org/html/rfc2474)
- [RFC 3246 — Expedited Forwarding PHB](https://tools.ietf.org/html/rfc3246)
- [Cisco QoS Design Guide](https://www.cisco.com/c/en/us/td/docs/solutions/Enterprise/WAN_and_MAN/QoS_SRND_40/QoSIntro_40.html)
