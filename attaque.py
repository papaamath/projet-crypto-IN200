from cesar import dechiffrer_cesar
from scytale import dechiffrer_scytale
from vigenere import dechiffrer_vigenere

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
FREQUENCE_FR = "esaitnrulodcmpvqfbghjxyzkw"


def attaque_cesar_force_brute(texte_chiffre):
    """
    Attaque César par force brute.
    On teste toutes les clés de 0 à 25.
    """
    resultats = []
    for cle in range(26):
        message = dechiffrer_cesar(texte_chiffre, cle)
        resultats.append((cle, message))
    return resultats


def attaque_scytale_force_brute(texte_chiffre, cle_max=20):
    """
    Attaque scytale par force brute.
    On teste plusieurs nombres de colonnes.
    """
    resultats = []
    for cle in range(2, cle_max + 1):
        message = dechiffrer_scytale(texte_chiffre, cle)
        resultats.append((cle, message))
    return resultats


def compter_frequences(texte):
    """Compte la fréquence des lettres dans un texte."""
    frequences = {}
    total = 0

    for caractere in texte.lower():
        if caractere in ALPHABET:
            frequences[caractere] = frequences.get(caractere, 0) + 1
            total += 1

    if total == 0:
        return {}

    for lettre in frequences:
        frequences[lettre] = frequences[lettre] / total

    return frequences


def afficher_frequences(texte):
    """Affiche les lettres les plus fréquentes dans un texte."""
    frequences = compter_frequences(texte)
    classement = sorted(frequences.items(), key=lambda x: x[1], reverse=True)
    return classement


def attaque_substitution_frequence(texte_chiffre):
    """
    Aide pour attaquer une substitution par analyse de fréquence.
    Cette fonction ne trouve pas forcément tout le message directement,
    mais elle donne les lettres les plus fréquentes pour aider l'utilisateur.
    """
    classement = afficher_frequences(texte_chiffre)
    print("Lettres les plus fréquentes dans le texte chiffré :")
    for lettre, frequence in classement:
        print(lettre, "->", round(frequence * 100, 2), "%")

    print("\nEn français, les lettres fréquentes sont souvent :")
    print(FREQUENCE_FR)

    return classement


def attaque_vigenere_cle_connue_partiellement(texte_chiffre, liste_cles):
    """
    Attaque simple de Vigenère : on teste une liste de clés possibles.
    C'est une force brute limitée, adaptée au niveau L1.
    """
    resultats = []
    for cle in liste_cles:
        message = dechiffrer_vigenere(texte_chiffre, cle)
        resultats.append((cle, message))
    return resultats
