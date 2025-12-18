"""Fonction qui permet de valider une réaction chimique et modeliser
l'evolution d'une réaction de chimique"""

from math import exp

import numpy as np
import matplotlib.pyplot as plt

from .mol import Molecule

def valid_reaction(reactives: list[tuple[Molecule, int]], products: list[tuple[Molecule, int]]):
    """Vérifie si une réaction est équilibrée en termes d'atomes. Pour savoir
    si la reaction chimique est valider."""
    react = {}
    prod = {}
    for mol, coeff in reactives:
        for atom, count in mol.atoms.items():
            react[atom] = react.get(atom, 0) + count * coeff

    for mol, coeff in products:
        for atom, count in mol.atoms.items():
            prod[atom] = prod.get(atom, 0) + count * coeff

    if react != prod:
        return False
    return True


def kinetic_decomp(a0: float, k: float, t: float, steps: int, figure_path: str = None):
    """Modélise la vitesse d'une reaction chimique d'une molécule."""
    temps = np.linspace(0, t, steps)
    concentration = []

    for i in temps:
        concentration.append(a0 * exp(-k * i))
    if figure_path is not None:
        plt.plot(temps, concentration)
        plt.title("Evolution de [A](t)]")
        plt.xlabel("Temps (en secondes)")
        plt.ylabel("[A](t) (en mol/L)")
        plt.savefig(figure_path)
    return concentration
