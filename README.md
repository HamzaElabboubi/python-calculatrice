🧮 Python Calculator
📖 Description

Ce projet est une calculatrice simple en ligne de commande, développée en Python.
Elle permet d’effectuer les quatre opérations de base : addition, soustraction, multiplication et division.
L’utilisateur peut enchaîner plusieurs calculs sans redémarrer le programme.

⚙️ Fonctionnalités

➕ Addition (+)

➖ Soustraction (-)

✖️ Multiplication (*)

➗ Division (/) avec gestion de la division par zéro

🔁 Possibilité de continuer les calculs avec le résultat précédent

💬 Interface simple et interactive dans la console

💻 Utilisation

Exécuter le programme :

python calculator.py


Saisir le premier nombre :

what's the first number : 10


Choisir une opération :

Pick an operation (+,-,*,/) : *


Saisir le second nombre :

what's the next number : 5


Résultat affiché :

50.0


Choisir de continuer ou non :

type 'y' to continue calculating with 50.0 or 'n' start a new calculation :

🧠 Exemple complet
----------------- Welcome to the calculator program -----------------

what's the first number : 8
Pick an operation (+,-,*,/) : +
what's the next number : 2
10.0
type 'y' to continue calculating with 10.0 or 'n' start a new calculation : y
Pick an operation (+,-,*,/) : *
what's the next number : 3
the result is : 30.0

🧩 Structure du code

add(x, y) → additionne deux nombres

subs(x, y) → soustrait deux nombres

prod(x, y) → multiplie deux nombres

divis(x, y) → divise deux nombres (vérifie si y n’est pas 0)

operation(num1, op, num2) → choisit quelle fonction exécuter

calculator() → boucle principale qui gère l’interaction avec l’utilisateur