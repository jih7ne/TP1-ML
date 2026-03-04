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
        