# Contient tt les exceptions personnalisés

#  AccountNotFoundError : quand l'identifiant n'existe pas
class AccountNotFoundError(Exception):
    pass

#  NegativeAmountError : un montant négatif
class NegativeAmountError(Exception):
    pass

#  NegativeAmountError : un montant négatif
class NullAmountError(Exception):
    pass

# InsufficientFundsError : quand un retrait ou transfer dépasse le solde dispo
class InsufficientFundsError(Exception):
    pass
# SameAccountTransferError : Transfert vers le meme id
class SameAccountTransferError(Exception):
    pass
# InvalidNameError : si nom fourni est vide ou invalide
class InvalidNameError(Exception):
    pass
