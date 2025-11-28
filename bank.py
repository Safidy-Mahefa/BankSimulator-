# Contient tt les comptes
from account import account

class bank:
    def __init__(self,name):
        self.name = name
        self.accounts = []

    def creerCompte(self, nom):
        id = len(self.accounts) + 1
        newAcc = account(id,nom)
        self.accounts.append(newAcc)
        print("-->Compte '{}' crée avec succès".format(nom))
    
    def supprCompte(self,id):
        nom = self.accounts[id].name
        self.accounts.pop(id)
        print("-->Compte '{}' supprimé avec succès".format(nom))

    def transfert(self,montant,id1,id2):
        nom2 = self.accounts[id2].name
        self.accounts[id1].retrait(montant)
        self.accounts[id2].depot(montant)
        print("-->Transfert de {}Ar vers {} réussi".format(montant,nom2))
        
    def afficherComptes(self):
        print("\n-->Liste des comptes dans la banque '{}' :".format(self.name))
        for cpt in self.accounts:
            print("{}- {} : {}Ar".format(cpt.id, cpt.name, cpt.balance))