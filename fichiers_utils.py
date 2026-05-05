def lire_fichier(chemin):
    """Lit le contenu d'un fichier texte."""
    with open(chemin, "r", encoding="utf-8") as fichier:
        return fichier.read()


def ecrire_fichier(chemin, contenu):
    """Écrit un contenu dans un fichier texte."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(contenu)
