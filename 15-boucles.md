# Chapitre 15 — Boucles `while`, `for` et `range`

## Objectifs

- Choisir entre `while` et `for`.
- Utiliser `break`, `continue` et la clause `else`.
- Maîtriser `range`, `enumerate`, `zip` et `reversed`.
- Éviter les boucles infinies et les modifications dangereuses.

---

## 1. La boucle `while`

`while` répète tant que la condition est vraie.

```python
# Exemple : La boucle while.
compteur = 0
while compteur < 3:
    print(compteur)
    compteur += 1
```

**Sortie attendue**

```text
0
1
2
```

Oublier d'incrémenter `compteur` crée une boucle infinie. Interrompez avec
`Ctrl+C`.

## 2. `break` et `continue`

```python
# Exemple : break et continue.
for n in range(10):
    if n == 3:
        continue
    if n == 6:
        break
    print(n)
```

**Sortie attendue**

```text
0
1
2
4
5
```

- `continue` passe à l'itération suivante.
- `break` sort immédiatement de la boucle.

## 3. Clause `else` d'une boucle

Le `else` s'exécute si la boucle se termine **sans** `break`.

```python
# Exemple : Clause else d'une boucle.
nombres = [1, 3, 5]

for n in nombres:
    if n % 2 == 0:
        print("pair trouvé :", n)
        break
else:
    print("aucun pair")
```

**Sortie attendue**

```text
aucun pair
```

Avec une liste contenant un pair, le `else` ne s'exécute pas.

## 4. La boucle `for`

`for` parcourt un iterable : chaîne, liste, tuple, ensemble, dictionnaire,
fichier, generator, `range`.

```python
# Exemple : La boucle for.
for lettre in "abc":
    print(lettre)

for fruit in ["pomme", "kiwi"]:
    print(fruit)
```

**Sortie attendue**

```text
a
b
c
pomme
kiwi
```

## 5. `range()`

`range(début, fin, pas)` génère une séquence de nombres, `fin` exclue.

```python
# Exemple : range().
print(list(range(3)))
print(list(range(2, 10, 3)))
print(list(range(5, 0, -2)))
```

**Sortie attendue**

```text
[0, 1, 2]
[2, 5, 8]
[5, 3, 1]
```

`range` utilise lazy evaluation : il ne crée pas la liste en mémoire.

```python
# Exemple : range().
grand = range(1_000_000_000)
print(len(grand))
```

**Sortie attendue**

```text
1000000000
```

## 6. Parcourir un dictionnaire

```python
# Exemple : Parcourir un dictionnaire.
d = {"a": 1, "b": 2}

for cle in d:
    print(cle)

for cle, valeur in d.items():
    print(cle, valeur)
```

**Sortie attendue**

```text
a
b
a 1
b 2
```

## 7. `enumerate()`

Pour obtenir l'indice et la valeur :

```python
# Exemple : enumerate().
fruits = ["pomme", "kiwi"]

for i, fruit in enumerate(fruits):
    print(i, fruit)

for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)
```

**Sortie attendue**

```text
0 pomme
1 kiwi
1 pomme
2 kiwi
```

Évitez `for i in range(len(liste))` quand `enumerate` suffit.

## 8. `zip()`

Parcourir plusieurs iterables en parallèle :

```python
# Exemple : zip().
noms = ["Alice", "Bob"]
ages = [30, 25]

for nom, age in zip(noms, ages):
    print(nom, age)
```

**Sortie attendue**

```text
Alice 30
Bob 25
```

`zip` s'arrête au plus court. Pour compléter, utilisez `zip_longest` du module
`itertools`.

## 9. `reversed()` et `sorted()`

```python
# Exemple : reversed() et sorted().
for x in reversed([1, 2, 3]):
    print(x)

for mot in sorted(["kiwi", "ananas"]):
    print(mot)
```

**Sortie attendue**

```text
3
2
1
ananas
kiwi
```

## 10. Boucles imbriquées

```python
# Exemple : Boucles imbriquées.
for i in range(2):
    for j in range(2):
        print(i, j)
```

**Sortie attendue**

```text
0 0
0 1
1 0
1 1
```

`break` ne sort que de la boucle interne. Pour arrêter aussi la boucle externe,
il faut le signaler explicitement. Deux solutions lisibles existent.

Avec un drapeau, c'est-à-dire une variable booléenne qui retient ce qui s'est
passé :

```python
trouve = False

for i in range(3):
    for j in range(3):
        if i * j == 4:
            trouve = True
            break          # sort de la boucle interne
    if trouve:
        break              # sort de la boucle externe

print(trouve)
```

**Sortie attendue**

```text
True
```

La première `break` quitte la boucle `j`, puis le `if trouve` placé dans la
boucle `i` déclenche la seconde `break`.

Avec une fonction et `return`, le code est souvent plus simple : `return` quitte
immédiatement toute la fonction, donc les deux boucles s'arrêtent.

```python
# Exemple : Boucles imbriquées.
def chercher():
    for i in range(3):
        for j in range(3):
            if i * j == 4:
                return i, j
    return None


print(chercher())
```

**Sortie attendue**

```text
(2, 2)
```

## 11. La variable de boucle persiste

Une boucle `for` ne crée pas une nouvelle portée en Python. La variable de boucle
est une variable ordinaire, définie dans la fonction ou le module courant. Elle
garde donc sa dernière valeur après la boucle :

```python
# Exemple : La variable de boucle persiste.
for x in range(3):
    pass

print(x)
```

**Sortie attendue**

```text
2
```

En C, une variable déclarée entre accolades `{ ... }` disparaît à la fin du bloc.
Python ne fonctionne pas comme cela : il n'y a pas d'accolades et la boucle `for`
ne crée pas de portée de bloc. C'est pourquoi `x` est encore accessible ici.

Conséquence : si la boucle ne s'exécute jamais, la variable peut ne pas exister.

```python
for jamais_visite in []:
    pass

# print(jamais_visite)  # NameError : la boucle n'a jamais tourné
```

Pour isoler une variable, placez la boucle dans une fonction. Une list comprehension a
aussi sa propre portée en Python 3 :

```python
carres = [z * z for z in range(3)]
print(carres)

# print(z)  # NameError : z est local à la list comprehension
```

**Sortie attendue**

```text
[0, 1, 4]
```

Une fonction crée une portée locale, mais une boucle `for` seule n'en crée pas.

## 12. Ne modifiez pas une liste pendant l'itération

Une boucle `for x in liste` parcourt la liste d'origine, pas une copie. Si vous
supprimez un élément, les suivants se décalent vers la gauche, mais l'indice
interne de la boucle continue d'avancer. Un élément peut donc être sauté.

Exemple qui semble fonctionner :

```python
# Exemple : Ne modifiez pas une liste pendant l'itération.
liste = [1, 2, 3, 4]
for x in liste:
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[1, 3]
```

Déroulé :

| Étape | Indice | Élément visité | Action | Liste après l'action |
|-------|--------|----------------|--------|----------------------|
| 1 | 0 | 1 | rien | [1, 2, 3, 4] |
| 2 | 1 | 2 | on retire 2 | [1, 3, 4] |
| 3 | 2 | 4 | on retire 4 | [1, 3] |

Après la suppression de 2, la liste devient [1, 3, 4]. Le 3 est passé à l'indice
1, mais la boucle passe directement à l'indice 2, qui contient 4 : le 3 a été
sauté. Ici le résultat final est correct, mais c'est lié aux positions des
éléments.

Avec une autre liste, le même code laisse un nombre pair :

```python
# Exemple : Ne modifiez pas une liste pendant l'itération.
liste = [2, 4, 6]
for x in liste:
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[4]
```

Le 4 n'a jamais été visité : après le retrait de 2, il est passé à l'indice 0,
puis la boucle a avancé à l'indice 1, qui contenait 6.

Pour un résultat fiable, parcourez une copie :

```python
# Exemple : Ne modifiez pas une liste pendant l'itération.
liste = [2, 4, 6]
for x in liste.copy():
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[]
```

Ou construisez une nouvelle liste avec une list comprehension, sans supprimer pendant
le parcours :

```python
# Exemple : Ne modifiez pas une liste pendant l'itération.
liste = [2, 4, 6]
liste = [x for x in liste if x % 2 != 0]
print(liste)
```

**Sortie attendue**

```text
[]
```

## 13. Boucle avec accumulateur

```python
# Exemple : Boucle avec accumulateur.
total = 0
for n in [1, 2, 3, 4]:
    total += n
print(total)
```

**Sortie attendue**

```text
10
```

`sum([1, 2, 3, 4])` fait la même chose plus clairement.

## 14. Boucle infinie contrôlée

```python
# Exemple : Boucle infinie contrôlée.
compteur = 0
while True:
    compteur += 1
    if compteur == 3:
        break
print(compteur)
```

**Sortie attendue**

```text
3
```

`while True` est acceptable si une condition de sortie claire existe.

## 15. `for` avec `else` et `break`

La clause `else` d'une boucle s'exécute seulement si la boucle se termine sans
`break`. Elle permet d'exprimer « je n'ai rien trouvé » sans variable drapeau.

Version avec un drapeau :

```python
# Exemple : for avec else et break.
nombres = [1, 3, 5]
trouve = False

for n in nombres:
    if n % 2 == 0:
        trouve = True
        break

if trouve:
    print("pair trouvé")
else:
    print("aucun pair")
```

**Sortie attendue**

```text
aucun pair
```

Version avec `for ... else` :

```python
# Exemple : for avec else et break.
nombres = [1, 3, 5]

for n in nombres:
    if n % 2 == 0:
        print("pair trouvé :", n)
        break
else:
    print("aucun pair")
```

**Sortie attendue**

```text
aucun pair
```

Le `else` appartient au `for`, pas au `if`. Il s'exécute uniquement si la boucle
n'a pas rencontré de `break`. Si un pair est trouvé, le `break` sort de la boucle
et le `else` est ignoré :

```python
# Exemple : for avec else et break.
nombres = [1, 4, 5]

for n in nombres:
    if n % 2 == 0:
        print("pair trouvé :", n)
        break
else:
    print("aucun pair")
```

**Sortie attendue**

```text
pair trouvé : 4
```

Dans une fonction, `return` est encore plus direct : il quitte immédiatement la
fonction, donc inutile d'utiliser un drapeau ou un `else`.

```python
# Exemple : for avec else et break.
def premier_pair(valeurs):
    for v in valeurs:
        if v % 2 == 0:
            return v
    return None


print(premier_pair([1, 3, 5]))
print(premier_pair([1, 4, 5]))
```

**Sortie attendue**

```text
None
4
```

Le `return None` final gère le cas où la boucle n'a rien trouvé.

## Projet — le distributeur

Le menu tourne jusqu'à ce que l'utilisateur choisisse de quitter.

```python
# Choix de l'utilisateur : "1" pour démarrer, "0" pour quitter.
choix = "1"

# Le menu tourne tant que l'utilisateur ne choisit pas "0".
while choix != "0":
    print("menu")
    choix = "0"  # simulation d'un choix de sortie

print("arrêt")
```

**Sortie attendue**

```text
menu
arrêt
```

Le stock se décrémente à chaque achat. Une boucle permet aussi de parcourir le
catalogue pour trouver un produit.

## Points clés

- `while` répète selon une condition ; `for` parcourt un iterable.
- `break` sort ; `continue` saute l'itération.
- Le `else` d'une boucle s'exécute si la boucle se termine sans `break`.
- `range` utilise lazy evaluation et accepte un pas négatif.
- `enumerate` et `zip` remplacent les indices manuels.
- La variable de boucle reste définie après la boucle.
- Ne modifiez pas une liste pendant son parcours.

## Exercices

1. Afficher les nombres pairs de 0 à 20 avec `range`.
2. Calculer la somme des chiffres d'un entier.
3. Chercher un élément dans une liste et afficher son indice avec `enumerate`.
4. Parcourir deux listes en parallèle avec `zip`.
5. Écrire une boucle `while` qui s'arrête sur une condition, puis la même avec
   `for` et `break`.
