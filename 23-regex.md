# Chapitre 23 — Expressions régulières

## Objectifs

- Écrire des motifs avec les métacaractères.
- Utiliser `search`, `match`, `fullmatch`, `findall`, `sub` et `split`.
- Exploiter les groupes, les options et le mode verbeux.
- Éviter les pièges de performance.

---

## 1. Importer et utiliser des chaînes brutes

```python
# Exemple : Importer et utiliser des chaînes brutes.
import re

texte = "Le prix est 12 euros"
resultat = re.search(r"\d+", texte)
print(resultat.group())
```

**Sortie attendue**

```text
12
```

Utilisez toujours des chaînes brutes `r"..."` pour les motifs : les antislashs
ne sont pas interprétés deux fois.

## 2. Métacaractères de base

| Motif | Sens |
|-------|------|
| `.` | n'importe quel caractère sauf le saut de ligne |
| `^` | début de chaîne (ou de ligne avec `MULTILINE`) |
| `$` | fin de chaîne (ou de ligne) |
| `*` | 0 ou plusieurs |
| `+` | 1 ou plusieurs |
| `?` | 0 ou 1 |
| `{m,n}` | entre `m` et `n` fois |
| `[...]` | classe de caractères |
| `\|` | alternative |
| `(...)` | groupe |
| `\d` | chiffre |
| `\D` | non-chiffre |
| `\w` | lettre, chiffre ou `_` |
| `\W` | non-mot |
| `\s` | espace |
| `\S` | non-espace |
| `\b` | frontière de mot |

```python
# Exemple : Métacaractères de base.
import re

print(re.findall(r"\d+", "a1 b22 c333"))
print(re.findall(r"\w+", "bonjour, monde!"))
print(re.findall(r"\bcat\b", "cat concat cat."))
```

**Sortie attendue**

```text
['1', '22', '333']
['bonjour', 'monde']
['cat', 'cat']
```

## 3. `match`, `search`, `fullmatch`

- `match` cherche **au début**.
- `search` cherche **n'importe où**.
- `fullmatch` exige que **toute** la chaîne corresponde.

```python
# Exemple : match, search, fullmatch.
import re

print(re.match(r"\d+", "123abc"))
print(re.match(r"\d+", "abc123"))
print(re.search(r"\d+", "abc123"))
print(re.fullmatch(r"\d+", "123"))
print(re.fullmatch(r"\d+", "123abc"))
```

**Sortie attendue**

```text
<re.Match object; span=(0, 3), match='123'>
None
<re.Match object; span=(3, 6), match='123'>
<re.Match object; span=(0, 3), match='123'>
None
```

La représentation d'un objet `Match` est stable, mais elle est destinée au
diagnostic, pas au parsing. Utilisez `.group()` pour récupérer la valeur.

## 4. `findall` et `finditer`

```python
# Exemple : findall et finditer.
import re

texte = "a1 b22 c333"

print(re.findall(r"\d+", texte))

for m in re.finditer(r"\d+", texte):
    print(m.group(), m.start(), m.end())
```

**Sortie attendue**

```text
['1', '22', '333']
1 1 2
22 4 6
333 8 11
```

Avec des groupes, `findall` renvoie les groupes :

```python
# Exemple : findall et finditer.
import re

print(re.findall(r"(\w)(\d+)", "a1 b22"))
```

**Sortie attendue**

```text
[('a', '1'), ('b', '22')]
```

## 5. Groupes nommés

```python
# Exemple : Groupes nommés.
import re

m = re.search(r"(?P<annee>\d{4})-(?P<mois>\d{2})", "date 2026-01")
print(m.group("annee"))
print(m.group("mois"))
print(m.groupdict())
```

**Sortie attendue**

```text
2026
01
{'annee': '2026', 'mois': '01'}
```

## 6. Remplacer et découper

```python
import re

print(re.sub(r"\d+", "#", "a1 b22 c333"))
print(re.sub(r"\d+", "#", "a1 b22", count=1))
print(re.split(r"\s+", "a  b   c"))
```

**Sortie attendue**

```text
a# b# c#
a# b22
['a', 'b', 'c']
```

`sub` accepte une chaîne ou une fonction :

```python
# Exemple : Remplacer et découper.
import re

print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b22"))
```

**Sortie attendue**

```text
a2 b44
```

## 7. Greedy et non-greedy

Par défaut, les quantificateurs sont **gourmands** : ils prennent le plus
possible. Ajoutez `?` pour être minimal.

```python
# Exemple : Greedy et non-greedy.
import re

texte = "<a><b>"
print(re.findall(r"<.*>", texte))
print(re.findall(r"<.*?>", texte))
```

**Sortie attendue**

```text
['<a><b>']
['<a>', '<b>']
```

## 8. Options (flags)

```python
# Exemple : Options (flags).
import re

print(re.findall(r"python", "Python python", re.IGNORECASE))
print(re.search(r"^b", "a\nb", re.MULTILINE))
```

**Sortie attendue**

```text
['Python', 'python']
<re.Match object; span=(2, 3), match='b'>
```

Options courantes :

| Option | Effet |
|--------|-------|
| `re.IGNORECASE` / `re.I` | ignore la casse |
| `re.MULTILINE` / `re.M` | `^` et `$` par ligne |
| `re.DOTALL` / `re.S` | `.` inclut le saut de ligne |
| `re.VERBOSE` / `re.X` | espaces et commentaires dans le motif |

## 9. Mode verbeux

```python
import re

motif = re.compile(
    r"""
    (?P<annee>\d{4})   # année
    -
    (?P<mois>\d{2})    # mois
    -
    (?P<jour>\d{2})    # jour
    """,
    re.VERBOSE,
)

m = motif.search("2026-01-15")
print(m.groupdict())
```

**Sortie attendue**

```text
{'annee': '2026', 'mois': '01', 'jour': '15'}
```

## 10. Compiler un motif

Si le même motif sert souvent, compilez-le :

```python
# Exemple : Compiler un motif.
import re

motif = re.compile(r"\d+")
print(motif.findall("a1 b2"))
```

**Sortie attendue**

```text
['1', '2']
```

Python met déjà en cache les motifs récents, mais `compile` clarifie le code.

## 11. Assertions (lookaround)

```python
# Exemple : Assertions (lookaround).
import re

print(re.findall(r"\d+(?= €)", "10 € 20 $ 30 €"))
print(re.findall(r"(?<=\$)\d+", "10 € $20 $30"))
```

**Sortie attendue**

```text
['10', '30']
['20', '30']
```

- `(?=...)` : suivi par.
- `(?!...)` : non suivi par.
- `(?<=...)` : précédé par.
- `(?<!...)` : non précédé par.

## 12. Échapper un texte littéral

```python
# Exemple : Échapper un texte littéral.
import re

print(re.escape("a.b*c"))
```

**Sortie attendue**

```text
a\.b\*c
```

Utilisez `re.escape` quand le motif vient d'une saisie utilisateur.

## 13. Pièges

1. `match` n'ancre qu'au début ; `search` cherche partout.
2. Les quantificateurs sont gourmands par défaut.
3. Sans chaîne brute, `\d` peut être mal interprété.
4. Un motif trop permissif provoque des correspondances inattendues.
5. Certains motifs provoquent un retour arrière catastrophique sur de longues
   entrées. Préférez des motifs précis.
6. Ne validez pas une adresse e-mail ou un numéro avec une expression trop
   naïve.

## 14. Mise en pratique

Extraire les prix en euros d'un ticket :

```python
import re

ticket = "Café 1.50 €, Snack 2 €, Eau 0.80 €"
# Cherche les nombres suivis de " €" : 1.50, 2 et 0.80.
print(re.findall(r"\d+(?:[.,]\d+)?(?= €)", ticket))
```

**Sortie attendue**

```text
['1.50', '2', '0.80']
```

## Points clés

- Utilisez des chaînes brutes pour les motifs.
- `search` cherche partout, `match` au début, `fullmatch` sur toute la chaîne.
- Les groupes nommés rendent les résultats lisibles.
- `sub` remplace, `split` découpe.
- Les quantificateurs sont gourmands ; `?` les rend minimaux.
- Compilez les motifs réutilisés.
- `re.escape` protège les textes littéraux.

## Exercices

1. Extraire toutes les dates au format `AAAA-MM-JJ` d'un texte.
2. Remplacer les espaces multiples par un seul.
3. Extraire les noms d'utilisateur d'adresses e-mail.
4. Transformer les prix `1.5` en `1,50`.
5. Écrire un motif qui trouve les mots contenant un chiffre.
