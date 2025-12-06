EADME.md — Python Fundamentals Assignment
🎯 Objectif du projet

Ce projet a pour but de démontrer la maîtrise des concepts fondamentaux de Python, ainsi que l’utilisation de Git et GitHub dans un workflow professionnel.
Il inclut :

Configuration d’un environnement virtuel sous VS Code

Installation de dépendances via requirements.txt

Développement d’un script Python utilisant

variables

conditionnels

boucles

structures de données

fonctions intégrées (enumerate, range, id)

import d’un module externe (utils.py)

arguments en ligne de commande

Gestion du code avec Git

Publication du projet sur GitHub

📁 Structure du projet
assigment1/
├── data_analyzer.py
├── utils.py
├── requirements.txt
├── .gitignore
└── README.md

⚙️ 1. Installation & environnement virtuel
🔹 Créer l’environnement virtuel

Windows :

python -m venv .venv


macOS / Linux :

python3 -m venv .venv

🔹 Activer l’environnement

Windows PowerShell :

.\.venv\Scripts\Activate.ps1


Windows CMD :

.\.venv\Scripts\activate.bat


macOS / Linux :

source .venv/bin/activate

🔹 Installer les dépendances
pip install -r requirements.txt

🐍 2. Exécution du script

Le programme accepte une liste de nombres séparés par des virgules :

python data_analyzer.py "1,2,3,4,5"


Le script affiche :

la liste traitée

l’identification des pairs/impairs

un résumé

une boucle for avec enumerate

une boucle while

l’utilisation des fonctions importées depuis utils.py

📦 3. Commandes Git utilisées
Initialiser le dépôt
git init

Ajouter les fichiers
git add .

Créer un commit
git commit -m "Add Python fundamentals assignment files"

Connecter au dépôt GitHub
git remote add origin https://github.com/ones19-code/assigment1.git
git branch -M main

Envoyer le code sur GitHub
git push -u origin main

✔️ 4. Fonctionnalités démontrées dans le projet
🔸 Structures Python

Listes

Tuples

Dictionnaires

🔸 Boucles

for

while

🔸 Conditionnels

if, elif, else

🔸 Fonctions intégrées

enumerate()

range()

id()

🔸 Autres concepts

Conversion str → int

Module séparé (utils.py)

Bloc d’exécution :

if __name__ == "__main__":

🎉 Projet terminé

Ce projet constitue une base solide pour comprendre les concepts essentiels de Python et la gestion de versions avec Git/GitHub.
