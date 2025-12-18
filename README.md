# chempkg

Package Python permettant de modéliser des concepts de chimie :
- atomes
- molécules
- réactions chimiques
- cinétique de décomposition

La classe Atom permet de définir un atome à partir de son symbole, de son nombre d’électrons et de sa masse atomique. Elle fournit également le calcul de sa configuration électronique.

la classe Molecule représente une molécule à partir de sa formule brute. Elle permet de déterminer la masse totale de la molécule et repose sur un dictionnaire associant chaque atome à son nombre d’occurrences dans la molécule.

le fichier reaction_utils regroupe des fonctions permettant de vérifier si une réaction chimique est équilibrée et si elle peut se produire, ainsi que de modéliser la vitesse d’une réaction chimique au cours du temps.

## Installation
pip install .
