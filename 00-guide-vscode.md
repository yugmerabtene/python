# Guide 00 — Installer VSCode et exécuter du Python

Ce guide décrit pas à pas l'installation de Visual Studio Code, la création du
dossier de travail et l'exécution des fichiers Python. Il sert de point de départ
avant le chapitre 01.

## 1. Installer Python

### Windows

1. Ouvrir <https://www.python.org/downloads/>.
2. Télécharger l'installeur Python 3.
3. Lancer l'installeur et cocher **Add python.exe to PATH**.
4. Cliquer sur **Install Now**.
5. Ouvrir l'invite de commandes (`Win + R`, taper `cmd`, Entrée).
6. Vérifier :

```bat
python --version
```

### macOS

Avec Homebrew :

```bash
brew install python
python3 --version
```

Sinon, télécharger l'installeur officiel sur python.org.

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
python3 --version
```

## 2. Installer VSCode

1. Aller sur <https://code.visualstudio.com/>.
2. Télécharger la version correspondant au système.
3. Installer.
4. Ouvrir VSCode.

## 3. Installer l'extension Python

1. Ouvrir le panneau Extensions avec `Ctrl+Shift+X` (`Cmd+Shift+X` sur macOS).
2. Chercher **Python**.
3. Installer l'extension éditée par Microsoft.
4. Optionnel : installer **Pylance** pour l'autocomplétion et le typage.

## 4. Créer le dossier du projet

Dans le terminal ou dans VSCode :

```bash
mkdir distributeur-python
cd distributeur-python
```

Dans VSCode :

1. Menu **Fichier > Ouvrir le dossier**.
2. Choisir `distributeur-python`.
3. Le dossier apparaît dans l'explorateur à gauche.

Travailler dans un dossier dédié évite de mélanger les fichiers du cours et ceux
du projet.

## 5. Créer un environnement virtuel

Dans le terminal intégré de VSCode (`Ctrl+` ` ` ``) :

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Windows (cmd)

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

Le prompt affiche `(.venv)` quand l'environnement est actif.

## 6. Sélectionner l'interpréteur dans VSCode

1. Ouvrir la palette de commandes : `Ctrl+Shift+P` (`Cmd+Shift+P` sur macOS).
2. Taper **Python: Select Interpreter**.
3. Choisir l'interpréteur situé dans `.venv`.

Si l'interpréteur n'apparaît pas :

- vérifier que le dossier `.venv` existe ;
- recharger la fenêtre (`Ctrl+Shift+P`, **Developer: Reload Window**) ;
- vérifier le chemin avec `which python` (Linux/macOS) ou `where python`
  (Windows).

## 7. Créer un fichier Python

1. Clic droit dans l'explorateur, **Nouveau fichier**.
2. Nommer le fichier `essai.py`.
3. Écrire :

```python
# Exemple : Créer un fichier Python.
print("Bonjour")
```

4. Enregistrer avec `Ctrl+S`.

L'extension `.py` est indispensable pour que VSCode active la coloration et
l'exécution.

## 8. Exécuter le fichier

Trois méthodes équivalentes :

### Méthode 1 : bouton d'exécution

En haut à droite de l'éditeur, cliquer sur le triangle **Run Python File**.

### Méthode 2 : terminal intégré

```bash
python essai.py
```

Sous Linux, si `python` n'existe pas :

```bash
python3 essai.py
```

### Méthode 3 : débogueur

Appuyer sur `F5`, choisir **Python File**. Le débogueur permet de poser des
points d'arrêt en cliquant à gauche du numéro de ligne.

## 9. Vérifier la sortie

La sortie apparaît dans le panneau **Terminal** ou **Debug Console** :

```text
Bonjour
```

Si rien ne s'affiche, vérifier :

- que le fichier a bien été enregistré ;
- que l'interpréteur sélectionné est le bon ;
- que la commande est lancée depuis le bon dossier.

## 10. Erreurs fréquentes

### `python: command not found`

Sous Linux/macOS, utiliser `python3`. Sous Windows, réinstaller Python en cochant
**Add python.exe to PATH**.

### Le mauvais Python est utilisé

Comparer :

```bash
python --version
which python
```

Le chemin doit pointer vers `.venv` si l'environnement est activé.

### `IndentationError`

Python exige une indentation cohérente. Configurer VSCode pour insérer des
espaces : **Paramètres**, chercher `insert spaces`, activer
**Editor: Insert Spaces**.

### `ModuleNotFoundError`

Le paquet n'est pas installé dans l'environnement actif, ou l'interpréteur
sélectionné n'est pas le bon.

### Le bouton Run ne fait rien

Vérifier qu'un fichier `.py` est actif dans l'éditeur et que l'extension Python
est installée.

## 11. Organisation recommandée

```text
python/
├── .venv/
├── .vscode/
│   └── settings.json
├── 00-guide-vscode.md
├── ...
└── projets/
    ├── procedural/
    │   ├── iteration-01/
    │   └── iteration-02/
    └── poo/
        ├── iteration-01/
        └── iteration-02/
```

Ajouter un fichier `.gitignore` si le projet est versionné :

```text
.venv/
__pycache__/
*.pyc
```

## 12. Exécuter le projet final

Une fois le chapitre 40 terminé :

```bash
python projets/poo/iteration-02/distributeur.py
```

Le programme affiche un menu, propose les produits, accepte les pièces et écrit
les données dans les fichiers JSON. Les autres itérations se lancent de la même
façon, par exemple `projets/procedural/iteration-01/distributeur.py`.

## Étape suivante

Passer au [chapitre 01 — Introduction](01-introduction.md).
