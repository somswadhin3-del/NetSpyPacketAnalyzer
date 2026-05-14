from scapy.all import sniff
from datetime import datetime

print("=" * 60)
print("         NetSpy Packet Analyzer")
print("=" * 60)

captured_packets = []

def analyze_packet(packet):
    time_now = datetime.now().strftime("%H:%M:%S")

    try:
        src = packet[0][1].src
        dst = packet[0][1].dst
        protocol = packet[0][1].name

        packet_info = f"""
Time      : {time_now}
Source IP : {src}
Destination IP : {dst}
Protocol  : {protocol}
----------------------------------------
"""

        print(packet_info)

        captured_packets.append(packet_info)

    except:
        pass

print("\n[+] Starting packet capture...")
print("[+] Capturing 15 packets...\n")

sniff(prn=analyze_packet, count=15)

print("\n[+] Packet capture completed.")

save = input("\nDo you want to save packets to a file? (y/n): ")

if save.lower() == "y":
    with open("captured_packets.txt", "w") as file:
        for packet in captured_packets:
            file.write(packet)

    print("[+] Packets saved to captured_packets.txt")
else:
    print("[+] Packets not saved.")
