# DNS — Domain Name System

## Overview

The **Domain Name System (DNS)** is the internet's phone book. It translates human-readable domain names (e.g., `www.example.com`) into machine-readable IP addresses (e.g., `93.184.216.34`).

Without DNS, users would have to remember numerical IP addresses for every website.

---

## DNS Hierarchy

DNS is organised as an **inverted tree** hierarchy:

```
                        . (Root)
                        │
        ┌───────────────┼────────────────┐
       .com            .org             .net   ← Top-Level Domains (TLDs)
        │
   ┌────┴────┐
example   google             ← Second-Level Domains (SLDs)
   │
  www                        ← Subdomain / Hostname
```

---

## DNS Record Types

| Record | Purpose | Example |
|--------|---------|---------|
| **A** | Maps hostname → IPv4 address | `www.example.com → 93.184.216.34` |
| **AAAA** | Maps hostname → IPv6 address | `www.example.com → 2606:2800:220:1:248:1893:25c8:1946` |
| **CNAME** | Alias for another hostname | `blog.example.com → example.com` |
| **MX** | Mail exchange server | `example.com → mail.example.com` |
| **NS** | Authoritative name server | `example.com → ns1.example.com` |
| **PTR** | Reverse DNS (IP → hostname) | `93.184.216.34 → www.example.com` |
| **TXT** | Text data (SPF, DKIM, verification) | `"v=spf1 include:..."` |
| **SOA** | Start of Authority — zone metadata | Serial, refresh, retry, expire |
| **SRV** | Service location | `_http._tcp.example.com` |

---

## DNS Resolution Process

When you type `www.example.com` in your browser:

```
Browser                DNS Resolver         Root Server        TLD Server       Authoritative Server
  │                        │                    │                   │                   │
  │─── Query ─────────────▶│                    │                   │                   │
  │   www.example.com      │                    │                   │                   │
  │                        │─── Where is .com? ─▶│                  │                   │
  │                        │◀── ns1.verisign.com ─│                  │                   │
  │                        │─── Where is example.com? ──────────────▶│                  │
  │                        │◀── ns1.example.com ───────────────────────                 │
  │                        │─── What is www.example.com? ─────────────────────────────▶│
  │                        │◀── 93.184.216.34 ────────────────────────────────────────│
  │◀── 93.184.216.34 ──────│
```

1. Browser checks its **local cache**
2. Asks the **recursive resolver** (usually your ISP or 8.8.8.8)
3. Resolver checks its cache; if empty, queries the **root servers**
4. Root servers direct to the **TLD server** (e.g., `.com`)
5. TLD server directs to the **authoritative server** for the domain
6. Authoritative server returns the **final answer**

---

## DNS Caching and TTL

Each DNS record has a **TTL (Time to Live)** in seconds. Once cached, a record is reused until the TTL expires, reducing DNS query load.

```bash
# Check TTL for a record
dig www.example.com +noall +answer
# www.example.com.  3600  IN  A  93.184.216.34
#                   ^^^^ TTL in seconds
```

---

## Types of DNS Servers

| Type | Role |
|------|------|
| **Recursive Resolver** | Queries on behalf of the client; caches results |
| **Root Server** | Top of the hierarchy; 13 logical root server addresses (a–m.root-servers.net) |
| **TLD Server** | Knows authoritative servers for each TLD (`.com`, `.org`, etc.) |
| **Authoritative Server** | Has the definitive answer for a specific domain zone |

---

## Public DNS Resolvers

| Provider | IPv4 | IPv6 |
|----------|------|------|
| Google | 8.8.8.8 / 8.8.4.4 | 2001:4860:4860::8888 |
| Cloudflare | 1.1.1.1 / 1.0.0.1 | 2606:4700:4700::1111 |
| OpenDNS | 208.67.222.222 | 2620:119:35::35 |
| Quad9 | 9.9.9.9 | 2620:fe::fe |

---

## DNS Security

### Common Threats

| Threat | Description |
|--------|-------------|
| **DNS Spoofing / Cache Poisoning** | Attacker injects fake DNS responses into a resolver's cache |
| **DNS Hijacking** | DNS responses are modified to redirect users |
| **DDoS via DNS Amplification** | Small query generates large response; used to flood targets |
| **DNS Tunnelling** | Data exfiltrated via DNS queries |

### Mitigations

- **DNSSEC** — digitally signs DNS records to prevent tampering
- **DoH (DNS over HTTPS)** — encrypts DNS queries inside HTTPS
- **DoT (DNS over TLS)** — encrypts DNS queries using TLS on port 853
- **Split-horizon DNS** — internal vs external DNS views

---

## Useful Commands

```bash
# Lookup A record
nslookup www.example.com
dig www.example.com

# Lookup with specific DNS server
dig @8.8.8.8 www.example.com

# Reverse DNS lookup
dig -x 93.184.216.34

# Query specific record type
dig MX example.com
dig NS example.com
dig TXT example.com

# Trace full DNS resolution path
dig +trace www.example.com

# Flush DNS cache (Linux with systemd-resolved)
sudo systemd-resolve --flush-caches

# Flush DNS cache (Windows)
ipconfig /flushdns
```

---

## Key Takeaways

- DNS translates domain names to IP addresses
- The resolution process is hierarchical: Root → TLD → Authoritative
- TTL controls how long records are cached
- DNSSEC, DoH, and DoT improve DNS security and privacy

---

## Further Reading

- [RFC 1034 — Domain Concepts and Facilities](https://tools.ietf.org/html/rfc1034)
- [RFC 1035 — Domain Implementation and Specification](https://tools.ietf.org/html/rfc1035)
- [RFC 4033 — DNSSEC Introduction](https://tools.ietf.org/html/rfc4033)
