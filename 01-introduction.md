# Chapitre 01 — Introduction à Python

## Objectifs

- Comprendre ce qu'est Python et ce qui le distingue des autres langages.
- Situer l'interpréteur, le bytecode et la machine virtuelle Python.
- Distinguer typage dynamique et typage fort.
- Savoir quand Python est un bon choix, et quand il ne l'est pas.

---

## 1. Qu'est-ce que Python ?

Python est un langage de programmation généraliste, créé par Guido van Rossum.
La première version publique date de 1991. Le langage est aujourd'hui piloté par
la Python Software Foundation et évolue via des PEP (Python Enhancement
Proposals).

Ses caractéristiques principales :

- syntaxe lisible, proche de l'anglais courant ;
- indentation significative au lieu d'accolades ;
- typage dynamique et fort ;
- gestion automatique de la mémoire ;
- bibliothèque standard très riche ;
- écosystème immense (web, données, scientifique, automatisation, etc.).

Python est un langage **interprété** : le code source n'est pas transformé en
exécutable natif par un compilateur classique. Il est d'abord compilé en
**bytecode**, puis exécuté par une machine virtuelle.

## 2. Comment Python s'exécute

Le chemin d'exécution est le suivant :

```text
fichier .py  ->  compilation  ->  bytecode (.pyc)  ->  machine virtuelle Python
```

- La compilation en bytecode est automatique et rapide.
- Le bytecode est mis en cache dans un dossier `__pycache__/`.
- L'interpréteur de référence s'appelle **CPython**.
- D'autres implémentations existent : PyPy (JIT), Jython (JVM), IronPython
  (.NET), MicroPython (embarqué).

Cette architecture explique deux choses :

1. Le démarrage est rapide, mais l'exécution peut être plus lente qu'un langage
   compilé natif.
2. On peut exécuter du code Python de façon interactive, sans fichier.

## 3. Typage dynamique et typage fort

Deux notions souvent confondues :

| Notion | Signification en Python |
|--------|--------------------------|
| Typage dynamique | Le type est associé à la valeur, pas au nom de variable. Une variable peut changer de type. |
| Typage fort | Les opérations entre types incompatibles échouent au lieu de convertir silencieusement. |

```python
x = 42          # x référence un int
x = "bonjour"   # x référence maintenant un str : autorisé (dynamique)

print("1" + 1)  # TypeError : pas de conversion implicite (fort)
```

La ligne `print("1" + 1)` lève une `TypeError`. Python ne devine pas qu'on voulait
convertir `1` en chaîne. Il faut l'écrire explicitement :

```python
print("1" + str(1))  # "11"
```

## 4. Le Zen de Python

La philosophie du langage est résumée dans le PEP 20. On peut l'afficher :

```python
# Exemple : Le Zen de Python.
import this
```

Quelques principes utiles au quotidien :

- « Beau vaut mieux que laid. »
- « Explicite vaut mieux qu'implicite. »
- « Simple vaut mieux que complexe. »
- « La lisibilité compte. »
- « Les erreurs ne doivent jamais passer silencieusement. »

Ces principes guident les conventions du cours : noms clairs, code court mais
lisible, erreurs explicites.

## 5. À quoi sert Python ?

- Scripts d'automatisation et d'administration système.
- Applications web et API (Django, Flask, FastAPI).
- Science des données et apprentissage automatique (NumPy, pandas, scikit-learn).
- Calcul scientifique et simulation.
- Traitement de texte, scraping, parsing.
- Tests automatisés et outillage.
- Prototypage rapide.

## 6. Ce que Python n'est pas

- Ce n'est pas le meilleur choix pour du calcul numérique intensif pur, sauf via
  des bibliothèques compilées.
- Ce n'est pas un langage de bas niveau : pas d'accès direct à la mémoire.
- Ce n'est pas un langage à typage statique obligatoire (même si les annotations
  de type existent et sont recommandées).

## 7. Premier exemple

```python
# Exemple : Premier exemple.
nom = "monde"
print(f"Bonjour, {nom} !")
```

**Sortie attendue**

```text
Bonjour, monde !
```

`f"..."` est une f-string : elle permet d'insérer des expressions dans une
chaîne. Nous la détaillerons au chapitre 26.

## 8. Python 2 et Python 3

Le cours utilise exclusivement Python 3.

- Python 2 n'est plus maintenu depuis le 1er janvier 2020.
- Les syntaxes `print "texte"` (Python 2) et `print("texte")` (Python 3) ne sont
  pas interchangeables.
- `raw_input()` a été renommé `input()` en Python 3.
- La division de deux entiers (`int / int`) renvoie un `float` en Python 3.

## Points clés

- Python est interprété via bytecode et une machine virtuelle.
- Typage dynamique : une variable peut changer de type.
- Typage fort : pas de conversion implicite entre types incompatibles.
- L'indentation fait partie de la syntaxe.
- CPython est l'implémentation de référence.
- La lisibilité est un objectif explicite du langage.

## Exercices

1. Afficher la version de Python utilisée.
2. Provoquer volontairement une `TypeError` en additionnant une chaîne et un
   entier, puis la corriger.
3. Afficher le Zen de Python avec `import this`.
