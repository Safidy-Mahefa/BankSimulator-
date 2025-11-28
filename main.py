import errors
from bank import bank
from account import account
# Creer une banque
banque = bank("BNI")
banque.creerCompte("Safidy")
banque.creerCompte("Mahefa")
banque.afficherComptes()

# Pour le mini terminale
boucle = True
while boucle:
    print("\n### COMMANDES: 1-> Faire un dépot / 2-> Faire un Retrait / 3-> Faire un Transfert /\n\t4-> Créer un compte / 5-> Supprimer un compte /  q-> Quitter l'application  ###\n")
    command = input("> ")
    try:
        # Dépot
        if(command == "1"):
            accID = int(input("Entrez l'id du compte à débiter :"))
            # si Id du compte invalide
            if accID > len(banque.accounts) or accID <= 0:
                raise errors.AccountNotFoundError
            montant = int(input("Entrez le montant à ajouter au compte {} :".format(accID)) )
            # montant negatif
            if montant < 0:
                raise errors.NegativeAmountError
            # quand montant est nul
            elif montant == 0:
                raise errors.NullAmountError
            nom = banque.accounts[accID - 1].name
            banque.accounts[accID -1].depot(montant)
            print("-->Dépot de {}Ar au compte '{}' réussi".format(montant,nom))

        # Retrait
        elif command == "2":
            accID = int(input("Entrez l'ID du compte à créditer :"))
            # Si ID introuvable
            if accID > len(banque.accounts) or accID <= 0:
                raise errors.AccountNotFoundError
            
            montant = int(input("Entrez le montant à retired du compte : {}".format(accID)))
            # Si solde insuffisant
            if montant > banque.accounts[accID - 1].balance:
                raise errors.InsufficientFundsError
            elif montant < 0:
                raise errors.NegativeAmountError
            elif montant == 0:
                raise errors.NullAmountError
            
            nom = banque.accounts[accID - 1].name
            banque.accounts[accID-1].retrait(montant)
            print("-->Retrait de {}Ar au compte '{}' réussi !".format(montant,nom))

        # Transfert
        elif command == "3":
            accID1 = int(input("Entrez l'ID du compte 'source' du transfert : "))
            if accID1 > len(banque.accounts) or accID1 <= 0:
                raise errors.AccountNotFoundError
            
            montant = int(input("Entrez le montant à transférer : "))
            # si solde insuffisant
            if montant > banque.accounts[accID1 - 1].balance:
                raise errors.InsufficientFundsError
            elif montant < 0:
                raise errors.NegativeAmountError
            elif montant == 0:
                raise errors.NegativeAmountError
            
            accID2 = int(input("Entrez l'ID du compte 'destination' du transfert de {}Ar : ".format(montant)))
            if accID2 == accID1 :
                raise errors.SameAccountTransferError
            elif accID2 > len(banque.accounts) or accID2 <= 0:
                raise errors.AccountNotFoundError
            
            banque.transfert(montant,accID1-1,accID2-1)
        
        # Créer un compte
        elif command == "4":
            accName = input("Entrez le nom de votre compte :")
            # Si nom invalide (contient des chiffres ou caractéres spéciaux)
            if not accName.isalpha():
                raise errors.InvalidNameError
            
            banque.creerCompte(accName)
        
        elif command == "5":
            accID = int(input("Entrez l'ID du compte à supprimer : "))
            if accID > len(banque.accounts) or accID <= 0:
                raise errors.AccountNotFoundError
            banque.supprCompte(accID -1)


        elif command == "q":
            boucle = False
    except errors.NegativeAmountError:
        print("## Erreur : Vous avez entré une valeur négative !")
    except errors.NullAmountError:
        print("## Erreur : Vous avez entré une valeur nulle !")
    except ValueError:
        print("## Erreur : Veuillez entrer un nombre valide !")
    except errors.AccountNotFoundError:
        print("## Erreur : Compte introuvable, entrez un ID valide !")
    except errors.SameAccountTransferError:
        print("## Erreur : Vous ne pouvez pas faire un transfert d'un compte à lui même !")
    except errors.InvalidNameError:
        print("## Erreur : Le nom du compte ne doit avoir que des caractères alphabetiques sans espaces !")
    else : 
        banque.afficherComptes()
        
print("--/Vous avez quitté l'application !")
            