"""On definit la classe Atom qui permet de définir un atome à partir de son symbole,
de son nombre d’électrons et de sa masse atomique. 
Elle fournit également le calcul de sa configuration électronique."""

class Atom:
    """Représente un atome avec sa configuration électronique."""
    def __init__(self, name: str, num_electron: int, weight: float):
        self.name = name
        self.num_electron = num_electron
        self.weight = weight
        self.elec_config = self.get_orbitales()

    def __repr__(self):
        """Retourne la représentationde l'atome."""
        return f"{self.name}"

    def __str__(self):
        return f"{self.name} ({self.weight}, {self.num_electron})"

    def __eq__(self, other):
        if not isinstance(other, Atom):
            return False
        return (
            self.name == other.name
            and self.num_electron == other.num_electron
            and self.weight == other.weight
        )

    def get_orbitales(self):
        """Retourne la configuration électronique sous forme de tuple."""
        sorted_orbitales =  [
            (1, 0),
            (2, 0), (2, 1),
            (3, 0), (3, 1),
            (4, 0), (3, 2), (4, 1),
            (5, 0), (4, 2), (5, 1),
            (6, 0), (4, 3), (5, 2), (6, 1),
            (7, 0), (5, 3), (6, 2), (7, 1),
        ]
        atoms_free = self.num_electron
        orbitales_atom = []
        i = 0
        while atoms_free > 0:
            n , l = sorted_orbitales[i]
            atoms_orb = (2 * l + 1) * 2
            if atoms_free >= atoms_orb:
                num_atom = atoms_orb
            else:
                num_atom = atoms_free
            atoms_free -= num_atom

            if l == 0:
                letter = "s"
            elif l == 1:
                letter = "p"
            elif l == 2:
                letter = "d"
            else:
                letter = "f"

            orbitales_atom.append(f"{n}{letter}{num_atom}")
            i = i + 1
        return tuple(orbitales_atom)

    def __hash__(self):
        """Retourne le hash de l'atome."""
        return hash((self.name, self.num_electron, self.weight))



# ===== Biosphere elements =====

biosphere_elements = [
"O" , # Oxygen
"C" , # Carbon
"H" , # Hydrogen
"N" , # Nitrogen
"Ca" , # Calcium
"P" , # Phosphorus
"K" , # Potassium
"S" , # Sulfur
"Na" , # Sodium
"Cl" , # Chlorine
"Fe" , # Iron
"I" , # Iodine
"F" , # Fluorine
"Co" , # Cobalt
"Mo" , # Molybdenum
]

oxygen     = Atom("O", 8, 16)
carbon     = Atom("C", 6, 12)
hydrogen   = Atom("H", 1, 1)
nitrogen   = Atom("N", 7, 14)
calcium    = Atom("Ca", 20, 40)
phosphorus = Atom("P", 15, 31)
potassium  = Atom("K", 19, 39)
sulfur     = Atom("S", 16, 32)
sodium     = Atom("Na", 11, 23)
chlorine   = Atom("Cl", 17, 35)
iron       = Atom("Fe", 26, 56)
iodine     = Atom("I", 53, 127)
fluorine   = Atom("F", 9, 19)
cobalt     = Atom("Co", 27, 59)
molybdenum = Atom("Mo", 42, 96)

# pylint: disable=invalid-name
# On associe des variables aux atomes pour faciliter leur utilisation
C = carbon
H = hydrogen
O = oxygen
N = nitrogen
P = phosphorus
S = sulfur
Na = sodium
Cl = chlorine
F = fluorine
Ca = calcium
K = potassium
Fe = iron
I = iodine
Co = cobalt
Mo = molybdenum
