# Fiche de révision — Épreuve de programmation procédurale

Fiche alignée sur le périmètre de l'épreuve de type « distributeur » :
programme **procédural**, catalogue, crédit, achat, menu et tests.

Elle ne contient **aucune solution** : pas de programme complet, pas de fonction
rédigée, pas de corrigé. Elle indique ce qu'il faut comprendre, savoir expliquer
et savoir refaire seul.

> Le but n'est pas de recopier du code, mais d'être capable de l'écrire, de le
> tester et de justifier chaque choix.

---

## 1. Ce que l'épreuve évalue

| Compétence | Ce que tu dois savoir faire |
|---|---|
| Lire un énoncé | Repérer les données, les options, les messages exacts et les contraintes |
| Modéliser | Choisir un dictionnaire de tuples pour un catalogue |
| Afficher | Produire un texte au format imposé, sans faute |
| Décider | Comparer un crédit à un prix et gérer deux issues |
| Répéter | Faire tourner un menu jusqu'à l'arrêt |
| Aiguiller | Utiliser `match`/`case` avec un cas par défaut |
| Structurer | Écrire des fonctions avec paramètres et valeur de retour |
| Documenter | Écrire un bloc de conception et des docstrings utiles |
| Saisir | Récupérer un choix utilisateur sous forme de texte |
| Tester | Écrire trois tests `unittest` et les lancer |

---

## 2. Périmètre exact des connaissances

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

### Hors sujet pour cette épreuve

- classes dans le programme principal ;
- héritage et polymorphisme ;
- fichiers et JSON ;
- ensembles ;
- expressions régulières ;
- dates, mathématiques avancées ;
- frameworks et bibliothèques externes.

Ces notions existent dans le cours, mais elles ne sont pas demandées ici. Ne
perds pas de temps à les réviser pour cette épreuve.

---

## 3. Les notions, une par une

### 3.1 Variables et types

Tu dois savoir :

- expliquer qu'une variable est un nom associé à une valeur ;
- distinguer entier, chaîne, booléen et `None` ;
- expliquer pourquoi un montant est stocké en **centimes entiers** ;
- expliquer pourquoi le choix saisi est une **chaîne** ;
- distinguer l'affectation de la comparaison.

Questions de contrôle :

- Pourquoi éviter les nombres à virgule pour les montants ?
- Pourquoi le choix `"1"` n'est-il pas le nombre `1` ?
- Que vaut une fonction qui ne renvoie rien ?

### 3.2 Dictionnaire

Le catalogue associe un numéro de produit à un tuple contenant le nom et le
prix.

Tu dois savoir :

- créer un dictionnaire à clés chaînes ;
- accéder à une valeur à partir d'une clé ;
- parcourir les paires clé/valeur ;
- expliquer pourquoi les clés sont des chaînes ;
- dire ce qui se passe si la clé est absente ;
- expliquer pourquoi le prix et le nom sont regroupés dans un tuple.

Point de vigilance : ne confonds pas la clé chaîne avec un entier.

### 3.3 Tuple et décomposition

Tu dois savoir :

- lire les éléments d'un tuple ;
- décomposer un tuple en plusieurs variables ;
- expliquer pourquoi un tuple convient à une paire fixe ;
- reconnaître une décomposition imbriquée lors du parcours du catalogue.

### 3.4 Mise en forme du texte

Tu dois savoir :

- insérer des valeurs dans un texte ;
- respecter un format imposé au caractère près ;
- repérer les espaces, les parenthèses, les deux-points et le pluriel ;
- afficher une ligne par produit ;
- afficher un crédit, un message d'achat, un refus et un rendu.

Tu dois aussi savoir **recopier exactement** les messages de l'énoncé : une faute
de frappe peut coûter des points.

### 3.5 Conditions

Tu dois savoir :

- comparer deux entiers ;
- exécuter une action si le crédit suffit, une autre sinon ;
- expliquer les deux issues d'un achat ;
- prévoir le crédit restant dans chaque cas ;
- vérifier qu'un refus ne modifie jamais le crédit.

### 3.6 Boucles

Tu dois savoir :

- répéter un bloc tant qu'une condition est vraie ;
- créer une boucle volontairement infinie et l'interrompre ;
- utiliser `break` pour sortir ;
- expliquer pourquoi le menu réapparaît après chaque action ;
- repérer le risque de boucle infinie si l'arrêt est oublié.

### 3.7 `match`/`case`

Tu dois savoir :

- comparer une valeur à plusieurs motifs ;
- écrire un cas pour chaque option du menu ;
- écrire le cas par défaut avec `_` ;
- expliquer l'ordre d'évaluation des cas ;
- savoir que les motifs du menu sont des chaînes ;
- savoir que `match`/`case` existe depuis Python 3.10.

Le cas par défaut attrape tout ce qui n'est pas reconnu : c'est lui qui gère un
choix invalide.

### 3.8 Fonctions

Tu dois savoir :

- définir une fonction avec des paramètres ;
- renvoyer une valeur avec `return` ;
- distinguer une fonction qui **affiche** d'une fonction qui **renvoie** ;
- expliquer qu'une variable créée dans une fonction est locale ;
- récupérer le résultat d'un achat pour mettre à jour le crédit ;
- respecter les noms et l'ordre des paramètres imposés ;
- expliquer pourquoi le programme reste procédural, sans classe.

Erreur classique : appeler une fonction qui renvoie une valeur sans récupérer
cette valeur. Le résultat est perdu et le crédit ne change pas.

### 3.9 Module, constante et point d'entrée

Tu dois savoir :

- placer le catalogue au niveau du module pour qu'il soit importable ;
- expliquer l'intérêt d'un import dans le fichier de test ;
- expliquer le rôle de la condition `if __name__ == "__main__":` ;
- dire pourquoi le programme principal ne doit pas se lancer pendant les tests.

Sans cette protection, importer le module lancerait le menu et bloquerait les
tests.

### 3.10 Documentation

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

Tu dois savoir :

- expliquer que la saisie est toujours une chaîne ;
- comparer la saisie aux motifs du menu ;
- afficher une invite claire ;
- éviter de convertir une saisie sans vérification ;
- expliquer pourquoi on ne fait pas d'arithmétique directement sur la saisie.

### 3.12 Tests avec `unittest`

Tu dois savoir :

- nommer le fichier de test ;
- écrire une classe qui hérite de `unittest.TestCase` ;
- écrire des méthodes dont le nom commence par `test` ;
- utiliser `assertEqual` pour comparer attendu et obtenu ;
- tester un achat réussi, un refus et un autre achat ;
- capturer la sortie d'une fonction qui affiche ;
- lancer les tests en ligne de commande ;
- reconnaître un succès ;
- expliquer pourquoi un test doit être indépendant des autres.

Tu dois aussi savoir pourquoi on capture la sortie : sans capture, les messages
affichés polluent le bilan des tests.

---

## 4. Les trois fonctions attendues

Cette section donne le **cahier des charges**, pas le code.

### Fonction d'affichage du catalogue

- Reçoit le catalogue.
- Parcourt chaque entrée.
- Affiche une ligne par produit.
- Ne renvoie rien.
- Respecte exactement le format demandé.
- Ne code pas les produits en dur : elle doit fonctionner avec n'importe quel
  catalogue de même structure.

### Fonction d'achat

- Reçoit le catalogue, un numéro de produit et le crédit courant.
- Récupère le nom et le prix du produit choisi.
- Compare le crédit et le prix.
- Si le crédit suffit : affiche le bon message et renvoie le crédit diminué du
  prix.
- Sinon : affiche le refus et renvoie le crédit **inchangé**.
- Ne modifie jamais le catalogue.
- Suppose que le choix est toujours un numéro valide.

### Fonction principale

- Initialise le crédit à zéro.
- Affiche le menu.
- Lit le choix.
- Aiguille avec `match`/`case`.
- Gère l'insertion, les achats, la sortie et le cas par défaut.
- Réaffiche le menu après chaque action.
- Termine proprement sur l'option de sortie.

---

## 5. Règles de comportement à savoir

Sans reprendre le catalogue exact de l'énoncé, tu dois savoir expliquer et
appliquer ces règles :

1. le crédit part de zéro ;
2. une seule pièce est acceptée et elle ajoute toujours le même montant ;
3. l'option de sortie affiche le rendu puis arrête la boucle ;
4. un achat réussi affiche le nom du produit et déduit son prix ;
5. un achat refusé affiche un message et ne modifie pas le crédit ;
6. un choix inconnu affiche un message dédié ;
7. le menu est réaffiché après chaque action ;
8. le programme est procédural, sans classe, sans fichier et sans persistance.

Tableau de raisonnement à savoir remplir :

| Action | Crédit avant | Crédit après | Message |
|---|---:|---:|---|
| Insertion | à compléter | à compléter | à compléter |
| Achat possible | à compléter | à compléter | à compléter |
| Achat impossible | à compléter | à compléter | à compléter |
| Choix inconnu | à compléter | à compléter | à compléter |
| Sortie | à compléter | — | à compléter |

---

## 6. Méthode de travail le jour de l'épreuve

1. **Lire l'énoncé deux fois** et surligner les messages exacts, les prix et les
   options. (5 min)
2. **Écrire le bloc de conception** : données, crédit, découpage, style. (5 min)
3. **Écrire les données** du catalogue et les fonctions une par une, en
   commençant par l'affichage puis l'achat. (15 min)
4. **Écrire la boucle principale** avec `match`/`case` et vérifier chaque option.
   (10 min)
5. **Tester à la main** un scénario complet : insertion, achat, refus, rendu.
   (5 min)
6. **Écrire les trois tests** et lancer la commande `unittest`. (5 min)

Ordre conseillé : données, affichage, achat, boucle, tests. Ainsi, chaque
fonction est prête avant d'être appelée.

---

## 7. Erreurs qui coûtent des points

| Erreur | Conséquence |
|---|---|
| Oublier de récupérer le crédit renvoyé par l'achat | le crédit ne diminue jamais |
| Confondre affectation et comparaison | erreur de syntaxe ou logique fausse |
| Utiliser un entier au lieu d'une chaîne comme clé | produit introuvable |
| Oublier l'arrêt de la boucle | le programme ne s'arrête pas |
| Oublier le cas par défaut | un choix inconnu n'affiche rien |
| Lancer le programme à l'import | les tests se bloquent |
| Afficher un message mal orthographié | sortie non conforme |
| Modifier le crédit lors d'un refus | rendu incorrect |
| Aucune docstring | points de conception perdus |
| Utiliser une classe dans le programme | consigne non respectée |
| Ne pas lancer les tests avant de rendre | erreurs non détectées |

---

## 8. Exercices d'entraînement (sans corrigé)

Aucun corrigé n'est fourni : c'est volontaire. Vérifie-toi avec les critères.

### Exercice 1 — Modèle de données

Sans écrire de code, décris sur papier un catalogue de trois produits :

- le tableau des produits ;
- le type de chaque information ;
- les clés du dictionnaire ;
- la structure d'une entrée.

Critère : tu peux expliquer chaque choix à voix haute.

### Exercice 2 — Affichage

Écris une fonction qui affiche un catalogue de trois produits au format imposé
par un énoncé que tu inventes.

Critère : la sortie est identique caractère pour caractère au format choisi.

### Exercice 3 — Achat

Écris une fonction d'achat et vérifie ces cas :

- crédit suffisant avec rendu nul ;
- crédit suffisant avec rendu positif ;
- crédit insuffisant ;
- crédit insuffisant avec un prix élevé.

Critère : le crédit renvoyé est correct et les messages sont exacts.

### Exercice 4 — Boucle et menu

Écris la boucle principale avec `match`/`case`, sans regarder d'énoncé.

Critère : toutes les options fonctionnent, un choix inconnu affiche le bon
message, et la boucle s'arrête sur l'option de sortie.

### Exercice 5 — Tests

Écris trois tests `unittest` pour ton programme : un achat réussi, un refus et un
autre achat.

Critère : la commande de test affiche `Ran 3 tests` et `OK`.

### Exercice 6 — Variante

Refais le programme complet avec un catalogue différent du tien et du sujet.

Critère : les trois tests passent avec les nouveaux prix.

### Exercice 7 — Sans machine

Explique à l'oral, en trois minutes :

- pourquoi le crédit est en centimes ;
- pourquoi le choix est une chaîne ;
- pourquoi la fonction d'achat renvoie le crédit ;
- pourquoi le programme principal est protégé ;
- pourquoi on capture la sortie dans les tests.

Critère : tu réponds sans hésiter et sans notes.

### Exercice 8 — Chasse aux erreurs

Prends un programme volontairement faux et trouve au moins cinq erreurs. Vérifie
qu'elles figurent dans la section 7.

Critère : tu associes chaque erreur à sa conséquence.

### Exercice 9 — Contre-la-montre

Refais une épreuve complète en 45 minutes, sans aide, puis auto-corrige-toi avec
les sections 4 et 5.

Critère : les trois tests passent et le scénario complet est correct.

---

## 9. Auto-évaluation

1. Quels sont les deux fichiers à rendre ?
2. Pourquoi le programme est-il procédural ?
3. Pourquoi les tests utilisent-ils une classe ?
4. Pourquoi les montants sont-ils des entiers ?
5. Pourquoi le choix saisi est-il une chaîne ?
6. Quelles sont les trois fonctions imposées et leurs paramètres ?
7. Que renvoie la fonction d'achat ?
8. Pourquoi ne faut-il pas oublier de récupérer ce retour ?
9. Pourquoi le catalogue est-il au niveau du module ?
10. À quoi sert la docstring de module ?
11. À quoi sert une docstring de fonction ?
12. Quelle est la différence entre un commentaire et une docstring ?
13. Quelle est la différence entre `return` et `print` ?
14. Qu'est-ce qu'une variable locale ?
15. Pourquoi `match`/`case` est-il obligatoire ?
16. Que fait le cas par défaut ?
17. Pourquoi `break` est-il nécessaire dans la boucle ?
18. Pourquoi protéger l'appel au programme principal ?
19. Que vérifie `assertEqual` ?
20. Pourquoi capturer la sortie dans les tests ?
21. Comment lance-t-on les tests ?
22. À quoi reconnaît-on un succès ?
23. Pourquoi un achat refusé ne doit-il pas modifier le crédit ?
24. Que se passe-t-il si la clé du produit n'existe pas ?
25. Pourquoi une fonction qui affiche ne renvoie-t-elle rien ?

---

## 10. Checklist finale

- [ ] Je connais les deux fichiers à rendre.
- [ ] Je connais les contraintes : procédural, sans classe, sans fichier.
- [ ] Je sais expliquer le catalogue et la structure d'une entrée.
- [ ] Je sais pourquoi le crédit est en centimes.
- [ ] Je sais pourquoi le choix est une chaîne.
- [ ] Je sais écrire l'affichage au format imposé.
- [ ] Je sais écrire la fonction d'achat et son retour.
- [ ] Je sais pourquoi le crédit doit être récupéré après l'achat.
- [ ] Je sais écrire la boucle avec `match`/`case`.
- [ ] Je sais pourquoi `break` est indispensable.
- [ ] Je sais pourquoi le programme principal est protégé.
- [ ] Je sais écrire une docstring de module et une docstring de fonction.
- [ ] Je sais écrire un bloc de conception.
- [ ] Je sais écrire les trois tests `unittest`.
- [ ] Je sais capturer la sortie dans un test.
- [ ] Je sais lancer les tests et lire `Ran 3 tests` / `OK`.
- [ ] Je sais refaire le programme complet en 45 minutes sans aide.

---

## 11. Chapitres du cours à relire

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

## 12. Ressources autorisées

- W3Schools : <https://www.w3schools.com/python/>
- Documentation officielle Python : <https://docs.python.org/3/>

Tout le reste est interdit pendant l'épreuve.
