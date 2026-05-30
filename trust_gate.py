class TrustGate:
    def __init__(self):
        self.trust_level = 0
    
    def increase_trust(self):
        self.trust_level += 1
    
    def decrease_trust(self):
        self.trust_level -= 1
    
    def get_trust_level(self):
        return self.trust_level
