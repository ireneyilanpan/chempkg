"""On definit la classe Molecule qui représente une molécule 
à partir de sa formule brute. Elle permet de déterminer la masse totale 
de la molécule et repose sur un dictionnaire associant chaque atome 
à son nombre d’occurrences dans la molécule."""

from .atom import (
    carbon, hydrogen, oxygen, nitrogen, calcium, phosphorus,
    potassium, sulfur, sodium, chlorine, iron, iodine,
    fluorine, cobalt, molybdenum
)

# Dictionnaire associant les symboles chimiques aux objets Atom correspondants
DICT_ATOM = {
    "C": carbon, "H": hydrogen, "O": oxygen, "N": nitrogen,
    "Ca": calcium, "P": phosphorus, "K": potassium, "S": sulfur,
    "Na": sodium, "Cl": chlorine, "Fe": iron, "I": iodine,
    "F": fluorine, "Co": cobalt, "Mo": molybdenum
}

class Molecule:
    """Classe représentant une molécule chimique."""
    def __init__(self, formula: str):
        """Initialise une molécule à partir de sa formule brute."""
        self.formula = formula.strip()
        self.atoms = self.atoms_dict()
        self.weight = self.calculate_weight()

    def atoms_dict(self):
        """Analyse la formule et retourne un dict[Atom, int]."""
        dict_a = {}
        i = 0
        while i < len(self.formula):
            # 1. Récuperation du symbole de l'atome
            symbol = self.formula[i]
            i += 1
            if i < len(self.formula) and self.formula[i].islower():
                symbol += self.formula[i]
                i += 1
            # 2. Récuperation du nombre d'atomes
            nbr_str = ''
            while i < len(self.formula) and self.formula[i].isdigit():
                nbr_str += self.formula[i]
                i += 1
            nbr = int(nbr_str) if nbr_str else 1
            # 3. Ajout dans le dict
            if symbol in DICT_ATOM:
                atom_obj = DICT_ATOM[symbol]
                if atom_obj in dict_a:
                    dict_a[atom_obj] = dict_a[atom_obj] + nbr
                else:
                    dict_a[atom_obj] = nbr
            else:
                raise ValueError()
        return dict_a

    def calculate_weight(self):
        """Calcule de la masse totale de la molécule."""
        total = 0
        for atom_obj, count in self.atoms.items():
            atom = atom_obj
            total += atom.weight * count
        return float(total)

    def __str__(self):
        return self.formula

    def __repr__(self):
        return self.formula


    def __eq__(self, other):
        if not isinstance(other, Molecule):
            return False
        return self.atoms == other.atoms
