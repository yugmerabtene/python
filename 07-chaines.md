# Chapitre 07 — Chaînes de caractères

## Objectifs

- Maîtriser indexation, slicing et immuabilité.
- Connaître les séquences d'échappement et les chaînes brutes.
- Utiliser les méthodes essentielles de `str`.
- Comprendre Unicode, encodage et comparaison.

---

## 1. Créer une chaîne

```python
# Exemple : Créer une chaîne.
a = "bonjour"
b = 'bonjour'
c = "l'apostrophe"
d = 'les "guillemets"'

print(a == b)
```

**Sortie attendue**

```text
True
```

Les guillemets simples et doubles sont équivalents. On choisit l'un ou l'autre
pour éviter d'échapper.

Chaîne multiligne :

```python
# Exemple : Créer une chaîne.
texte = """ligne 1
ligne 2"""
print(texte)
```

**Sortie attendue**

```text
ligne 1
ligne 2
```

## 2. Immuabilité

Une chaîne ne peut pas être modifiée après création :

```python
# Exemple : Immuabilité.
s = "abc"
s[0] = "X"
```

```text
TypeError: 'str' object does not support item assignment
```

Toute « modification » crée une nouvelle chaîne :

```python
s = "abc"
t = s.replace("a", "X")
print(s)   # abc
print(t)   # Xbc
```

## 3. Indexation

```python
# Exemple : Indexation.
s = "Python"
print(s[0])
print(s[5])
print(s[-1])
print(s[-2])
```

**Sortie attendue**

```text
P
n
n
o
```

Un indice hors bornes lève `IndexError`.

## 4. Slicing

Syntaxe : `sequence[début:fin:pas]`, avec `fin` exclue.

```python
# Exemple : Slicing.
s = "abcdef"
print(s[1:4])
print(s[:3])
print(s[3:])
print(s[:])
print(s[::2])
print(s[::-1])
```

**Sortie attendue**

```text
bcd
abc
def
abcdef
ace
fedcba
```

Le slicing ne lève pas d'`IndexError` hors bornes :

```python
# Exemple : Slicing.
print(s[10:20])
```

**Sortie attendue**

```text
```

(chaîne vide)

## 5. Concaténation et répétition

```python
# Exemple : Concaténation et répétition.
print("a" + "b")
print("ab" * 3)
```

**Sortie attendue**

```text
ab
ababab
```

Concaténation implicite de littéraux adjacents :

```python
# Exemple : Concaténation et répétition.
print("bon" "jour")
```

**Sortie attendue**

```text
bonjour
```

Attention, cela ne fonctionne pas avec des variables :

```python
# Exemple : Concaténation et répétition.
a = "bon"
b = "jour"
print(a b)
```

```text
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

## 6. Appartenance

```python
# Exemple : Appartenance.
print("n" in "Python")
print("z" in "Python")
print("th" not in "Python")
```

**Sortie attendue**

```text
True
False
False
```

## 7. Séquences d'échappement

| Séquence | Effet |
|----------|-------|
| `\n` | saut de ligne |
| `\t` | tabulation |
| `\\` | antislash |
| `\'` | apostrophe |
| `\"` | guillemet |
| `\u00e9` | caractère Unicode (é) |

```python
# Exemple : Séquences d'échappement.
print("ligne 1\nligne 2")
print("a\tb")
print("chemin : C:\\dossier")
print("\u00e9")
```

**Sortie attendue**

```text
ligne 1
ligne 2
a	b
chemin : C:\dossier
é
```

## 8. Chaînes brutes

Sous Windows, `"C:\nouveau"` contient `\n` et produit un saut de ligne. On
préfixe avec `r` pour désactiver les échappements :

```python
# Exemple : Chaînes brutes.
print("C:\nouveau")
print(r"C:\nouveau")
```

**Sortie attendue**

```text
C:
ouveau
C:\nouveau
```

Une chaîne brute ne peut pas se terminer par un antislash isolé.

## 9. Méthodes de casse

```python
# Exemple : Méthodes de casse.
s = "Hello World"
print(s.upper())
print(s.lower())
print(s.title())
print("hello".capitalize())
print("Straße".casefold())
```

**Sortie attendue**

```text
HELLO WORLD
hello world
Hello World
Hello
strasse
```

`casefold()` est plus agressif que `lower()` pour les comparaisons sans casse
(par exemple en allemand).

## 10. Suppression d'espaces

```python
# Exemple : Suppression d'espaces.
print("  bonjour  ".strip())
print("  bonjour  ".lstrip())
print("  bonjour  ".rstrip())
```

**Sortie attendue**

```text
bonjour
bonjour  
  bonjour
```

Les espaces à droite de `bonjour` sont conservés par `lstrip` (ligne 2), et ceux
à gauche par `rstrip` (ligne 3).

## 11. Remplacement

```python
# Exemple : Remplacement.
print("a-b-c".replace("-", "_"))
print("aaa".replace("a", "b", 2))
```

**Sortie attendue**

```text
a_b_c
bba
```

## 12. Découper et joindre

```python
# Exemple : Découper et joindre.
print("a,b,c".split(","))
print("a b  c".split())
print("ligne1\nligne2".splitlines())
print(",".join(["a", "b", "c"]))
```

**Sortie attendue**

```text
['a', 'b', 'c']
['a', 'b', 'c']
['ligne1', 'ligne2']
a,b,c
```

`split()` sans argument découpe sur tout espace et ignore les espaces
multiples. `join()` est l'inverse de `split()`.

## 13. Recherche

```python
# Exemple : Recherche.
s = "banana"
print(s.find("na"))
print(s.rfind("na"))
print(s.find("z"))
print(s.count("a"))
```

**Sortie attendue**

```text
2
4
-1
3
```

`find()` renvoie `-1` si absent. `index()` lève `ValueError` à la place :

```python
# Exemple : Recherche.
s.index("z")
```

```text
ValueError: substring not found
```

## 14. Tests de contenu

```python
# Exemple : Tests de contenu.
print("abc".isalpha())
print("123".isdigit())
print("a1".isalnum())
print("   ".isspace())
print("Hello".istitle())
print("hello".islower())
print("HELLO".isupper())
```

**Sortie attendue**

```text
True
True
True
True
True
True
True
```

## 15. Alignement et remplissage

```python
# Exemple : Alignement et remplissage.
print("abc".center(7, "-"))
print("abc".ljust(6, "."))
print("abc".rjust(6, "."))
print("42".zfill(5))
print("-42".zfill(5))
```

**Sortie attendue**

```text
--abc--
abc...
...abc
00042
-0042
```

## 16. Comparaison

Les chaînes se comparent caractère par caractère selon leur code Unicode :

```python
# Exemple : Comparaison.
print("abc" < "abd")
print("Z" < "a")
print("10" < "9")
```

**Sortie attendue**

```text
True
True
True
```

`"10" < "9"` est vrai car on compare des caractères, pas des nombres.

## 17. Unicode, encodage, décodage

```python
# Exemple : Unicode, encodage, décodage.
s = "café"
print(len(s))
print(len(s.encode("utf-8")))
print(s.encode("utf-8"))
print(s.encode("utf-8").decode("utf-8"))
```

**Sortie attendue**

```text
4
5
b'caf\xc3\xa9'
café
```

`len()` compte les caractères, pas les octets. `é` occupe deux octets en UTF-8.

`ord()` et `chr()` :

```python
# Exemple : Unicode, encodage, décodage.
print(ord("A"))
print(chr(97))
```

**Sortie attendue**

```text
65
a
```

## 18. Formatage rapide (aperçu)

```python
# Exemple : Formatage rapide (aperçu).
nom = "Alice"
age = 30
print(f"{nom} a {age} ans")
print("{} a {} ans".format(nom, age))
print("%s a %d ans" % (nom, age))
```

**Sortie attendue**

```text
Alice a 30 ans
Alice a 30 ans
Alice a 30 ans
```

Les trois styles existent. Les f-strings sont recommandées aujourd'hui. Le
chapitre 26 détaille les options.

## 19. Pièges classiques

1. `str + int` lève `TypeError`. Convertissez ou utilisez une f-string.
2. `s[0] = "x"` lève `TypeError` : les chaînes sont immuables.
3. `"C:\nouveau"` contient un saut de ligne. Utilisez `r"C:\nouveau"`.
4. `len()` compte les caractères Unicode, pas les octets.
5. `find()` renvoie `-1`, `index()` lève une exception.

## Points clés

- Les chaînes sont immuables et indexables.
- Le slicing accepte un pas, y compris négatif.
- `split()` et `join()` sont complémentaires.
- `find()` renvoie `-1` ; `index()` lève `ValueError`.
- Les chaînes brutes désactivent les échappements.
- `len()` compte les caractères, `encode()` produit des octets.

## Exercices

1. Inverser une chaîne avec le slicing.
2. Compter les occurrences d'une lettre dans une phrase.
3. Découper une phrase en mots puis la reconstruire avec `join`.
4. Mettre en majuscule la première lettre de chaque mot.
5. Détecter si une chaîne est un palindrome.
