
class GMW():
    def __init__(self, size=4):

        self.gmw_size = size
        self.gmw_mask = (1<< self.gmw_size)-1
        self.gmw = [0] * (1<< self.gmw_size)
        self.gmw_ptr = 0
        self.gmw_sum = 0
        
    def __call__(self, x):
        self.gmw_sum = self.gmw_sum + x - self.gmw[self.gmw_ptr]
        self.gmw[self.gmw_ptr] = x
        self.gmw_ptr = (self.gmw_ptr +1) & self.gmw_mask
        return self.gmw_sum >> self.gmw_size
