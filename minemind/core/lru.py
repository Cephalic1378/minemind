from collections import OrderedDict
class LRU:
    def __init__(self,cap=128): self.cap=cap; self.od=OrderedDict()
    def get(self,k):
        if k in self.od:
            v=self.od.pop(k); self.od[k]=v; return v
        return None
    def put(self,k,v):
        if k in self.od: self.od.pop(k)
        elif len(self.od)>=self.cap: self.od.popitem(last=False)
        self.od[k]=v
