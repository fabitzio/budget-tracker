import json

transactions=[]
solde=0

def ajouter_revenu():
  global solde
  montant=int(input("Veuillez saisir un montant: "))
  description=input("Désignez le type de revenu (salaire, freelance,dividende,...)")
  dico={"type": "revenu", "montant": montant, "description": description}
  transactions.append(dico)
  solde+=montant
  
def ajouter_depense():
  global solde
  montant=int(input("Veuillez saisir une dépense: "))
  description=input("Saisissez le type de dépense: ")
  dico={'type': 'depense', "montant": montant, 'description': description}
  transactions.append(dico)
  solde-=montant

def afficher_solde():
  print(f"Votre solde est de : {solde} euros")
  print(f"Voici la liste de toutes les transactions: ")
  for x in transactions:
      print(f"{x['type']} - {x['montant']} euros - {x['description']}")

def sauvegarder():
  data={"transactions": transactions, "solde": solde}
  with open("data.json", "w") as f:
    json.dump(data, f)

def charger():
  with open("data.json", "r") as f:
    data=json.load(f)
  return data

def afficher_menu():
  print("""
=== Budget Tracker===
1. Ajouter un revenu
2. Ajouter une dépense
3. Voir mon solde
4. Quitter
""")
afficher_menu()
try: 
  
  data=charger()
  solde=data["solde"]
  transactions=data["transactions"]
except FileNotFoundError:
  pass

while True:
  try:  
      saisie=int(input("Veuillez choisir un nombre: "))
      match saisie:
        case 1:
          ajouter_revenu()
          print(f"Revenu ajouté. Votre solde est de: {solde} euros")
          sauvegarder()
        case 2:
          ajouter_depense()
          print(f"Dépense ajoutée. Votre solde est de: {solde} euros")
          sauvegarder()
        case 3:
          afficher_solde()
        case 4:
          print("Au revoir ! ")
          break
        case _:
          print('Saisie invalide, vous devez choisir un chiffre entre 1 et 4')
  except ValueError:
    print("Erreur: veuillez saisir un nombre entre 1 et 4")
    continue

