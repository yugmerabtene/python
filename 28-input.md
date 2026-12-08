# Chapitre 28 — Saisie utilisateur (`input`)

## Objectifs

- Lire une saisie utilisateur et la convertir.
- Valider une entrée sans faire planter le programme.
- Gérer les interruptions et les fins de flux.
- Éviter les usages dangereux.

---

## 1. `input` renvoie une chaîne

```python
# Exemple : input renvoie une chaîne.
nom = input("Votre nom : ")
print("Bonjour", nom)
```

Exemple de session :

```text
Votre nom : Alice
Bonjour Alice
```

La valeur saisie est **toujours** une chaîne, même si l'utilisateur tape un
nombre.

```python
# Exemple : input renvoie une chaîne.
age = input("Votre âge : ")
print(type(age))
```

```text
<class 'str'>
```

## 2. Convertir

```python
# Exemple : Convertir.
age = int(input("Votre âge : "))
print(age + 1)
```

Si l'utilisateur entre autre chose qu'un entier, le programme lève `ValueError`.

## 3. Valider avec une boucle

```python
# Exemple : Valider avec une boucle.
def demander_entier(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entier attendu, réessayez.")


age = demander_entier("Votre âge : ")
print("âge :", age)
```

Exemple de session :

```text
Votre âge : abc
Entier attendu, réessayez.
Votre âge : 30
âge : 30
```

## 4. Plusieurs valeurs

```python
# Exemple : Plusieurs valeurs.
a, b = input("Deux nombres séparés par un espace : ").split()
print(int(a) + int(b))
```

```text
Deux nombres séparés par un espace : 3 4
7
```

Pour une liste de nombres :

```python
# Exemple : Plusieurs valeurs.
valeurs = [int(x) for x in input("Nombres : ").split(",")]
print(sum(valeurs))
```

```text
Nombres : 1,2,3
6
```

## 5. Oui / non

```python
# Exemple : Oui / non.
def demander_oui_non(prompt):
    while True:
        reponse = input(prompt).strip().lower()
        if reponse in ("o", "oui"):
            return True
        if reponse in ("n", "non"):
            return False
        print("Répondez par oui ou non.")


if demander_oui_non("Continuer ? (oui/non) "):
    print("suite")
else:
    print("arrêt")
```

## 6. Fin de flux et interruption

- `EOFError` : plus d'entrée disponible (par exemple dans un script sans terminal).
- `KeyboardInterrupt` : `Ctrl+C`.

```python
# Exemple : Fin de flux et interruption.
try:
    nom = input("Votre nom : ")
except EOFError:
    print("aucune entrée")
except KeyboardInterrupt:
    print("\ninterrompu")
```

Dans un script automatisé, fiez-vous aux arguments de la ligne de commande plutôt
qu'à `input`.

## 7. Entrées non interactives

Pour les tests, simulez l'entrée en redirigeant un fichier :

```bash
python script.py < entrees.txt
```

Ou concevez les fonctions pour recevoir les valeurs en paramètres, ce qui les
rend testables sans terminal.

## 8. Sécurité : jamais `eval`

```python
# DANGEREUX : n'exécutez jamais une saisie utilisateur
# valeur = eval(input("Expression : "))
```

`eval` exécute du code arbitraire. Utilisez `int`, `float` ou un analyseur
explicite.

```python
# Exemple : Sécurité : jamais eval.
texte = input("Nombre : ")
nombre = float(texte)
```

## 9. Afficher un prompt clair

- Indiquez le format attendu : `"(oui/non)"`, `"en euros"`.
- Terminez par un espace pour que la saisie ne colle pas au texte.
- Évitez les prompts trop longs.

## 10. Mise en pratique

```python
def demander_montant():
    # Boucle jusqu'à obtenir un nombre positif.
    while True:
        try:
            euros = float(input("Montant en euros : "))
        except ValueError:
            print("Nombre attendu.")
            continue
        if euros <= 0:
            print("Le montant doit être positif.")
            continue
        # Conversion en centimes pour éviter les flottants.
        return round(euros * 100)


centimes = demander_montant()
print("centimes :", centimes)
```

```text
Montant en euros : 1.50
centimes : 150
```

## Points clés

- `input` renvoie toujours une chaîne.
- Convertissez avec `int` ou `float`, et gérez `ValueError`.
- Une boucle `while True` permet de redemander.
- `strip()` nettoie les espaces autour de la saisie.
- `EOFError` et `KeyboardInterrupt` se traitent séparément.
- N'utilisez jamais `eval` sur une saisie.

## Exercices

1. Demander un nom et l'afficher en majuscules.
2. Demander deux entiers et afficher leur somme.
3. Redemander un nombre jusqu'à obtenir une valeur positive.
4. Demander une réponse oui/non valide.
5. Lire une liste de nombres séparés par des virgules.
