from protocol import Protocol
from packet import Packet

class TcpProtocol(Protocol):
    def send(self, node, dest, data):
        packet = Packet(src=node.name, dest=dest, data=data)
        print(f"[TCP] Creating Packet")
        node.send(packet)

    def on_receive(self, node, packet):
        print(f"[TCP] {node.name} received data: {packet.data}")
