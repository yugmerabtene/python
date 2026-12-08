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

`for` parcourt un itérable : chaîne, liste, tuple, ensemble, dictionnaire,
fichier, générateur, `range`.

```python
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

`range` est paresseux : il ne crée pas la liste en mémoire.

```python
grand = range(1_000_000_000)
print(len(grand))
```

**Sortie attendue**

```text
1000000000
```

## 6. Parcourir un dictionnaire

```python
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

Parcourir plusieurs itérables en parallèle :

```python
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

`break` ne sort que de la boucle interne. Pour sortir des deux, utilisez un
drapeau ou une fonction avec `return`.

## 11. La variable de boucle persiste

En Python, la variable de boucle reste définie après la boucle :

```python
for x in range(3):
    pass

print(x)
```

**Sortie attendue**

```text
2
```

Ce n'est pas une portée de bloc comme en C.

## 12. Ne modifiez pas une liste pendant l'itération

```python
liste = [1, 2, 3, 4]
for x in liste:
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

Le résultat est imprévisible. Parcourez une copie :

```python
liste = [1, 2, 3, 4]
for x in liste.copy():
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[1, 3]
```

Ou construisez une nouvelle liste avec une compréhension.

## 13. Boucle avec accumulateur

```python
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

```python
def premier_pair(valeurs):
    for v in valeurs:
        if v % 2 == 0:
            return v
    return None
```

Pour chercher sans `return`, la clause `else` évite un drapeau.

## Projet — le distributeur

Le menu tourne jusqu'à ce que l'utilisateur choisisse de quitter.

```python
choix = "1"
while choix != "0":
    print("menu")
    choix = "0"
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

- `while` répète selon une condition ; `for` parcourt un itérable.
- `break` sort ; `continue` saute l'itération.
- Le `else` d'une boucle s'exécute sans `break`.
- `range` est paresseux et accepte un pas négatif.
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
