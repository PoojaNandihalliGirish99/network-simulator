from decorators import *

class Node:
    def __init__(self, name, network, protocol):
        self.name = name
        self.network = network
        self.protocol = protocol

    def send_data(self, dest, data):
        self.protocol.send(self, dest, data)

    @log
    @validate_packet
    @measure_time
    def send(self, packet):
        print(f"[{self.name}] Sending {packet}")
        self.network.transmit(packet)

    def receive(self, packet):
        print(f"[{self.name}] Received {packet}")
        self.protocol.on_receive(self, packet)