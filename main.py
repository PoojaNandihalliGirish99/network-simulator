from packet import Packet
from node import Node
from network import Network
from tcp_protocol import TcpProtocol
import time

network = Network(loss=0.5)
tcp = TcpProtocol()

client = Node("client", network, tcp)
server = Node("server", network, tcp)

network.register(client)
network.register(server)

client.send_data("server", "Hello TCP")


#Invalid packet: missing src/dest
# packet = Packet("", "server", "Hello")
# client.send(packet)


#Retransmission:
client.send_data("server", "Msg1")
client.send_data("server", "Msg2")
client.send_data("server", "Msg3")

for _ in range(5):
    tcp.check_timeouts(client)
    time.sleep(1)
