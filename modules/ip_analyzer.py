import ipaddress

def analyze_ip(address):
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        raise ValueError("Invalid IPv4 or IPv6 address.")
    if ip.is_global:
        kind = "Public / globally reachable"
    elif ip.is_private:
        kind = "Private"
    elif ip.is_loopback:
        kind = "Loopback"
    elif ip.is_link_local:
        kind = "Link-local"
    elif ip.is_multicast:
        kind = "Multicast"
    elif ip.is_unspecified:
        kind = "Unspecified"
    elif ip.is_reserved:
        kind = "Reserved"
    else:
        kind = "Special-purpose / non-global"
    return {
        "address": str(ip), "version": ip.version, "address_type": kind,
        "is_global": ip.is_global, "is_private": ip.is_private,
        "is_loopback": ip.is_loopback, "is_link_local": ip.is_link_local,
        "is_multicast": ip.is_multicast, "is_reserved": ip.is_reserved,
        "is_unspecified": ip.is_unspecified,
    }

def analyze_network(value):
    try:
        net = ipaddress.ip_network(value, strict=False)
    except ValueError:
        raise ValueError("Invalid CIDR network, e.g. 192.168.1.0/24.")
    total = net.num_addresses
    if net.version == 4:
        usable = 1 if net.prefixlen == 32 else 2 if net.prefixlen == 31 else max(total - 2, 0)
        broadcast = str(net.broadcast_address)
    else:
        usable = total
        broadcast = "Not applicable (IPv6)"
    return {
        "network": str(net), "version": net.version, "netmask": str(net.netmask),
        "prefix_length": net.prefixlen, "network_address": str(net.network_address),
        "broadcast_address": broadcast, "total_addresses": total,
        "usable_hosts": usable,
    }
