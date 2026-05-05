ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def verifier_cle_substitution(cle):
    """Vérifie que la clé contient bien les 26 lettres de l'alphabet."""
    cle = cle.lower()
    return len(cle) == 26 and sorted(cle) == sorted(ALPHABET)

def chiffrer_substitution(texte, cle):
    """Chiffre un texte avec une substitution monoalphabétique."""
    cle = cle.lower()
    if not verifier_cle_substitution(cle):
        return "Erreur : la clé doit contenir les 26 lettres de l'alphabet une seule fois."
    resultat = ""
    for caractere in texte.lower():
        if caractere in ALPHABET:
            position = ALPHABET.index(caractere)
            resultat += cle[position]
        else:
            resultat += caractere
    return resultat

def dechiffrer_substitution(texte, cle):
    """Déchiffre un texte chiffré par substitution."""
    cle = cle.lower()
    if not verifier_cle_substitution(cle):
        return "Erreur : la clé doit contenir les 26 lettres de l'alphabet une seule fois."
    resultat = ""
    for caractere in texte.lower():
        if caractere in cle:
            position = cle.index(caractere)
            resultat += ALPHABET[position]
        else:
            resultat += caractere
    return resultat