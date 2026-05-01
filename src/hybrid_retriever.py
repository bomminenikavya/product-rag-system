class HybridRetriever:
    def __init__(self,v,g):
        self.v=v; self.g=g
    def retrieve(self,q):
        return self.v.search(q)
