from packet import Packet
from node import Node
from network import Network


network = Network()

client = Node("client", network)
server = Node("server", network)

network.register(client)
network.register(server)

packet = Packet("client", "server", "Hello")
client.send(packet)
