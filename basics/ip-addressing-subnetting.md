# IP Addressing & Subnetting

## IPv4 Addressing

An **IPv4 address** is a 32-bit number, written as four decimal octets separated by dots.

```
192   .  168  .   1   .  10
11000000.10101000.00000001.00001010
```

Each octet is 8 bits, ranging from **0–255**.

---

## Address Classes (Classful — Legacy)

| Class | First Octet Range | Default Subnet Mask | Usage |
|-------|------------------|---------------------|-------|
| A | 1–126 | 255.0.0.0 (/8) | Large networks |
| B | 128–191 | 255.255.0.0 (/16) | Medium networks |
| C | 192–223 | 255.255.255.0 (/24) | Small networks |
| D | 224–239 | N/A | Multicast |
| E | 240–255 | N/A | Reserved/Experimental |

> **Note:** Classful addressing is obsolete. Modern networks use **CIDR** (Classless Inter-Domain Routing).

---

## Private vs Public IP Addresses

| Range | CIDR | Class | Usage |
|-------|------|-------|-------|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | A | Private |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | B | Private |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | C | Private |
| 127.0.0.0 – 127.255.255.255 | 127.0.0.0/8 | — | Loopback |
| 169.254.0.0 – 169.254.255.255 | 169.254.0.0/16 | — | APIPA (link-local) |

Everything else is **public** and routable on the internet.

---

## CIDR Notation

CIDR (Classless Inter-Domain Routing) expresses networks as `IP/prefix-length`:

```
192.168.1.0/24
```

The `/24` means the first 24 bits are the **network portion** and the remaining 8 bits are the **host portion**.

### CIDR Cheat Sheet

| CIDR | Subnet Mask | Hosts per Subnet |
|------|-------------|-----------------|
| /8 | 255.0.0.0 | 16,777,214 |
| /16 | 255.255.0.0 | 65,534 |
| /24 | 255.255.255.0 | 254 |
| /25 | 255.255.255.128 | 126 |
| /26 | 255.255.255.192 | 62 |
| /27 | 255.255.255.224 | 30 |
| /28 | 255.255.255.240 | 14 |
| /29 | 255.255.255.248 | 6 |
| /30 | 255.255.255.252 | 2 |
| /31 | 255.255.255.254 | 2 (point-to-point) |
| /32 | 255.255.255.255 | 1 (host route) |

> **Formula:** Usable hosts = 2^(32 - prefix) - 2 (subtract network and broadcast addresses)

---

## Subnetting

Subnetting divides a larger network into smaller sub-networks, improving efficiency and security.

### Example: Subnet 192.168.1.0/24 into 4 equal subnets

We need 4 subnets → borrow **2 bits** from the host portion (2² = 4)

New prefix: /24 + 2 = **/26**

| Subnet | Network Address | Usable Range | Broadcast |
|--------|----------------|--------------|-----------|
| 1 | 192.168.1.0 | 192.168.1.1 – 192.168.1.62 | 192.168.1.63 |
| 2 | 192.168.1.64 | 192.168.1.65 – 192.168.1.126 | 192.168.1.127 |
| 3 | 192.168.1.128 | 192.168.1.129 – 192.168.1.190 | 192.168.1.191 |
| 4 | 192.168.1.192 | 192.168.1.193 – 192.168.1.254 | 192.168.1.255 |

### Step-by-Step Subnetting Process

1. Determine the number of subnets needed → find bits to borrow (2^n ≥ subnets)
2. Add borrowed bits to prefix length → new prefix
3. Calculate block size: 256 - subnet mask octet = **block size**
4. List subnets by incrementing the relevant octet by the block size
5. Network address = first address; Broadcast = last address; Hosts = everything in between

---

## VLSM (Variable Length Subnet Masking)

VLSM allows using different subnet sizes within the same address space, allocating exactly what each segment needs.

### Example

Given `10.0.0.0/24`, allocate for:
- Sales (50 hosts) → needs /26 (62 hosts)
- Engineering (20 hosts) → needs /27 (30 hosts)
- Management (10 hosts) → needs /28 (14 hosts)
- Link A (2 hosts) → needs /30 (2 hosts)

| Department | Network | Prefix |
|------------|---------|--------|
| Sales | 10.0.0.0 | /26 |
| Engineering | 10.0.0.64 | /27 |
| Management | 10.0.0.96 | /28 |
| Link A | 10.0.0.112 | /30 |

---

## IPv6

IPv6 uses **128-bit** addresses, written as 8 groups of 4 hexadecimal digits separated by colons:

```
2001:0db8:85a3:0000:0000:8a2e:0370:7334
```

### Simplification Rules

1. Remove leading zeros in each group: `0db8` → `db8`
2. Replace one or more consecutive all-zero groups with `::` (only once)

```
2001:db8:85a3::8a2e:370:7334
```

### IPv6 Address Types

| Type | Example | Description |
|------|---------|-------------|
| Global Unicast | 2000::/3 | Public, routable (equivalent to IPv4 public) |
| Link-Local | fe80::/10 | Local segment only, not routed |
| Loopback | ::1/128 | Equivalent to 127.0.0.1 |
| Multicast | ff00::/8 | One-to-many |
| Unique Local | fc00::/7 | Private use (equivalent to RFC1918) |

---

## Useful Commands

```bash
# Show IP configuration
ip addr show              # Linux
ipconfig /all             # Windows

# Test connectivity
ping 8.8.8.8
ping6 2001:4860:4860::8888

# Trace the route
traceroute 8.8.8.8        # Linux
tracert 8.8.8.8           # Windows

# Show routing table
ip route show             # Linux
route print               # Windows
netstat -rn               # Linux/macOS
```

---

## Key Takeaways

- IPv4 addresses are 32-bit; IPv6 are 128-bit
- Subnetting splits a network into smaller pieces to improve efficiency and security
- CIDR notation (`/prefix`) replaces the old classful system
- Always account for **network address** and **broadcast address** when counting usable hosts
- Use the subnet calculator script: `python tools/scripts/subnet_calculator.py 192.168.1.0/24`

---

## Further Reading

- [RFC 1918 — Private Address Space](https://tools.ietf.org/html/rfc1918)
- [RFC 4632 — CIDR](https://tools.ietf.org/html/rfc4632)
- [RFC 4291 — IPv6 Addressing Architecture](https://tools.ietf.org/html/rfc4291)
