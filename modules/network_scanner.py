import ipaddress
import socket
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

MAX_ADDRESSES = 256

def _arp_entries():
    entries = {}
    try:
        with open("/proc/net/arp", encoding="utf-8") as handle:
            next(handle, None)
            for line in handle:
                fields = line.split()
                if len(fields) >= 4 and fields[3] != "00:00:00:00:00:00":
                    entries[fields[0]] = fields[3]
    except OSError:
        pass
    return entries

def _probe(ip):
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", ip],
            capture_output=True, text=True, timeout=3, check=False
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    try:
        hostname = socket.gethostbyaddr(ip)[0]
    except (socket.herror, socket.gaierror, OSError):
        hostname = ""
    return {"ip": ip, "hostname": hostname, "mac_address": ""}

def scan_network(cidr):
    try:
        network = ipaddress.ip_network(cidr, strict=False)
    except ValueError:
        raise ValueError("Invalid CIDR network.")
    if network.version != 4:
        raise ValueError("Local discovery currently supports IPv4 only.")
    if not network.is_private:
        raise ValueError("Only private IPv4 networks are accepted.")
    if network.num_addresses > MAX_ADDRESSES:
        raise ValueError("Network is too large. Maximum supported size is 256 addresses (/24).")
    results = []
    with ThreadPoolExecutor(max_workers=24) as pool:
        futures = [pool.submit(_probe, str(host)) for host in network.hosts()]
        for future in as_completed(futures):
            item = future.result()
            if item:
                results.append(item)
    arp = _arp_entries()
    for item in results:
        item["mac_address"] = arp.get(item["ip"], "")
    return sorted(results, key=lambda x: ipaddress.ip_address(x["ip"]))
