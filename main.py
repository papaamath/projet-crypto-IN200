from cesar import chiffrer_cesar, dechiffrer_cesar
from vigenere import chiffrer_vigenere, dechiffrer_vigenere
from scytale import chiffrer_scytale, dechiffrer_scytale
from substitution import chiffrer_substitution, dechiffrer_substitution
from attaque import attaque_cesar_force_brute, attaque_scytale_force_brute, attaque_substitution_frequence
from fichiers_utils import lire_fichier, ecrire_fichier


def menu():
    print("\n===== PROJET CRYPTO IN200 =====")
    print("1 - Chiffrer César")
    print("2 - Déchiffrer César")
    print("3 - Attaque César")
    print("4 - Chiffrer Vigenère")
    print("5 - Déchiffrer Vigenère")
    print("6 - Chiffrer Scytale")
    print("7 - Déchiffrer Scytale")
    print("8 - Attaque Scytale")
    print("9 - Chiffrer Substitution")
    print("10 - Déchiffrer Substitution")
    print("11 - Analyse fréquence Substitution")
    print("12 - Chiffrer un fichier avec César")
    print("0 - Quitter")


def demander_texte():
    return input("Entrez le texte : ")


def main():
    while True:
        menu()
        choix = input("Votre choix : ")

        if choix == "0":
            print("Fin du programme.")
            break

        elif choix == "1":
            texte = demander_texte()
            cle = int(input("Clé : "))
            print("Résultat :", chiffrer_cesar(texte, cle))

        elif choix == "2":
            texte = demander_texte()
            cle = int(input("Clé : "))
            print("Résultat :", dechiffrer_cesar(texte, cle))

        elif choix == "3":
            texte = demander_texte()
            resultats = attaque_cesar_force_brute(texte)
            for cle, message in resultats:
                print("Clé", cle, ":", message)

        elif choix == "4":
            texte = demander_texte()
            cle = input("Clé mot : ")
            print("Résultat :", chiffrer_vigenere(texte, cle))

        elif choix == "5":
            texte = demander_texte()
            cle = input("Clé mot : ")
            print("Résultat :", dechiffrer_vigenere(texte, cle))

        elif choix == "6":
            texte = demander_texte()
            cle = int(input("Nombre de colonnes : "))
            print("Résultat :", chiffrer_scytale(texte, cle))

        elif choix == "7":
            texte = demander_texte()
            cle = int(input("Nombre de colonnes : "))
            print("Résultat :", dechiffrer_scytale(texte, cle))

        elif choix == "8":
            texte = demander_texte()
            cle_max = int(input("Clé maximum à tester : "))
            resultats = attaque_scytale_force_brute(texte, cle_max)
            for cle, message in resultats:
                print("Clé", cle, ":", message)

        elif choix == "9":
            texte = demander_texte()
            cle = input("Clé de 26 lettres : ")
            print("Résultat :", chiffrer_substitution(texte, cle))

        elif choix == "10":
            texte = demander_texte()
            cle = input("Clé de 26 lettres : ")
            print("Résultat :", dechiffrer_substitution(texte, cle))

        elif choix == "11":
            texte = demander_texte()
            attaque_substitution_frequence(texte)

        elif choix == "12":
            chemin = input("Chemin du fichier à lire : ")
            cle = int(input("Clé César : "))
            texte = lire_fichier(chemin)
            chiffre = chiffrer_cesar(texte, cle)
            ecrire_fichier("fichiers/resultat_cesar.txt", chiffre)
            print("Fichier chiffré créé : fichiers/resultat_cesar.txt")

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()