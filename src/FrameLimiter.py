from timeit import default_timer as timer
import time

class FrameLimiter():
    def __init__(self, freq):
        self.start = timer()
        self.freq = freq
        if freq == 0:
          self.period = 0
        else:
          self.period = 1.0/self.freq
        self.fps = 0
        self.usage = 0
        
    def __call__(self):
        elapsed = timer() - self.start
        remaining = self.period - elapsed
        if remaining > 0:
            time.sleep(remaining)
            self.fps = self.freq
            self.usage = elapsed*self.freq # elapsed / (1/freq)
        else:
            self.fps = 1.0/elapsed
            self.usage = 1
            
        self.start = timer()
        
    def getFPS(self):
        return self.fps
        
    def getUsage(self):
        return self.usage
