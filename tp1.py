class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

class Etudiant(Personne):
    def __init__(self, nom, age, filiere="GI", niveau="GI2", **kwargs):
        super().__init__(nom, age)
        self.filiere = filiere
        self.niveau = niveau
        self.notes = []
        self.infos = kwargs 

    def ajouter_notes(self, *args):
        for n in args:
            self.notes.append(n)

    def moyenne(self):
        return sum(self.notes) / len(self.notes) if self.notes else 0.00

    def __str__(self):
        moy = self.moyenne()
        return (f"Nom: {self.nom} | Age: {self.age} | Filière: {self.filiere} | "
                f"Niveau: {self.niveau} | Notes: {self.notes} | "
                f"Moyenne: {f'{moy:.2f}' if moy else 0.00} | Infos: {self.infos}")

class EtudiantGI(Etudiant):
    def __init__(self, nom, age, option="", niveau="GI2", **kwargs):
        super().__init__(nom, age, filiere="GI", niveau=niveau, **kwargs)
        self.option = option

    def __str__(self):
        return super().__str__() + f" | Option: {self.option}"



etudiants = {}

def menu():
    print("\nMenu :")
    while True:

        print("1. Ajouter un etudiant")
        print("2. Ajouter des notes pour un etudiant")
        print("3. Afficher tous les etudiants")
        print("4. Rechercher un etudiant")
        print("5. Statistiques")
        print("6. Classer les etudiants par moyenne")
        print("7. Supprimer un étudiant")
        print("8. Quitter")
        choix = input("votre choix : ")

        if choix == "1":
            nom = input("Nom : ")
            age = input("Age : ")
            type_etu = input("Type (1=Etudiant, 2=EtudiantGI) : ")
            email = input("Email (optionnel) : ") 
            ville = input("Ville (optionnel) : ") 
            infos = {} 
            if email: infos["email"] = email
            if ville: infos["ville"] = ville
            if type_etu == "2":
                niveau = input("Niveau : (par défaut GI2) ") or "GI2"
                option = input("Option : ")
                etudiants[nom] = EtudiantGI(nom, age, option=option, niveau=niveau, **infos)
            else:
                filiere = input("Filière : (par défaut GI) ") or "GI"
                niveau = input("Niveau : (par défaut GI2) ") or "GI2"
                etudiants[nom] = Etudiant(nom, age, filiere=filiere, niveau=niveau, **infos)
            print("etudiant ajoute avec succes.")

        elif choix == "2":
            nom = input("Nom : ")
            if nom not in etudiants:
                print("aucun eleve ne correspond a ce nom")
                continue
            n = int(input("Nombre de notes : "))
            notes = []
            for i in range(n):
                notes.append(float(input(f"Note {i+1} : ")))
            etudiants[nom].ajouter_notes(*notes)
            print("notes sauvegardées")

        elif choix == "3":
            for e in etudiants.values():
                print(e)

        elif choix == "4":
            nom = input("Nom : ")
            print(etudiants[nom] if nom in etudiants else "introuvable")

        elif choix == "5":
            avec_notes = [e for e in etudiants.values() if e.moyenne() is not None]
            if not avec_notes:
                print("aucun etudiant avec note enregistrée")
                continue
            moyennes = [e.moyenne() for e in avec_notes]
            print(f"Moyenne generale : {sum(moyennes)/len(moyennes)}")
            meilleur = max(avec_notes, key=lambda e: e.moyenne())
            pire = min(avec_notes, key=lambda e: e.moyenne())
            print(f"Meilleure moyenne : {meilleur.nom} ({meilleur.moyenne()})")
            print(f"Pire moyenne : {pire.nom} ({pire.moyenne()})")

        elif choix == "6":
            classes = sorted(etudiants.values(), key=lambda e: e.moyenne() or 0, reverse=True)
            for i, e in enumerate(classes, 1):
                print(f"{i}. {e.nom} - {f'{e.moyenne():.2f}' if e.moyenne() else 'null'}")

        elif choix == "7":
            nom = input("Nom : ")
            if nom in etudiants:
                del etudiants[nom]
                print("etudiant supprimé avec succes")
            else:
                print("etudiant introuvable")

        elif choix == "8":
            print("Au revoir")
            break

menu()