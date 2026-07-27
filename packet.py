class Packet:
    def __init__(self, src, dest, data):
        self.dest = dest
        self.src = src
        self.data = data
    
    def __repr__(self):
        return f"Packet ({self.src}   -->   {self.dest}, data = {self.data})"