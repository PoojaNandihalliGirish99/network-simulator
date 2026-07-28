import time
from functools import wraps

def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] Finished {func.__name__}")
        return result
    return wrapper

def validate_packet(func):
    @wraps(func)
    def wrapper(self, packet):
        if not packet.src or not packet.dest:
            raise ValueError("Invalid packet: missing src/dest")
        return func(self, packet)
    return wrapper

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[TIME] {func.__name__} took {end-start:.8f}s")
        return result
    return wrapper