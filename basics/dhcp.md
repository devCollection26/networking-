# DHCP — Dynamic Host Configuration Protocol

## Overview

**DHCP** automatically assigns IP configuration to network devices, eliminating the need to manually configure each host. It is defined in **RFC 2131** and uses **UDP ports 67 (server) and 68 (client)**.

Without DHCP, every device would need a manually configured:
- IP address
- Subnet mask
- Default gateway
- DNS server

---

## DHCP DORA Process

The IP assignment follows a four-step process called **DORA**:

```
Client                                           DHCP Server
  │                                                   │
  │──── DISCOVER (broadcast) ────────────────────────▶│  "I need an IP address"
  │                                                   │
  │◀─── OFFER (broadcast/unicast) ────────────────────│  "I offer you 192.168.1.10"
  │                                                   │
  │──── REQUEST (broadcast) ─────────────────────────▶│  "I'd like 192.168.1.10"
  │                                                   │
  │◀─── ACK (broadcast/unicast) ──────────────────────│  "It's yours for 86400s"
  │                                                   │
```

| Step | Message | Direction | Description |
|------|---------|-----------|-------------|
| **D**iscover | DHCPDISCOVER | Client → Broadcast | Client broadcasts to find DHCP servers |
| **O**ffer | DHCPOFFER | Server → Client | Server offers an available IP |
| **R**equest | DHCPREQUEST | Client → Broadcast | Client formally requests the offered IP |
| **A**ck | DHCPACK | Server → Client | Server confirms the assignment |

---

## DHCP Lease

An assigned IP is called a **lease** and includes a **lease time** (TTL). The client must **renew** the lease before it expires.

### Lease Renewal Timeline

```
0%        50%       87.5%      100%
│─────────────────────────────────│
│ Lease Active                    │
           ▲                      │
           │ T1: renew (unicast to │
           │ same server)         │
                     ▲            │
                     │ T2: rebind │
                     │ (broadcast)│
                                  ▲
                                  │ Lease expires
```

- At **50%** of lease time → client sends unicast DHCPREQUEST to renew
- At **87.5%** → client broadcasts to any server (rebind)
- At **100%** → lease expires; client must start DORA again

---

## DHCP Options

Beyond the IP address, DHCP can provide many options (RFC 2132):

| Option Code | Name | Description |
|------------|------|-------------|
| 1 | Subnet Mask | e.g., 255.255.255.0 |
| 3 | Default Gateway | Router address |
| 6 | DNS Servers | Up to 3 servers |
| 15 | Domain Name | e.g., example.local |
| 51 | Lease Time | Seconds |
| 66 | TFTP Server | For PXE boot |
| 67 | Bootfile Name | For PXE boot |
| 119 | Domain Search List | DNS search suffixes |

---

## DHCP Relay Agent

In large networks, each subnet cannot have its own DHCP server. A **DHCP relay agent** (usually the router/default gateway) forwards DHCP broadcasts across subnets to a centralised server.

```
[Client]──────[Router (relay)]──────[DHCP Server]
192.168.2.0/24   192.168.2.1           10.0.0.1
                 Forwards DHCP
                 broadcasts to
                 10.0.0.1
```

Cisco IOS configuration:
```
interface GigabitEthernet0/1
  ip helper-address 10.0.0.1
```

---

## Static vs Dynamic Assignments

| Type | Description | Use Case |
|------|-------------|---------|
| **Dynamic** | IP assigned from a pool; may change | End-user devices |
| **Static** | IP manually configured on the device | Servers, printers |
| **DHCP Reservation** | DHCP assigns a fixed IP based on MAC address | Servers without manual config |

### DHCP Reservation (based on MAC)

```
DHCP Server Config:
  host webserver {
    hardware ethernet aa:bb:cc:dd:ee:ff;
    fixed-address 192.168.1.100;
  }
```

---

## DHCP Snooping

**DHCP Snooping** is a Layer 2 security feature on switches that prevents **rogue DHCP servers** from assigning incorrect IP addresses.

```
Switch ports are classified as:
  ┌─────────────────────────────────┐
  │ Trusted Port — connects to      │  ← Only trusted ports can send DHCP Offers
  │ legitimate DHCP server/uplinks  │
  └─────────────────────────────────┘
  ┌─────────────────────────────────┐
  │ Untrusted Port — connects to    │  ← DHCP Offers dropped; DISCOVER only
  │ end hosts                       │
  └─────────────────────────────────┘
```

Cisco IOS:
```
ip dhcp snooping
ip dhcp snooping vlan 10,20
!
interface GigabitEthernet0/1
  ip dhcp snooping trust        ! Uplink to DHCP server
```

---

## DHCPv6

For IPv6 networks, two methods exist:

| Method | Description |
|--------|-------------|
| **SLAAC** | Stateless Address Auto-Configuration — device self-generates IPv6 address using Router Advertisement |
| **Stateful DHCPv6** | Like DHCPv4 — server assigns full address and options |
| **Stateless DHCPv6** | Device uses SLAAC for address but gets DNS/other options from DHCPv6 |

---

## Useful Commands

```bash
# Linux — request a new DHCP lease
dhclient -v eth0

# Linux — release DHCP lease
dhclient -r eth0

# Show DHCP lease info (Linux)
cat /var/lib/dhcp/dhclient.leases

# Windows — renew IP
ipconfig /release
ipconfig /renew

# Cisco IOS — configure DHCP server
ip dhcp pool OFFICE
  network 192.168.1.0 255.255.255.0
  default-router 192.168.1.1
  dns-server 8.8.8.8 8.8.4.4
  lease 1

ip dhcp excluded-address 192.168.1.1 192.168.1.10

# Cisco IOS — verify DHCP bindings
show ip dhcp binding
show ip dhcp pool
```

---

## Key Takeaways

- DHCP uses the **DORA** process (Discover, Offer, Request, Acknowledge)
- Leases are **temporary**; clients must renew before expiry
- **DHCP relay** allows a single server to serve multiple subnets
- **DHCP Snooping** protects against rogue DHCP servers

---

## Further Reading

- [RFC 2131 — DHCP](https://tools.ietf.org/html/rfc2131)
- [RFC 2132 — DHCP Options](https://tools.ietf.org/html/rfc2132)
- [RFC 3315 — DHCPv6](https://tools.ietf.org/html/rfc3315)
