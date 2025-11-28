### Fonctionnalités :
    # Gestion Des comptes:
        Creer un compte bancaire(id,nom,solde initial)
        Acceder aux infos d'un compte via son identifiant
        Lister tt les comptes existants
    # Opérations bancaires :
        Dépot :ajouter un solde a un compte
        Retrait : Retirer montant si solde est suffisant
        Transfert : Retirer un montant d'un comte A vers un compte B
                    Verifier l'existance de ces deux comptes
                    Verifier que le montant est valide
    # Les types d'erreurs a gerer:
        TypeError, ValueError
        AccountNotFoundError : quand l'identifiant n'existe pas
        NegativeAmountError : un montant négatif
        InsufficientFundsError : quand un retrait ou transfer dépasse le solde dispo
        SameAccountTransferError : Transfert vers le meme id
        InvalidNameError : si nom fourni est vide ou invalide

