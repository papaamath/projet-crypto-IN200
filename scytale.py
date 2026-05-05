import math
def chiffrer_scytale(texte, cle):
    """
    Chiffre avec une scytale.
    La clé correspond au nombre de colonnes.
    """
    if cle <= 1:
        return texte
    texte = texte.replace(" ", "")
    lignes = math.ceil(len(texte) / cle)
    grille = []
    indice = 0
    for i in range(lignes):
        ligne = []
        for j in range(cle):
            if indice < len(texte):
                ligne.append(texte[indice])
            else:
                ligne.append("x")
            indice += 1
        grille.append(ligne)
    resultat = ""
    for colonne in range(cle):
        for ligne in range(lignes):
            resultat += grille[ligne][colonne]
    return resultat

def dechiffrer_scytale(texte, cle):
    """Déchiffre un texte chiffré avec une scytale."""
    if cle <= 1:
        return texte
    lignes = math.ceil(len(texte) / cle)
    grille = [[""] * cle for _ in range(lignes)]
    indice = 0
    for colonne in range(cle):
        for ligne in range(lignes):
            if indice < len(texte):
                grille[ligne][colonne] = texte[indice]
                indice += 1
    resultat = ""
    for ligne in range(lignes):
        for colonne in range(cle):
            resultat += grille[ligne][colonne]
    return resultat.rstrip("x")