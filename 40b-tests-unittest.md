# Chapitre 40b — Tester son code avec `unittest`

## Objectifs

- Comprendre à quoi servent les tests automatiques.
- Utiliser `unittest`, l'outil de tests **natif** de Python.
- Écrire des classes `TestCase` et des méthodes `test_*`.
- Connaître les assertions principales.
- Tester les cas normaux, les cas limites et les exceptions.
- Tester la persistance JSON avec des fichiers temporaires.
- Lancer les tests et lire le résultat.

---

## 1. Pourquoi écrire des tests

Un test automatique est un petit programme qui vérifie qu'une fonction se
comporte comme prévu. Il apporte trois choses :

1. **Confiance** : on sait si le code fonctionne sans tout retester à la main.
2. **Non-régression** : après une modification, les tests signalent ce qui casse.
3. **Documentation** : un test montre un exemple d'utilisation correct.

Un test manuel (« je lance et je regarde ») ne se rejoue pas tout seul. Un test
automatique se relance en une commande, autant de fois que nécessaire.

> Règle : un test vérifie **un seul comportement** et s'exécute **seul**, sans
> dépendre de l'ordre des autres tests.

---

## 2. L'outil : `unittest`

`unittest` est livré avec Python : aucune installation. C'est l'outil de tests
utilisé dans ce cours.

`pytest` est très populaire aussi, mais c'est une bibliothèque externe à
installer ; ce cours reste sur `unittest`, la bibliothèque standard.

Conventions :

- fichier de test nommé `test_*.py` ;
- classe héritant de `unittest.TestCase` ;
- méthodes dont le nom commence par `test` (par convention `test_`) ;
- assertions via `self.assert...`.

---

## 3. Le module d'exemple : une caisse

Pour apprendre sans dévoiler l'examen, on utilise une **caisse** de commerce :
on calcule le total d'une ligne (prix × quantité), on applique une remise et on
formate un montant en euros. C'est le même genre de logique que le distributeur
(montants en centimes, validations, refus), mais ce n'est pas le programme de
l'examen.

Fichier `caisse.py` :

```python
def total_ligne(prix, quantite):
    if prix < 0:
        raise ValueError("prix négatif")
    if quantite <= 0:
        raise ValueError("quantité invalide")
    return prix * quantite


def appliquer_remise(total, pourcentage):
    if not 0 <= pourcentage <= 100:
        raise ValueError("pourcentage invalide")
    return total - total * pourcentage // 100


def formater(centimes):
    euros, cents = divmod(centimes, 100)
    return f"{euros},{cents:02d} €"
```

Ces fonctions sont **pures** : elles reçoivent des valeurs et renvoient un
résultat, sans modifier l'extérieur. C'est facile à tester.

---

## 4. Premier test

Fichier `test_caisse.py`, version minimale :

```python
import unittest

import caisse


class TestTotalLigne(unittest.TestCase):
    def test_total_normal(self):
        self.assertEqual(caisse.total_ligne(150, 2), 300)

    def test_quantite_invalide(self):
        with self.assertRaisesRegex(ValueError, "quantité invalide"):
            caisse.total_ligne(150, 0)
```

Exécution :

```bash
python3 -m unittest -v test_caisse
```

**Sortie attendue**

```text
test_quantite_invalide (test_caisse.TestTotalLigne.test_quantite_invalide) ... ok
test_total_normal (test_caisse.TestTotalLigne.test_total_normal) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Lecture :

- `-v` (verbose) affiche chaque test ;
- `ok` signifie que l'assertion est passée ;
- `Ran 2 tests` récapitule le nombre de tests ;
- `OK` confirme que tout est vert.

---

## 5. Anatomie d'une classe de test

```python
import unittest

import caisse


class TestTotalLigne(unittest.TestCase):
    def test_total_normal(self):
        self.assertEqual(caisse.total_ligne(150, 2), 300)
```

| Élément | Rôle |
|---------|------|
| `class ...(unittest.TestCase)` | regroupe des tests liés |
| `def test_...` | un test ; nom préfixé par `test` |
| `self.assertEqual(obtenu, attendu)` | vérifie l'égalité |

Un test suit souvent trois étapes, dites **arrange / act / assert** :

```python
def test_remise(self):
    total = 1000                                   # arrange : préparer
    resultat = caisse.appliquer_remise(total, 10)  # act : agir
    self.assertEqual(resultat, 900)                # assert : vérifier
```

---

## 6. Les assertions utiles

| Assertion | Vérifie que… |
|-----------|--------------|
| `assertEqual(a, b)` | `a == b` |
| `assertNotEqual(a, b)` | `a != b` |
| `assertTrue(x)` / `assertFalse(x)` | `x` est vrai / faux |
| `assertIn(a, b)` | `a` est dans `b` |
| `assertIsNone(x)` / `assertIsNotNone(x)` | `x` vaut `None` / non |
| `assertRaises(Erreur)` | le code lève `Erreur` |
| `assertRaisesRegex(Erreur, "motif")` | lève `Erreur` avec un message qui contient le motif |

`assertRaises` s'utilise avec `with` :

```python
with self.assertRaises(ValueError):
    caisse.appliquer_remise(1000, 150)
```

`assertRaisesRegex` vérifie en plus le message, ce qui évite qu'une autre erreur
passe pour la bonne :

```python
with self.assertRaisesRegex(ValueError, "pourcentage invalide"):
    caisse.appliquer_remise(1000, 150)
```

---

## 7. Tester les cas limites et les refus

Un bon test ne se contente pas du cas idéal. Il vérifie aussi :

- les **valeurs limites** (`0`, valeur négative, égalité) ;
- les **refus** : la bonne exception, avec le bon message ;
- l'**absence d'effet** : après un refus, rien ne doit avoir changé.

Fichier complet `test_caisse.py` :

```python
import unittest

import caisse


class TestTotalLigne(unittest.TestCase):
    def test_total_normal(self):
        self.assertEqual(caisse.total_ligne(150, 2), 300)

    def test_quantite_invalide(self):
        with self.assertRaisesRegex(ValueError, "quantité invalide"):
            caisse.total_ligne(150, 0)


class TestRemise(unittest.TestCase):
    def test_remise(self):
        self.assertEqual(caisse.appliquer_remise(1000, 10), 900)

    def test_pourcentage_invalide(self):
        with self.assertRaisesRegex(ValueError, "pourcentage invalide"):
            caisse.appliquer_remise(1000, 150)

    def test_total_inchange_apres_refus(self):
        total = 1000
        with self.assertRaises(ValueError):
            caisse.appliquer_remise(total, 150)
        self.assertEqual(total, 1000)


class TestFormater(unittest.TestCase):
    def test_formater(self):
        self.assertEqual(caisse.formater(150), "1,50 €")
        self.assertEqual(caisse.formater(50), "0,50 €")
```

**Sortie attendue**

```text
test_formater (test_caisse.TestFormater.test_formater) ... ok
test_pourcentage_invalide (test_caisse.TestRemise.test_pourcentage_invalide) ... ok
test_remise (test_caisse.TestRemise.test_remise) ... ok
test_total_inchange_apres_refus (test_caisse.TestRemise.test_total_inchange_apres_refus) ... ok
test_quantite_invalide (test_caisse.TestTotalLigne.test_quantite_invalide) ... ok
test_total_normal (test_caisse.TestTotalLigne.test_total_normal) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
```

Le test `test_total_inchange_apres_refus` illustre une idée importante : après
une opération refusée, on vérifie que **l'état n'a pas bougé**. C'est le même
réflexe que pour un achat refusé dans un distributeur.

---

## 8. Tester la persistance JSON

Pour tester une sauvegarde, on ne veut pas abîmer les vrais fichiers. On utilise
`tempfile.TemporaryDirectory`, qui crée un dossier temporaire supprimé
automatiquement à la fin.

Fichier `carnet.py` :

```python
import json
from pathlib import Path


def sauvegarder(data, chemin):
    with Path(chemin).open("w", encoding="utf-8") as fichier:
        json.dump(data, fichier, ensure_ascii=False, indent=2)
        fichier.write("\n")


def charger(chemin):
    chemin = Path(chemin)
    if not chemin.exists():
        return {}
    with chemin.open(encoding="utf-8") as fichier:
        return json.load(fichier)
```

Fichier `test_carnet.py` :

```python
import tempfile
import unittest
from pathlib import Path

import carnet


class TestCarnet(unittest.TestCase):
    def test_aller_retour(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "etat.json"
            data = {"total": 900, "lignes": ["crêpe", "cidre"]}

            carnet.sauvegarder(data, chemin)
            recharge = carnet.charger(chemin)

            self.assertEqual(recharge, data)

    def test_fichier_absent(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "absent.json"
            self.assertEqual(carnet.charger(chemin), {})
```

**Sortie attendue**

```text
test_aller_retour (test_carnet.TestCarnet.test_aller_retour) ... ok
test_fichier_absent (test_carnet.TestCarnet.test_fichier_absent) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```

Le test « aller-retour » sauvegarde puis recharge et compare : c'est exactement
la vérification d'un redémarrage.

---

## 9. Lancer les tests

Depuis le dossier qui contient les fichiers :

| Commande | Effet |
|----------|-------|
| `python3 -m unittest test_caisse` | lance un fichier de test |
| `python3 -m unittest -v test_caisse` | idem, détaillé |
| `python3 -m unittest discover -v` | découvre tous les `test_*.py` |
| `python3 test_caisse.py` | lance si `unittest.main()` est en bas |

Pour exécuter directement un fichier, ajouter :

```python
if __name__ == "__main__":
    unittest.main()
```

**Sortie attendue** de `python3 -m unittest discover -v` :

```text
test_formater (test_caisse.TestFormater.test_formater) ... ok
test_pourcentage_invalide (test_caisse.TestRemise.test_pourcentage_invalide) ... ok
test_remise (test_caisse.TestRemise.test_remise) ... ok
test_total_inchange_apres_refus (test_caisse.TestRemise.test_total_inchange_apres_refus) ... ok
test_quantite_invalide (test_caisse.TestTotalLigne.test_quantite_invalide) ... ok
test_total_normal (test_caisse.TestTotalLigne.test_total_normal) ... ok
test_aller_retour (test_carnet.TestCarnet.test_aller_retour) ... ok
test_fichier_absent (test_carnet.TestCarnet.test_fichier_absent) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s

OK
```

`discover` travaille par défaut depuis le dossier courant et cherche les fichiers
`test*.py`. C'est pratique pour lancer toute la suite d'un coup.

---

## 10. Isoler les tests avec `setUp`

Si plusieurs tests partagent un même état, on le recrée avant chacun avec
`setUp`. Chaque test repart propre, quel que soit l'ordre d'exécution.

```python
class TestRemiseAvecSetUp(unittest.TestCase):
    def setUp(self):
        self.total = 1000

    def test_remise_dix(self):
        self.assertEqual(caisse.appliquer_remise(self.total, 10), 900)

    def test_remise_zero(self):
        self.assertEqual(caisse.appliquer_remise(self.total, 0), 1000)
```

`setUp` s'exécute **avant chaque** méthode `test_*`. Pour nettoyer après, il
existe `tearDown`.

Avec une structure de données (un dictionnaire par exemple), `setUp` évite de la
recopier dans chaque test :

```python
class TestEtat(unittest.TestCase):
    def setUp(self):
        self.etat = {"total": 900, "lignes": ["crêpe"]}

    def test_etat_neuf(self):
        self.assertEqual(self.etat["total"], 900)
```

---

## 11. Bonnes pratiques

- **Un comportement par test** : un test qui échoue doit indiquer quoi est cassé.
- **Nom explicite** : `test_refus_si_pourcentage_invalide` vaut mieux que `test_1`.
- **Tester aussi les refus** : bonne exception, bon message, état inchangé.
- **Tests indépendants** : ne jamais dépendre de l'ordre d'exécution.
- **Déterministes** : pas d'heure réelle, pas de hasard, pas de réseau.
- **Fichiers temporaires** : `tempfile`, jamais les vraies données.
- **Comparer des valeurs**, pas la sortie de `print` : testez ce que la fonction
  renvoie.

---

## 12. Pièges fréquents

| Piège | Conséquence | Solution |
|-------|-------------|----------|
| Méthode mal nommée (ex. `verifier_total`) | jamais exécutée | préfixer par `test` |
| Ordre des tests supposé | échecs aléatoires | `setUp` + tests indépendants |
| Écrire dans le vrai fichier JSON | données du cours abîmées | `tempfile.TemporaryDirectory` |
| Attraper n'importe quelle erreur | faux positif | `assertRaisesRegex` avec le message |
| Tester la sortie `print` | fragile | retourner des valeurs et les tester |
| Un seul gros test | diagnostic difficile | plusieurs tests ciblés |

---

## Exercices

1. Écrire `test_formater` qui vérifie `0 → "0,00 €"`, `99 → "0,99 €"` et
   `305 → "3,05 €"`.
2. Tester `total_ligne` avec un prix négatif et vérifier le message exact.
3. Écrire une fonction `total_panier(lignes)` qui additionne les
   `total_ligne(prix, quantite)` de chaque ligne d'un panier, puis la tester
   avec `assertEqual`.
4. Écrire un module `journal.py` qui sauvegarde une liste d'achats en JSON,
   puis tester l'aller-retour avec `tempfile`.
5. Provoquer volontairement un échec (attendu faux) et lire le message de
   `unittest` : il indique la valeur obtenue et la valeur attendue.

---

## Ce qu'il faut retenir

- `unittest` est natif, sans installation, et suffit à tester le projet.
- Un fichier `test_*.py`, une classe `TestCase`, des méthodes `test_*`.
- `assertEqual` pour les valeurs, `assertRaisesRegex` pour les refus.
- `setUp` recrée un état neuf avant chaque test ; `tempfile` isole les fichiers.
- Tester les cas limites et vérifier qu'un refus ne modifie pas l'état.
- Lancer avec `python3 -m unittest discover -v` et viser `OK`.
