import ipaddress
import socket

def lookup_domain(hostname):
    hostname = hostname.strip()
    if not hostname or any(c.isspace() for c in hostname):
        raise ValueError("Enter a hostname without spaces.")
    try:
        ip = ipaddress.ip_address(hostname)
        return {"hostname": hostname, "ip_addresses": [str(ip)], "canonical_name": ""}
    except ValueError:
        pass
    try:
        canonical, aliases, ipv4 = socket.gethostbyname_ex(hostname)
        addresses = set(ipv4)
        for item in socket.getaddrinfo(hostname, None, socket.AF_UNSPEC, socket.SOCK_STREAM):
            addresses.add(item[4][0])
        return {"hostname": hostname, "ip_addresses": sorted(addresses),
                "canonical_name": canonical}
    except socket.gaierror as exc:
        raise RuntimeError(f"DNS lookup failed: {exc}")
