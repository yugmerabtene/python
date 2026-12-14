# Fiche de révision — Notions Python essentielles

Synthèse des notions à maîtriser pour écrire un petit programme procédural en
ligne de commande et le tester.

Cette fiche ne contient **aucune solution d'exercice** : elle décrit ce qu'il
faut comprendre, savoir expliquer et savoir refaire seul.

> Le but n'est pas de recopier du code, mais d'être capable de l'écrire, de le
> tester et de justifier chaque choix.

---

## 1. Compétences visées

| Compétence | Ce que tu dois savoir faire | Où réviser |
|---|---|---|
| Lire un cahier des charges | Repérer les données, les actions et les formats attendus | — |
| Modéliser | Choisir un dictionnaire de tuples pour une petite base de données | [Tuples](10-tuplets.md), [Dictionnaires](12-dictionnaires.md) |
| Afficher | Produire un texte au format imposé, sans faute | [Chaînes](07-chaines.md), [Formatage](26-formatage-chaines.md) |
| Décider | Comparer deux valeurs et gérer plusieurs issues | [Booléens](08-booleens-operateurs.md), [if/else](13-if-else.md) |
| Répéter | Faire tourner une boucle jusqu'à une condition d'arrêt | [Boucles](15-boucles.md) |
| Aiguiller | Utiliser `match`/`case` avec un cas par défaut | [`match`](14-match.md) |
| Structurer | Écrire des fonctions avec paramètres et valeur de retour | [Fonctions](16-fonctions.md) |
| Documenter | Écrire un bloc de conception et des docstrings utiles | [Commentaires](03-syntaxe-sortie-commentaires.md), [Fonctions](16-fonctions.md) |
| Saisir | Récupérer une entrée utilisateur sous forme de texte | [`input`](28-input.md) |
| Tester | Écrire des tests `unittest` et les lancer | [`unittest`](40b-tests-unittest.md) |

---

## 2. Périmètre des connaissances

### Indispensable

- variables et types de base : entier, chaîne, booléen, `None` ;
- dictionnaire avec clés chaînes ;
- tuple et décomposition ;
- mise en forme de texte ;
- conditions et comparaisons ;
- boucle avec arrêt ;
- `match`/`case` et cas par défaut ;
- fonctions, paramètres, `return`, portée locale ;
- constante au niveau du module ;
- protection du point d'entrée ;
- `input` et `print` ;
- commentaires, docstrings et annotations ;
- tests `unittest`, assertions et capture de sortie.

### Non nécessaire pour ce périmètre

- classes dans le programme principal ;
- héritage et polymorphisme ;
- fichiers et JSON ;
- ensembles ;
- expressions régulières ;
- dates, mathématiques avancées ;
- frameworks et bibliothèques externes.

Ces notions existent dans le cours, mais elles ne sont pas utiles pour ce
périmètre. Ne perds pas de temps à les réviser ici.

---

## 3. Les notions, une par une

### 3.1 Variables et types

**À réviser :** [`04-variables.md`](04-variables.md), [`05-types-de-donnees.md`](05-types-de-donnees.md).

Tu dois savoir :

- expliquer qu'une variable est un nom associé à une valeur ;
- distinguer entier, chaîne, booléen et `None` ;
- expliquer pourquoi on préfère des entiers pour les valeurs qui ne doivent pas
  subir d'arrondi ;
- expliquer pourquoi une saisie utilisateur est une **chaîne** ;
- distinguer l'affectation de la comparaison.

Questions de contrôle :

- Pourquoi éviter les nombres à virgule pour certaines valeurs ?
- Pourquoi la saisie `"1"` n'est-elle pas le nombre `1` ?
- Que vaut une fonction qui ne renvoie rien ?

### 3.2 Dictionnaire

**À réviser :** [`12-dictionnaires.md`](12-dictionnaires.md).

Un dictionnaire associe des clés à des valeurs. Une clé peut pointer vers un
tuple qui regroupe plusieurs informations liées.

Tu dois savoir :

- créer un dictionnaire à clés chaînes ;
- accéder à une valeur à partir d'une clé ;
- parcourir les paires clé/valeur ;
- expliquer pourquoi les clés sont des chaînes ;
- dire ce qui se passe si la clé est absente ;
- expliquer pourquoi des informations liées sont regroupées dans un tuple.

Point de vigilance : ne confonds pas la clé chaîne avec un entier.

### 3.3 Tuple et décomposition

**À réviser :** [`10-tuplets.md`](10-tuplets.md).

Tu dois savoir :

- lire les éléments d'un tuple ;
- décomposer un tuple en plusieurs variables ;
- expliquer pourquoi un tuple convient à un groupe fixe de valeurs ;
- reconnaître une décomposition imbriquée lors du parcours d'un dictionnaire.

### 3.4 Mise en forme du texte

**À réviser :** [`07-chaines.md`](07-chaines.md), [`26-formatage-chaines.md`](26-formatage-chaines.md).

Tu dois savoir :

- insérer des valeurs dans un texte ;
- respecter un format imposé au caractère près ;
- repérer les espaces, les parenthèses, les deux-points et le pluriel ;
- afficher une ligne par entrée ;
- afficher une valeur, un message de succès, un refus et un total.

Tu dois aussi savoir **recopier exactement** les textes demandés : une faute de
frappe peut coûter des points.

### 3.5 Conditions

**À réviser :** [`08-booleens-operateurs.md`](08-booleens-operateurs.md), [`13-if-else.md`](13-if-else.md).

Tu dois savoir :

- comparer deux entiers ;
- exécuter une action si une condition est vraie, une autre sinon ;
- expliquer les deux issues d'une comparaison ;
- prévoir la valeur restante dans chaque cas ;
- vérifier qu'un refus ne modifie jamais la valeur de départ.

### 3.6 Boucles

**À réviser :** [`15-boucles.md`](15-boucles.md).

Tu dois savoir :

- répéter un bloc tant qu'une condition est vraie ;
- créer une boucle volontairement infinie et l'interrompre ;
- utiliser `break` pour sortir ;
- expliquer pourquoi un affichage doit réapparaître après chaque action ;
- repérer le risque de boucle infinie si l'arrêt est oublié.

### 3.7 `match`/`case`

**À réviser :** [`14-match.md`](14-match.md).

Tu dois savoir :

- comparer une valeur à plusieurs motifs ;
- écrire un cas pour chaque option ;
- écrire le cas par défaut avec `_` ;
- expliquer l'ordre d'évaluation des cas ;
- savoir que les motifs sont souvent des chaînes ;
- savoir que `match`/`case` existe depuis Python 3.10.

Le cas par défaut attrape tout ce qui n'est pas reconnu : c'est lui qui gère une
entrée invalide.

### 3.8 Fonctions

**À réviser :** [`16-fonctions.md`](16-fonctions.md).

Tu dois savoir :

- définir une fonction avec des paramètres ;
- renvoyer une valeur avec `return` ;
- distinguer une fonction qui **affiche** d'une fonction qui **renvoie** ;
- expliquer qu'une variable créée dans une fonction est locale ;
- récupérer le résultat d'une fonction pour mettre à jour une valeur ;
- respecter les noms et l'ordre des paramètres imposés ;
- expliquer pourquoi un programme peut rester procédural, sans classe.

Erreur classique : appeler une fonction qui renvoie une valeur sans récupérer
cette valeur. Le résultat est perdu et la valeur extérieure ne change pas.

### 3.9 Module, constante et point d'entrée

**À réviser :** [`19-modules.md`](19-modules.md).

Tu dois savoir :

- placer une constante au niveau du module pour qu'elle soit importable ;
- expliquer l'intérêt d'un import dans un fichier de test ;
- expliquer le rôle de la condition `if __name__ == "__main__":` ;
- dire pourquoi le programme principal ne doit pas se lancer pendant les tests.

Sans cette protection, importer le module lancerait le programme et bloquerait
les tests.

### 3.10 Documentation

**À réviser :** [`03-syntaxe-sortie-commentaires.md`](03-syntaxe-sortie-commentaires.md), [`16-fonctions.md`](16-fonctions.md).

Trois niveaux à distinguer :

1. **Commentaire** : explique un choix, ignoré par Python.
2. **Docstring de module** : phrase en tête de fichier qui décrit le programme.
3. **Docstring de fonction** : décrit le rôle, les paramètres et le retour.

Tu dois savoir :

- écrire un bloc de conception avant le code ;
- décrire les données, les règles et le découpage ;
- documenter chaque fonction ;
- utiliser les annotations de type ;
- distinguer un commentaire utile d'un commentaire inutile.

Le bloc de conception répond à : quelles données, quelles règles, quel découpage,
quel style de programmation.

### 3.11 Saisie utilisateur

**À réviser :** [`28-input.md`](28-input.md).

Tu dois savoir :

- expliquer que la saisie est toujours une chaîne ;
- comparer la saisie aux motifs d'un `match`/`case` ;
- afficher une invite claire ;
- éviter de convertir une saisie sans vérification ;
- expliquer pourquoi on ne fait pas d'arithmétique directement sur la saisie.

### 3.12 Tests avec `unittest`

**À réviser :** [`40b-tests-unittest.md`](40b-tests-unittest.md).

Tu dois savoir :

- nommer le fichier de test ;
- écrire une classe qui hérite de `unittest.TestCase` ;
- écrire des méthodes dont le nom commence par `test` ;
- utiliser `assertEqual` pour comparer attendu et obtenu ;
- tester un cas normal, un cas limite et un refus ;
- capturer la sortie d'une fonction qui affiche ;
- lancer les tests en ligne de commande ;
- reconnaître un succès ;
- expliquer pourquoi un test doit être indépendant des autres.

Tu dois aussi savoir pourquoi on capture la sortie : sans capture, les messages
affichés polluent le bilan des tests.

---

## 4. Méthode de travail

1. **Lire le cahier des charges deux fois** et surligner les textes exacts, les
   valeurs et les options. (5 min)
2. **Écrire le bloc de conception** : données, règles, découpage, style. (5 min)
3. **Écrire les données** et les fonctions une par une, en commençant par
   l'affichage puis le calcul. (15 min)
4. **Écrire la boucle principale** avec `match`/`case` et vérifier chaque option.
   (10 min)
5. **Tester à la main** un scénario complet : action, refus, sortie. (5 min)
6. **Écrire les tests** et lancer la commande `unittest`. (5 min)

Ordre conseillé : données, affichage, calcul, boucle, tests. Ainsi, chaque
fonction est prête avant d'être appelée.

---

## 5. Erreurs fréquentes

| Erreur | Conséquence |
|---|---|
| Oublier de récupérer la valeur renvoyée par une fonction | la valeur extérieure ne change jamais |
| Confondre affectation et comparaison | erreur de syntaxe ou logique fausse |
| Utiliser un entier au lieu d'une chaîne comme clé | entrée introuvable |
| Oublier l'arrêt de la boucle | le programme ne s'arrête pas |
| Oublier le cas par défaut | une entrée inconnue n'affiche rien |
| Lancer le programme à l'import | les tests se bloquent |
| Afficher un texte mal orthographié | sortie non conforme |
| Modifier une valeur lors d'un refus | résultat incorrect |
| Aucune docstring | points de conception perdus |
| Utiliser une classe dans le programme | consigne non respectée |
| Ne pas lancer les tests avant de rendre | erreurs non détectées |

---

## 6. Exercices d'entraînement (sans corrigé)

Aucun corrigé n'est fourni : c'est volontaire. Vérifie-toi avec les critères.

### Exercice 1 — Modèle de données

Sans écrire de code, décris sur papier un petit dictionnaire de trois entrées :

- le tableau des entrées ;
- le type de chaque information ;
- les clés du dictionnaire ;
- la structure d'une entrée.

Critère : tu peux expliquer chaque choix à voix haute.

### Exercice 2 — Affichage

Écris une fonction qui affiche les entrées d'un dictionnaire au format que tu
inventes.

Critère : la sortie est identique caractère pour caractère au format choisi.

### Exercice 3 — Comparaison

Écris une fonction qui compare une valeur disponible à un seuil et renvoie le
reste si la valeur suffit, sinon la valeur inchangée.

Vérifie ces cas :

- valeur suffisante avec reste nul ;
- valeur suffisante avec reste positif ;
- valeur insuffisante ;
- valeur insuffisante avec un seuil élevé.

Critère : la valeur renvoyée est correcte et les messages sont exacts.

### Exercice 4 — Boucle et interface en ligne de commande

Écris une boucle principale avec `match`/`case`, sans regarder d'énoncé.

Critère : toutes les options fonctionnent, une entrée inconnue affiche le bon
message, et la boucle s'arrête sur l'option de sortie.

### Exercice 5 — Tests

Écris trois tests `unittest` pour ton programme : un cas normal, un refus et un
autre cas.

Critère : la commande de test affiche `Ran 3 tests` et `OK`.

### Exercice 6 — Variante

Refais le programme complet avec des données différentes et un autre seuil.

Critère : les trois tests passent avec les nouvelles valeurs.

### Exercice 7 — Sans machine

Explique à l'oral, en trois minutes :

- pourquoi on choisit des entiers pour certaines valeurs ;
- pourquoi une saisie est une chaîne ;
- pourquoi une fonction de calcul renvoie sa valeur ;
- pourquoi le programme principal est protégé ;
- pourquoi on capture la sortie dans les tests.

Critère : tu réponds sans hésiter et sans notes.

### Exercice 8 — Chasse aux erreurs

Prends un programme volontairement faux et trouve au moins cinq erreurs. Vérifie
qu'elles figurent dans la section 5.

Critère : tu associes chaque erreur à sa conséquence.

### Exercice 9 — Contre-la-montre

Écris un petit programme complet en 45 minutes, sans aide, puis auto-corrige-toi
avec les sections 3 et 5.

Critère : les tests passent et le scénario complet est correct.

---

## 7. Auto-évaluation

1. Quels sont les types de base et leurs usages ?
2. Pourquoi certaines valeurs doivent-elles rester des entiers ?
3. Pourquoi une saisie utilisateur est-elle une chaîne ?
4. Quel découpage en fonctions ton programme doit-il contenir ?
5. Que renvoie une fonction de calcul ?
6. Pourquoi ne faut-il pas oublier de récupérer ce retour ?
7. Pourquoi une constante est-elle au niveau du module ?
8. À quoi sert la docstring de module ?
9. À quoi sert une docstring de fonction ?
10. Quelle est la différence entre un commentaire et une docstring ?
11. Quelle est la différence entre `return` et `print` ?
12. Qu'est-ce qu'une variable locale ?
13. Pourquoi `match`/`case` est-il utile pour une interface en ligne de commande ?
14. Que fait le cas par défaut ?
15. Pourquoi `break` est-il nécessaire dans la boucle ?
16. Pourquoi protéger l'appel au programme principal ?
17. Que vérifie `assertEqual` ?
18. Pourquoi capturer la sortie dans les tests ?
19. Comment lance-t-on les tests ?
20. À quoi reconnaît-on un succès ?
21. Pourquoi un refus ne doit-il pas modifier la valeur de départ ?
22. Que se passe-t-il si la clé demandée n'existe pas ?
23. Pourquoi une fonction qui affiche ne renvoie-t-elle rien ?
24. Comment parcourt-on les paires d'un dictionnaire ?
25. Comment décompose-t-on un tuple ?

---

## 8. Checklist finale

- [ ] Je connais les types de base et leurs usages.
- [ ] Je sais pourquoi certaines valeurs restent des entiers.
- [ ] Je sais pourquoi une saisie est une chaîne.
- [ ] Je sais structurellement décrire un dictionnaire de tuples.
- [ ] Je sais écrire un affichage au format imposé.
- [ ] Je sais écrire une fonction de calcul et son retour.
- [ ] Je sais pourquoi il faut récupérer la valeur renvoyée.
- [ ] Je sais écrire une boucle avec `match`/`case`.
- [ ] Je sais pourquoi `break` est indispensable.
- [ ] Je sais pourquoi le programme principal est protégé.
- [ ] Je sais écrire une docstring de module et une docstring de fonction.
- [ ] Je sais écrire un bloc de conception.
- [ ] Je sais écrire trois tests `unittest`.
- [ ] Je sais capturer la sortie dans un test.
- [ ] Je sais lancer les tests et lire `Ran 3 tests` / `OK`.
- [ ] Je sais refaire un petit programme complet en 45 minutes sans aide.

---

## 9. Chapitres du cours à relire

1. [`04-variables.md`](04-variables.md)
2. [`05-types-de-donnees.md`](05-types-de-donnees.md)
3. [`10-tuplets.md`](10-tuplets.md)
4. [`12-dictionnaires.md`](12-dictionnaires.md)
5. [`13-if-else.md`](13-if-else.md)
6. [`14-match.md`](14-match.md)
7. [`15-boucles.md`](15-boucles.md)
8. [`16-fonctions.md`](16-fonctions.md)
9. [`26-formatage-chaines.md`](26-formatage-chaines.md)
10. [`28-input.md`](28-input.md)
11. [`40b-tests-unittest.md`](40b-tests-unittest.md)

---

## 10. Ressources autorisées

- W3Schools : <https://www.w3schools.com/python/>
- Documentation officielle Python : <https://docs.python.org/3/>

Tout le reste est interdit pour cet exercice de révision.
