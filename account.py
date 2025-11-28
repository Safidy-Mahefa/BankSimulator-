class account:
    def __init__(self,id,name):
        self.id = id
        self.name = name
        self.balance = 0
    def depot(self, montant):
        self.balance = self.balance + montant
    def retrait(self, montant):
        self.balance = self.balance - montant