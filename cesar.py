ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def chiffrer_cesar(texte, cle):
    """Chiffre un texte avec le code de César."""
    resultat = ""
    cle = cle % 26
    for caractere in texte.lower():
        if caractere in ALPHABET:
            position = ALPHABET.index(caractere)
            nouvelle_position = (position + cle) % 26
            resultat += ALPHABET[nouvelle_position]
        else:
            resultat += caractere
    return resultat

def dechiffrer_cesar(texte, cle):
    """Déchiffre un texte chiffré avec César."""
    return chiffrer_cesar(texte, -cle)