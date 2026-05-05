# Projet IN200 - Cryptanalyse de chiffrements

Projet réalisé en Python, niveau Licence 1.

## Objectif

Le but du projet est de programmer des chiffrements anciens et des attaques simples pour essayer de les casser.

Chiffrements programmés :

- César
- Vigenère
- Scytale
- Substitution monoalphabétique

Attaques programmées :

- Force brute sur César
- Force brute sur Scytale
- Analyse de fréquence pour la substitution
- Test de plusieurs clés possibles pour Vigenère

## Structure du projet

```text
projet-crypto-IN200/
│
├── main.py
├── cesar.py
├── vigenere.py
├── scytale.py
├── substitution.py
├── attaque.py
├── fichiers_utils.py
│
├── fichiers/
│   ├── texte.txt
│   └── resultat_cesar.txt
│
└── README.md
```

## Lancer le projet

Dans le terminal :

```bash
python main.py
```

## Exemple César

Texte :

```text
bonjour
```

Clé :

```text
3
```

Résultat :

```text
erqmrxu
```

## Exemple Vigenère

Texte :

```text
bonjour
```

Clé :

```text
cle
```

## Exemple Substitution

Clé possible :

```text
qwertyuiopasdfghjklzxcvbnm
```

Cette clé signifie par exemple :

- a devient q
- b devient w
- c devient e
- etc.

## Fichiers texte

Le projet contient aussi des fonctions pour lire et écrire dans des fichiers `.txt`.

Exemple :

```python
texte = lire_fichier("fichiers/texte.txt")
```

## Auteur

Projet Python de cryptographie classique.
