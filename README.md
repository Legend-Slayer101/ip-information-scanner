# IP Information & Network Scanner

A beginner-friendly Python CLI project for IP analysis, DNS resolution, ping-based connectivity checks, authorized private IPv4 network discovery and report generation.

## Features

- **IP analysis:** IPv4/IPv6 validation, address classification and CIDR subnet calculations.
- **DNS lookup:** Resolve hostnames to IPv4/IPv6 addresses.
- **Connectivity:** Ping an individual IP address or hostname and display response time when available.
- **Local discovery:** Find ping-responsive hosts on private IPv4 networks, with reverse DNS and best-effort MAC lookup from the Linux ARP cache.
- **Reports:** Export results as TXT, CSV or JSON.

## Requirements

- Kali Linux or another Linux distribution
- Python 3.8+
- `ping` utility (`iputils-ping`)
- No third-party Python packages

Install ping if required:

```bash
sudo apt update
sudo apt install iputils-ping
```

## Run

```bash
git clone https://github.com/legend-slayer101/ip-information-network-scanner.git
cd ip-information-network-scanner
python3 main.py
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Find your own subnet

Use these commands on Kali:

```bash
ip -4 addr
ip route
```

Enter the private LAN CIDR that actually belongs to your network. Do not blindly copy the example.

## Safety and limitations

- Network discovery accepts private IPv4 ranges only and refuses ranges larger than 256 addresses.
- The program asks for an authorization confirmation before discovery.
- Discovery uses ICMP echo requests, not port scanning. Devices that block ping may not appear.
- MAC lookup is best-effort and depends on the local Linux ARP cache.
- IPv6 subnet analysis is supported, but active IPv6 network discovery is not implemented.
- Public/global classification does not prove ownership, location or reachability.
- DNS lookup requires working network connectivity.
- Use the scanner only on systems and networks you own or have explicit permission to assess.

## Project structure

```text
ip-information-network-scanner/
├── main.py
├── modules/
│   ├── ip_analyzer.py
│   ├── dns_lookup.py
│   ├── connectivity.py
│   ├── network_scanner.py
│   └── report_generator.py
├── tests/
├── reports/
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## License

sumit bhardia
