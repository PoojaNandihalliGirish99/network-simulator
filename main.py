from packet import Packet
from node import Node
from network import Network
from tcp_protocol import TcpProtocol

network = Network(loss=0.0)
tcp = TcpProtocol()

client = Node("client", network, tcp)
server = Node("server", network, tcp)

network.register(client)
network.register(server)

client.send_data("server", "Hello TCP")


#Invalid packet: missing src/dest
# packet = Packet("", "server", "Hello")
# client.send(packet)
