class Node:
    def __init__(self, name, network):
        self.name = name
        self.network = network

    def send(self, packet):
        print(f"[{self.name}] Sending {packet}")
        self.network.transmit(packet)

    def receive(self, packet):
        print(f"[{self.name}] Received {packet}")