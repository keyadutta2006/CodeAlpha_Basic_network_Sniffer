from scapy.all import sniff, IP, TCP, UDP, ICMP

count = 0

def packet_callback(packet):
    global count
    count += 1

    print("=" * 60)
    print("Packet Number :", count)

    if packet.haslayer(IP):
        ip = packet[IP]
        print("Source IP      :", ip.src)
        print("Destination IP :", ip.dst)

        if packet.haslayer(TCP):
            print("Protocol       : TCP")
            print("Source Port    :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)

        elif packet.haslayer(UDP):
            print("Protocol       : UDP")
            print("Source Port    :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)

        elif packet.haslayer(ICMP):
            print("Protocol       : ICMP")

        else:
            print("Protocol Number:", ip.proto)

def stop_sniff(packet):
    return count >= 20

print("=" * 60)
print("        BASIC NETWORK SNIFFER")
print("=" * 60)
print("Capturing 20 packets...\n")

sniff(prn=packet_callback, stop_filter=stop_sniff, store=False)

print("\nCapture Completed Successfully!")
print("Total Packets Captured: 20")
