import random
import time

class Network:
    def __init__(self, loss=0.0, delay=0):
        self.nodes = {}
        self.loss = loss
        self.delay = delay

    def register(self, node):
        self.nodes[node.name] = node

    def transmit(self, packet):
        #Simulate Packet Loss:
        if random.random() < self.loss:
            print(f"[Network] Dropped {packet}")
            return

        #Simulate Delay:
        if self.delay > 0:
            print(f"[Network] Delaying packet by {self.delay} ms")
            time.sleep(self.delay / 1000)

        #Simulate Packet Delivery Normally:
        dest_node = self.nodes.get(packet.dest)

        if dest_node:
            dest_node.receive(packet)
        else:
            print("[Network] Destination not found")