from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = "TCP" if packet.haslayer(TCP) else "UDP" if packet.haslayer(UDP) else "Diğer"
        packet_size = len(packet)
        
        print(f"[+] {proto} Paketi Yakalandı: {src_ip} ----> {dst_ip} | Boyut: {packet_size} bytes")

print("[*] Ağ trafiği dinleniyor... Durdurmak için Ctrl+C basın.")
sniff(prn=packet_callback, store=False)