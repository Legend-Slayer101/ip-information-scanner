import ipaddress
import re
import subprocess
import time

def check_connectivity(target, timeout=2):
    target = target.strip()
    if not target or any(c.isspace() for c in target) or target.startswith("-"):
        raise ValueError("Enter a valid IP address or hostname.")
    try:
        ipaddress.ip_address(target)
    except ValueError:
        pass  # A hostname is also accepted; ping resolves it.
    start = time.perf_counter()
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", str(timeout), target],
            capture_output=True, text=True, timeout=timeout + 2, check=False
        )
    except FileNotFoundError:
        raise RuntimeError("ping command not found; install iputils-ping.")
    except subprocess.TimeoutExpired:
        return {"target": target, "reachable": False,
                "response_time_ms": None, "details": "Ping timed out."}
    elapsed = round((time.perf_counter() - start) * 1000, 2)
    output = result.stdout + result.stderr
    match = re.search(r"time[=<]([\d.]+)\s*ms", output)
    rtt = float(match.group(1)) if match else (elapsed if result.returncode == 0 else None)
    return {"target": target, "reachable": result.returncode == 0,
            "response_time_ms": rtt,
            "details": "Ping reply received." if result.returncode == 0
                       else "No ping reply; ICMP may be blocked."}
