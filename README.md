

# Password Manager (Simple Hash System)

## Description

Ce projet est un système simple de gestion de mots de passe développé en Python.
Il permet de sécuriser les mots de passe en les transformant en hash avant leur sauvegarde dans un fichier texte.

L’objectif est de comprendre les bases du hashing et de la sécurité des mots de passe.

## Fonctionnalités

* Génération de hash de mot de passe
* Sauvegarde des utilisateurs dans un fichier texte
* Vérification des doublons d’utilisateurs
* Structure simple et extensible

## Principe de sécurité

Les mots de passe ne sont jamais stockés en clair.
Ils sont transformés en une empreinte (hash) irréversible.

Exemple :
password → 5e884898da28047151d0e56f8dc62927

## Structure du projet

```
project/
│
├── main.py              # Programme principal
├── security.py          # Fonctions de hash et vérification
├── passwords.txt        # Stockage des utilisateurs (username:hash)
└── README.md            # Documentation du projet

## Installation

1. Installer Python (version 3 ou plus)
2. Télécharger ou cloner le projet
3. Lancer le programme :

bash
python main.py

## Exemple de code

### Sauvegarde d’un mot de passe

```python
def save_password(username, hash_value, filename="passwords.txt"):
    with open(filename, "a") as f:
        f.write(f"{username}:{hash_value}\n")

### Génération de hash

python
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


## Améliorations possibles

* Utilisation de bcrypt pour une meilleure sécurité
* Remplacement du fichier texte par une base de données MySQL
* Ajout d’un système de login complet
* Création d’une interface graphique (Tkinter ou Web)



## Objectif du projet

Ce projet permet de comprendre :

* Le stockage sécurisé des mots de passe
* Le concept de hash
* Les bases d’un système d’authentification

## Auteur

Projet réalisé dans un cadre d’apprentissage en programmation et cybersécurité.




