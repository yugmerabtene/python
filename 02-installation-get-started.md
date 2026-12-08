# Chapitre 02 — Installation et prise en main

## Objectifs

- Installer Python et vérifier l'installation.
- Comprendre `python`, `python3` et le lanceur `py` sous Windows.
- Utiliser la console interactive (REPL) et exécuter un fichier.
- Comprendre le cache de bytecode et le code de sortie d'un script.

---

## 1. Installer Python

Sur Linux, Python 3 est généralement déjà présent :

```bash
python3 --version
```

Sur macOS, on peut utiliser le paquet officiel de python.org ou Homebrew :

```bash
brew install python
```

Sous Windows, télécharger l'installeur sur <https://www.python.org/downloads/> et
cocher **« Add python.exe to PATH »** pendant l'installation.

Vérification :

```bash
python3 --version
```

**Sortie attendue** (exemple)

```text
Python 3.12.3
```

Le numéro exact dépend de votre système.

## 2. `python`, `python3` et `py`

Selon le système, la commande peut être :

| Système | Commande fréquente |
|---------|--------------------|
| Linux / macOS | `python3` |
| Windows | `python` ou `py` |
| Environnement virtuel activé | `python` |

Sous Windows, le lanceur `py` permet de choisir une version :

```bash
py -3.12 --version
```

Dans la suite du cours, `python` désigne l'interpréteur actif. Si votre système
ne connaît que `python3`, adaptez la commande.

## 3. La console interactive (REPL)

Lancer :

```bash
python3
```

On obtient une invite :

```text
Python 3.12.3 (main, ...) on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

Le REPL (Read-Eval-Print Loop) lit une expression, l'évalue et affiche le
résultat :

```text
>>> 2 + 3
5
>>> "a" * 3
'aaa'
>>> exit()
```

`exit()` ou `Ctrl+D` (Linux/macOS) / `Ctrl+Z` puis Entrée (Windows) permet de
quitter.

Le REPL est pratique pour tester, mais le code durable doit être écrit dans des
fichiers.

## 4. Exécuter un fichier

Créer `hello.py` :

```python
# Exemple : Exécuter un fichier.
print("Hello, World!")
```

Exécuter :

```bash
python3 hello.py
```

**Sortie attendue**

```text
Hello, World!
```

L'extension `.py` n'est pas obligatoire pour l'interpréteur, mais elle est
attendue par les outils et les éditeurs.

## 5. Afficher la version depuis le code

```python
# Exemple : Afficher la version depuis le code.
import sys

print(sys.version)
```

**Sortie attendue** (exemple)

```text
3.12.3 (main, ...) [GCC ...]
```

`sys` est un module de la bibliothèque standard. `sys.version` contient la
version détaillée de l'interpréteur.

## 6. Le cache de bytecode `__pycache__`

Quand un module est importé, Python compile le fichier en bytecode et le cache :

```text
mon_projet/
├── hello.py
└── __pycache__/
    └── hello.cpython-312.pyc
```

- Le fichier `.pyc` accélère les imports suivants.
- Il est régénéré si le `.py` change.
- On ne le versionne généralement pas (ignoré par Git).

Un script exécuté directement (`python hello.py`) n'écrit pas forcément de
`.pyc`. Le cache concerne surtout les modules importés.

## 7. Le shebang (Linux/macOS)

On peut rendre un script exécutable directement :

```python
#!/usr/bin/env python3

print("Script exécutable")
```

Puis :

```bash
chmod +x script.py
./script.py
```

**Sortie attendue**

```text
Script exécutable
```

Le `#!` indique au système quel interpréteur utiliser.

## 8. Code de sortie

Un script renvoie un code de sortie :

```python
import sys

sys.exit(0)   # succès
```

Par convention :

- `0` : succès ;
- valeur non nulle : erreur.

On peut le consulter :

```bash
python3 script.py
echo $?
```

**Sortie attendue**

```text
0
```

## 9. Choisir un éditeur

N'importe quel éditeur de texte convient. Les plus courants :

- VS Code (extension Python) ;
- PyCharm ;
- Neovim / Vim ;
- Emacs ;
- IDLE, fourni avec Python.

L'important est d'avoir : coloration syntaxique, indentation automatique et
exécution rapide.

## 10. Installer des paquets (aperçu)

`pip` est le gestionnaire de paquets de Python. On le détaille au chapitre 24.

```bash
python3 -m pip --version
```

**Sortie attendue** (exemple)

```text
pip 23.x from ... (python 3.12)
```

## Points clés

- Vérifier l'installation avec `python3 --version`.
- Le REPL sert à expérimenter ; les fichiers servent à construire.
- Un script s'exécute avec `python fichier.py`.
- Les modules importés génèrent un cache `__pycache__`.
- Un code de sortie `0` signifie un succès.
- `sys.version` donne la version détaillée.

## Exercices

1. Créer `hello.py`, l'exécuter, puis l'exécuter à nouveau depuis un autre
   dossier.
2. Afficher `sys.version` et `sys.platform`.
3. Écrire un script qui quitte avec le code `1` et vérifier `echo $?`.
