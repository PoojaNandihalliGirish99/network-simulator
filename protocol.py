class Protocol:
    def send(self, src, dest, data):
        raise NotImplementedError

    def on_receive(self, src, dest, data):
        raise NotImplementedError