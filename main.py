from modules.ip_analyzer import analyze_ip, analyze_network
from modules.dns_lookup import lookup_domain
from modules.connectivity import check_connectivity
from modules.network_scanner import scan_network
from modules.report_generator import save_report

def show(title, data):
    print("\n" + "=" * 55 + "\n" + title + "\n" + "=" * 55)
    for key, value in data.items():
        print(f"{key.replace('_', ' ').title():<22}: {value}")

def main():
    while True:
        print("""
=======================================================
          IP INFORMATION & NETWORK SCANNER
                       Version 2.0
=======================================================
1. Analyze individual IP
2. Analyze network (CIDR)
3. DNS lookup
4. Check connectivity
5. Scan authorized private network
0. Exit
""")
        choice = input("Select option: ").strip()
        try:
            if choice == "1":
                result = analyze_ip(input("IP address: ").strip())
                show("IP ADDRESS REPORT", result)
                report = {"report_type": "IP analysis", "results": [result]}
            elif choice == "2":
                result = analyze_network(input("Network CIDR: ").strip())
                show("NETWORK REPORT", result)
                report = {"report_type": "Network analysis", "results": [result]}
            elif choice == "3":
                result = lookup_domain(input("Hostname: ").strip())
                show("DNS REPORT", result)
                report = {"report_type": "DNS lookup", "results": [result]}
            elif choice == "4":
                result = check_connectivity(input("IP or hostname: ").strip())
                show("CONNECTIVITY REPORT", result)
                report = {"report_type": "Connectivity", "results": [result]}
            elif choice == "5":
                cidr = input("Your private LAN CIDR: ").strip()
                print("Only scan networks you own or are authorized to assess.")
                if input("Type SCAN to confirm authorization: ").strip() != "SCAN":
                    print("Cancelled.")
                    continue
                results = scan_network(cidr)
                print(f"Responsive hosts found: {len(results)}")
                for host in results:
                    print(host)
                report = {"report_type": "Local network discovery", "results": results}
            elif choice == "0":
                print("Goodbye.")
                break
            else:
                print("Invalid option.")
                continue

            if input("Save results? (y/n): ").strip().lower() == "y":
                fmt = input("Format (txt/csv/json) [txt]: ").strip().lower() or "txt"
                print("Saved:", save_report(report, fmt))
        except (ValueError, RuntimeError, OSError) as exc:
            print("[ERROR]", exc)

if __name__ == "__main__":
    main()
