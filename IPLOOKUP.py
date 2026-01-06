import requests

BANNER = """
===========================
        T.U.N.O.N.C
   IP Lookup Utility
===========================
"""

def lookup_ip(ip):
    try:
        url = f"http://ip-api.com/json/{ip}"
        r = requests.get(url, timeout=5)
        data = r.json()
    except Exception as e:
        print("Network error:", e)
        return

    if data.get("status") != "success":
        print("\nLookup failed.")
        print("Reason:", data.get("message", "Unknown"))
        return

    print("\n--- IP Information ---")
    print("IP:", ip)
    print("ISP:", data.get("isp"))
    print("Org:", data.get("org"))
    print("City:", data.get("city"))
    print("Region:", data.get("regionName"))
    print("Country:", data.get("country"))
    print("Lat/Lon:", data.get("lat"), data.get("lon"))

if __name__ == "__main__":
    print(BANNER)
    ip = input("Enter a PUBLIC IP address: ").strip()
    lookup_ip(ip)
    input("\nPress Enter to exit...")
