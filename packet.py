class Packet:
    def __init__(self, src, dest, data=None, seq=None, ack=None):
        self.dest = dest
        self.src = src
        self.data = data
        self.seq = seq
        self.ack = ack
    
    def __repr__(self):
        return f"Packet (src={self.src}, dest={self.dest}, data={self.data}, seq={self.seq}, ack={self.ack})"