from packet import Packet
from node import Node
from network import Network


network = Network(loss=0.0, delay=1000)

client = Node("client", network)
server = Node("server", network)

network.register(client)
network.register(server)

packet = Packet("client", "server", "Hello")
client.send(packet)
