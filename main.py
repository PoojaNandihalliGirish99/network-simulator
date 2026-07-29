from packet import Packet
from node import Node
from network import Network
from tcp_protocol import TcpProtocol
import time

network = Network(loss=1)
tcp = TcpProtocol()

client = Node("client", network, tcp)
server = Node("server", network, tcp)

network.register(client)
network.register(server)

#Valid packet: to check seq, ack, log, time
# client.send_data("server", "Hello TCP")


#Invalid packet: missing src/dest
# packet = Packet("", "server", "Hello")
# client.send(packet)


#Retransmission and Window Size:
messages = ["Msg1", "Msg2", "Msg3", "Msg4", "Msg5"]

for msg in messages:
    tcp.send(client, "server", msg)

for _ in range(10):
    tcp.check_timeouts(client)
    time.sleep(1)
