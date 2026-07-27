class Network:
    def __init__(self):
        self.nodes = {}

    def register(self, node):
        self.nodes[node.name] = node

    def transmit(self, packet):
        dest_node = self.nodes.get(packet.dest)

        if dest_node:
            dest_node.receive(packet)
        else:
            print("[Network] Destination not found")