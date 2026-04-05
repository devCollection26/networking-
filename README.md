# 🌐 Networking Concepts & Projects

> A structured learning repository covering networking concepts and hands-on projects from **beginner** to **advanced** level.

---

## 📖 About

This repository is a comprehensive guide to computer networking. Whether you are just starting out or looking to deepen your expertise, this repo walks you through core concepts, protocols, and real-world projects using tools like GNS3, Cisco Packet Tracer, and Python.

---

## 📚 Table of Contents

| Level | Topics |
|-------|--------|
| 🟢 [Basics](#-basics) | OSI Model, TCP/IP, IP Addressing, Subnetting, DNS, DHCP |
| 🟡 [Intermediate](#-intermediate) | VLANs, STP, OSPF, NAT/PAT, ACLs |
| 🔴 [Advanced](#-advanced) | BGP, MPLS, VPN, Network Security, QoS |
| 🛠 [Projects](#-projects) | Step-by-step lab guides |
| 🐍 [Tools & Scripts](#-tools--scripts) | Python networking utilities |

---

## 🟢 Basics

Start here if you are new to networking.

| Topic | Description |
|-------|-------------|
| [OSI Model](basics/osi-model.md) | 7-layer reference model explaining how data travels across a network |
| [TCP/IP Model](basics/tcp-ip-model.md) | The practical 4-layer model used by the internet |
| [IP Addressing & Subnetting](basics/ip-addressing-subnetting.md) | IPv4/IPv6 addresses, CIDR notation, and subnet calculations |
| [DNS](basics/dns.md) | How domain names are resolved to IP addresses |
| [DHCP](basics/dhcp.md) | Dynamic Host Configuration Protocol — automatic IP assignment |

---

## 🟡 Intermediate

Once you are comfortable with the basics, explore these topics.

| Topic | Description |
|-------|-------------|
| [VLANs & Trunking](intermediate/vlans-trunking.md) | Segmenting networks with Virtual LANs and 802.1Q trunks |
| [Spanning Tree Protocol](intermediate/stp.md) | Loop prevention in Layer 2 switched networks |
| [OSPF](intermediate/ospf.md) | Open Shortest Path First — link-state routing protocol |
| [NAT & PAT](intermediate/nat-pat.md) | Network Address Translation for IPv4 conservation |
| [Access Control Lists](intermediate/acls.md) | Filtering traffic with standard and extended ACLs |

---

## 🔴 Advanced

Deep-dive topics for experienced network engineers.

| Topic | Description |
|-------|-------------|
| [BGP](advanced/bgp.md) | Border Gateway Protocol — the routing protocol of the internet |
| [MPLS](advanced/mpls.md) | Multi-Protocol Label Switching for high-speed forwarding |
| [VPN](advanced/vpn.md) | IPSec and SSL/TLS Virtual Private Networks |
| [Network Security](advanced/network-security.md) | Firewalls, IDS/IPS, hardening techniques |
| [QoS](advanced/qos.md) | Quality of Service for prioritising network traffic |

---

## 🛠 Projects

Hands-on lab projects to apply your knowledge.

| Project | Level | Description |
|---------|-------|-------------|
| [Basic LAN Setup](projects/01-basic-lan-setup.md) | 🟢 Beginner | Build a small local area network from scratch |
| [Inter-VLAN Routing](projects/02-inter-vlan-routing.md) | 🟡 Intermediate | Route traffic between VLANs using a Layer 3 switch or router-on-a-stick |
| [OSPF Multi-Area Network](projects/03-ospf-multi-area.md) | 🟡 Intermediate | Design and configure a multi-area OSPF topology |
| [BGP Peering Lab](projects/04-bgp-peering.md) | 🔴 Advanced | Establish eBGP and iBGP sessions between autonomous systems |

---

## 🐍 Tools & Scripts

Python utilities to automate and explore networking tasks.

| Script | Description |
|--------|-------------|
| [subnet_calculator.py](tools/scripts/subnet_calculator.py) | Calculate network address, broadcast, and host range for any CIDR block |
| [ping_sweep.py](tools/scripts/ping_sweep.py) | Sweep a subnet and discover live hosts |
| [port_scanner.py](tools/scripts/port_scanner.py) | Scan TCP ports on a target host |

---

## 🚀 Getting Started

### Prerequisites

- [GNS3](https://www.gns3.com/) or [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer) for lab simulations
- Python 3.8+ for running the scripts
- Basic understanding of the command line

### Running Python Scripts

```bash
# Clone the repository
git clone https://github.com/devCollection26/networking-.git
cd networking-

# Run the subnet calculator
python tools/scripts/subnet_calculator.py 192.168.1.0/24

# Run a ping sweep
python tools/scripts/ping_sweep.py 192.168.1.0/24

# Run the port scanner
python tools/scripts/port_scanner.py 192.168.1.1
```

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
