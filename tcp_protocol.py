from protocol import Protocol
from packet import Packet
import time

class TcpProtocol(Protocol):
    def __init__(self):
        self.seq_num = 1
        self.unacked_packets = {}  # seq → { "packet": packet, "time": timestamp }
        self.timeout = 1 #seconds : wait time before retry
        self.window_size = 3
    
    def send(self, node, dest, data):

        if len(self.unacked_packets) > self.window_size:
            print(f"[TCP] Window full, cannot send")
            return
        
        packet = Packet(src=node.name, dest=dest, data=data, seq=self.seq_num)
        print(f"[TCP] Creating Packet")
        node.send(packet)

        seq = self.seq_num

        #Track unacknowledged packet
        self.unacked_packets[seq] = {
            "packet": packet,
            "time": time.time()
            }

        self.seq_num += 1

    def on_receive(self, node, packet):

        #If it is a DATA packet
        if packet.data is not None:
            print(f"[TCP] {node.name} received data={packet.data} seq={packet.seq}")

            #send ACK packet
            ack_packet = Packet(
                src=node.name,
                dest=packet.src,
                ack=packet.seq + 1
            )

            print(f"[TCP] {node.name} sending ACK={packet.seq + 1}")
            node.send(ack_packet)

        elif packet.ack is not None:
            acked_seq = packet.ack - 1

            print(f"[TCP] {node.name} received ACK={packet.ack}")

            #remove from unacked_packets dict
            if acked_seq in self.unacked_packets:
                del self.unacked_packets[acked_seq]

    def check_timeouts(self, node):
        current_time = time.time()

        for seq, info in list(self.unacked_packets.items()):

            elapsed = current_time - info["time"]

            if elapsed > self.timeout:
                print(f"[TCP] Timeout for seq={seq}, retransmitting...")

                node.send(info["packet"])
                if seq in self.unacked_packets:
                    self.unacked_packets[seq]["time"] = current_time