# VPN — Virtual Private Networks

## Overview

A **VPN (Virtual Private Network)** creates a secure, encrypted tunnel over a public or untrusted network, allowing private data to travel safely. VPNs are used for:

- Connecting remote workers to corporate networks
- Connecting branch offices (site-to-site)
- Securing public Wi-Fi connections
- Bypassing geo-restrictions

---

## VPN Types

| Type | Use Case | Protocols |
|------|---------|-----------|
| **IPSec VPN** | Site-to-site, remote access | IKE, ESP, AH |
| **SSL/TLS VPN** | Remote access via browser or client | TLS |
| **MPLS VPN** | Service provider networks | MPLS, BGP |
| **WireGuard** | Modern lightweight VPN | WireGuard protocol |
| **OpenVPN** | Open-source remote access | TLS + custom |

---

## IPSec VPN

**IPSec (Internet Protocol Security)** is a suite of protocols that provides:
- **Authentication** — verifies peer identity
- **Integrity** — ensures data is not tampered with
- **Confidentiality** — encrypts data

### IPSec Components

| Component | Role |
|-----------|------|
| **IKE (Internet Key Exchange)** | Negotiates security parameters and establishes SAs |
| **ESP (Encapsulating Security Payload)** | Provides encryption + authentication + integrity |
| **AH (Authentication Header)** | Provides authentication + integrity (no encryption) |
| **SA (Security Association)** | Unidirectional agreement on algorithms/keys |

### IPSec Modes

| Mode | What is Encrypted | Use Case |
|------|------------------|---------|
| **Transport** | Payload only (IP header visible) | Host-to-host |
| **Tunnel** | Entire original IP packet (new IP header added) | Site-to-site |

```
Transport Mode:
[Original IP Header] [ESP Header] [Payload] [ESP Trailer]

Tunnel Mode:
[New IP Header] [ESP Header] [Original IP Header] [Payload] [ESP Trailer]
```

---

## IKE Phases

IPSec uses a two-phase negotiation:

### Phase 1 — ISAKMP SA (Management Channel)

Establishes an authenticated, encrypted channel for Phase 2 negotiation.

| Parameter | Common Options |
|-----------|---------------|
| Encryption | AES-256, AES-128 |
| Hashing | SHA-256, SHA-384 |
| DH Group | Group 14 (2048-bit), Group 19 (ECDH 256-bit) |
| Authentication | Pre-shared key (PSK) or RSA certificates |
| Lifetime | 86400 seconds (24h) |

### Phase 2 — IPSec SA (Data Channel)

Negotiates the actual data encryption parameters.

| Parameter | Common Options |
|-----------|---------------|
| Protocol | ESP (preferred) |
| Encryption | AES-256-GCM |
| Hashing | SHA-256 |
| Lifetime | 3600 seconds (1h) |
| PFS | Group 14 (Perfect Forward Secrecy) |

---

## Cisco IOS IPSec Site-to-Site VPN

### Topology

```
Site A: 192.168.1.0/24          Site B: 192.168.2.0/24
Router A: 203.0.113.1 ══ IPSec Tunnel ══ 203.0.113.2 :Router B
```

### Configuration on Router A

```
! Step 1: IKE Phase 1 Policy
crypto isakmp policy 10
  encryption aes 256
  hash sha256
  authentication pre-share
  group 14
  lifetime 86400

! Step 2: Pre-shared key
crypto isakmp key MySecretKey address 203.0.113.2

! Step 3: IPSec Transform Set (Phase 2)
crypto ipsec transform-set MYSET esp-aes 256 esp-sha256-hmac
  mode tunnel

! Step 4: Crypto ACL — define interesting traffic
ip access-list extended VPN_TRAFFIC
  permit ip 192.168.1.0 0.0.0.255 192.168.2.0 0.0.0.255

! Step 5: Crypto Map
crypto map MYMAP 10 ipsec-isakmp
  set peer 203.0.113.2
  set transform-set MYSET
  set pfs group14
  match address VPN_TRAFFIC

! Step 6: Apply to outside interface
interface GigabitEthernet0/1
  crypto map MYMAP
```

---

## SSL/TLS VPN

**SSL VPNs** use TLS (formerly SSL) for secure remote access. Two types:

| Type | Description |
|------|-------------|
| **Clientless** | Access via web browser; only web-based resources |
| **Full Tunnel (AnyConnect)** | Dedicated client; full network access |

### Advantages over IPSec

- Works through NAT and firewalls (port 443)
- No client configuration needed (clientless)
- Per-application access control
- Easier to deploy at scale

---

## WireGuard

**WireGuard** is a modern, high-performance VPN protocol designed for simplicity:

```bash
# Install WireGuard (Ubuntu)
sudo apt install wireguard

# Generate key pair
wg genkey | tee privatekey | wg pubkey > publickey

# Server configuration (/etc/wireguard/wg0.conf)
[Interface]
Address = 10.0.0.1/24
ListenPort = 51820
PrivateKey = <server_private_key>

[Peer]
PublicKey = <client_public_key>
AllowedIPs = 10.0.0.2/32

# Start WireGuard
sudo wg-quick up wg0
sudo systemctl enable wg-quick@wg0
```

---

## VPN Split Tunnelling

| Mode | Traffic Routing | Use Case |
|------|----------------|---------|
| **Full Tunnel** | All traffic through VPN | Maximum security |
| **Split Tunnel** | Only corporate traffic through VPN; internet direct | Better performance |

```
Split tunnel (client config):
  VPN routes: 192.168.0.0/16, 10.0.0.0/8
  Internet: direct (does not go through VPN)
```

---

## Verification Commands (Cisco IOS)

```
! Show IKE Phase 1 SAs
show crypto isakmp sa

! Show IPSec Phase 2 SAs
show crypto ipsec sa

! Show crypto map
show crypto map

! Show VPN session statistics
show crypto session

! Debug IKE negotiation
debug crypto isakmp
debug crypto ipsec
```

---

## Key Takeaways

- **IPSec** is industry-standard for site-to-site VPNs; uses IKE for key negotiation
- **SSL/TLS VPN** is preferred for remote access (no client config, works on port 443)
- Use **ESP in tunnel mode** for site-to-site IPSec
- Enable **PFS (Perfect Forward Secrecy)** for stronger security
- **WireGuard** is the modern, fast, simple VPN protocol for new deployments
- Always use strong algorithms: AES-256, SHA-256, DH Group 14+

---

## Further Reading

- [RFC 4301 — IPSec Architecture](https://tools.ietf.org/html/rfc4301)
- [RFC 7296 — IKEv2](https://tools.ietf.org/html/rfc7296)
- [WireGuard Whitepaper](https://www.wireguard.com/papers/wireguard.pdf)
