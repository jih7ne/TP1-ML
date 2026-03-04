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
                f"Moyenne: {f'{moy:.2f}' if moy else 'N/A'} | Infos: {self.infos}")

class EtudiantGI(Etudiant):
    def __init__(self, nom, age, option="", **kwargs):
        super().__init__(nom, age, filiere="GI", **kwargs)
        self.option = option

    def __str__(self):
        return super().__str__() + f" | Option: {self.option}"



etudiants = {}