import requests
import time
import sys

RESET = "\033[0m"
CYAN  = "\033[96m"
GREEN = "\033[92m"
RED   = "\033[91m"
GRAY  = "\033[90m"
WHITE = "\033[97m"

BANNER = f"""
{CYAN}╔════════════════════════════════════════════════╗
║                                                ║
║   ████████╗ ██╗   ██╗███╗   ██╗ ██████╗         ║
║   ╚══██╔══╝ ██║   ██║████╗  ██║██╔═══██╗        ║
║      ██║    ██║   ██║██╔██╗ ██║██║   ██║        ║
║      ██║    ██║   ██║██║╚██╗██║██║   ██║        ║
║      ██║    ╚██████╔╝██║ ╚████║╚██████╔╝        ║
║      ╚═╝     ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝         ║
║                                                ║
║        T.U.N.O.N.C  •  IP RECON TOOL             ║
║                                                ║
╚════════════════════════════════════════════════╝{RESET}
"""

def scan_animation():
    for i in range(3):
        sys.stdout.write(f"\r{GRAY}[•] Scanning target{'.' * (i+1)}{RESET}")
        sys.stdout.flush()
        time.sleep(0.4)
    print("\r", end="")

def header(title):
    print(f"\n{GRAY}╔{'═'*52}╗")
    print(f"║ {title.center(50)} ║")
    print(f"╠{'═'*52}╣{RESET}")

def field(label, value):
    print(f"{GRAY}║{RESET} {label:<18} : {WHITE}{value}{RESET}")

def footer():
    print(f"{GRAY}╚{'═'*52}╝{RESET}")

def estimate_device(data):
    if data.get("mobile"):
        return "Mobile Device"
    if data.get("hosting"):
        return "Server / Hosting"
    return "Residential / PC"

def lookup_ip(ip):
    scan_animation()

    try:
        r = requests.get(f"http://ip-api.com/json/{ip}?fields=66846719", timeout=5)
        data = r.json()
    except Exception as e:
        print(f"\n{RED}[!] Network Error:{RESET}", e)
        return

    if data.get("status") != "success":
        print(f"\n{RED}[✖] Lookup Failed{RESET}")
        print("Reason:", data.get("message", "Unknown"))
        return

    device_type = estimate_device(data)

    header("TARGET INTELLIGENCE")

    field("IP ADDRESS", ip)
    field("DEVICE TYPE", device_type)
    field("NETWORK / ASN", data.get("as"))
    field("ISP", data.get("isp"))
    field("ORGANIZATION", data.get("org"))
    field("CITY", data.get("city"))
    field("REGION", data.get("regionName"))
    field("COUNTRY", data.get("country"))
    field("LATITUDE", data.get("lat"))
    field("LONGITUDE", data.get("lon"))
    field("PROXY", data.get("proxy"))
    field("HOSTING", data.get("hosting"))

    footer()
    print(f"\n{GREEN}[✓] Recon Complete{RESET}")

if __name__ == "__main__":
    print(BANNER)
    ip = input(f"{CYAN}[?] Enter PUBLIC IP → {RESET}").strip()
    lookup_ip(ip)
    input(f"\n{GRAY}Press Enter to exit...{RESET}")
