import threading
import time
import numpy as np


class RealtimeECG:
    def __init__(self):
        self.running = False
        self.buffer = []

    def start(self):
        self.running = True
        threading.Thread(target=self._simulate, daemon=True).start()

    def stop(self):
        self.running = False

    def _simulate(self):
        while self.running:
            value = np.sin(time.time() * 2 * np.pi)
            self.buffer.append(value)
            if len(self.buffer) > 500:
                self.buffer.pop(0)
            time.sleep(0.01)
