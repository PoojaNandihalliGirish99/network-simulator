from protocol import Protocol
from packet import Packet

class TcpProtocol(Protocol):
    def __init__(self):
        self.seq_num = 1
    
    def send(self, node, dest, data):
        packet = Packet(src=node.name, dest=dest, data=data, seq=self.seq_num)
        print(f"[TCP] Creating Packet")
        node.send(packet)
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
            print(f"[TCP] {node.name} received ACK={packet.ack}")
