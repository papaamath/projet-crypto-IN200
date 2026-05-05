ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def nettoyer_cle(cle):
    """Garde seulement les lettres minuscules dans la clé."""
    cle_propre = ""
    for caractere in cle.lower():
        if caractere in ALPHABET:
            cle_propre += caractere
    return cle_propre

def chiffrer_vigenere(texte, cle):
    """Chiffre un texte avec le chiffre de Vigenère."""
    cle = nettoyer_cle(cle)
    if cle == "":
        return texte
    resultat = ""
    indice_cle = 0
    for caractere in texte.lower():
        if caractere in ALPHABET:
            position_texte = ALPHABET.index(caractere)
            position_cle = ALPHABET.index(cle[indice_cle % len(cle)])
            nouvelle_position = (position_texte + position_cle) % 26
            resultat += ALPHABET[nouvelle_position]
            indice_cle += 1
        else:
            resultat += caractere
    return resultat

def dechiffrer_vigenere(texte, cle):
    """Déchiffre un texte chiffré avec Vigenère."""
    cle = nettoyer_cle(cle)
    if cle == "":
        return texte
    resultat = ""
    indice_cle = 0
    for caractere in texte.lower():
        if caractere in ALPHABET:
            position_texte = ALPHABET.index(caractere)
            position_cle = ALPHABET.index(cle[indice_cle % len(cle)])
            nouvelle_position = (position_texte - position_cle) % 26
            resultat += ALPHABET[nouvelle_position]
            indice_cle += 1
        else:
            resultat += caractere
    return resultat