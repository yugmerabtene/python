# Chapitre 29 — Environnements virtuels

## Objectifs

- Isoler les dependencies de chaque projet.
- Créer, activer et désactiver un environnement virtuel.
- Configurer VSCode pour utiliser le bon interpréteur.
- Reproduire un environnement sur une autre machine.

---

## 1. Pourquoi un environnement virtuel ?

Sans environnement virtuel, tous les paquets installés vont dans Python global.
Deux projets peuvent alors exiger des versions incompatibles d'une même
bibliothèque.

Un environnement virtuel est un dossier contenant :

- une copie (ou un lien) de l'interpréteur ;
- ses propres paquets ;
- ses propres scripts `pip`.

Chaque projet a le sien. Le projet distributeur n'a besoin d'aucune dependency
externe, mais l'habitude reste utile dès qu'on ajoute un paquet.

## 2. Créer l'environnement

À la racine du projet :

```bash
python -m venv .venv
```

Sous Windows, si `python` n'est pas reconnu :

```powershell
py -m venv .venv
```

Un dossier `.venv` apparaît. Ne le versionnez pas.

## 3. Activer

Linux / macOS :

```bash
source .venv/bin/activate
```

Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

Windows `cmd` :

```bat
.venv\Scripts\activate.bat
```

Le prompt affiche souvent `(.venv)`.

## 4. Vérifier

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
```

Le chemin doit pointer vers `.venv`.

## 5. Installer dans l'environnement

```bash
python -m pip install requests
```

Tant que l'environnement est actif, l'installation va dans `.venv`.

## 6. Désactiver

```bash
deactivate
```

Le prompt redevient normal et `python` pointe vers l'interpréteur global.

## 7. Reproduire

Geler les dependencies :

```bash
python -m pip freeze > requirements.txt
```

Sur une autre machine :

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 8. VSCode

1. Ouvrir le dossier du projet (`Fichier > Ouvrir le dossier`).
2. `Ctrl+Shift+P` → `Python: Select Interpreter`.
3. Choisir l'interpréteur dans `.venv`.
4. Ouvrir un terminal intégré : il active souvent l'environnement seul.

Si VSCode ne détecte pas `.venv`, vérifiez que le dossier est bien à la racine
ouverte et que l'extension Python est installée.

## 9. `.gitignore`

Ajoutez au moins :

```text
.venv/
__pycache__/
*.pyc
```

Cela évite de versionner des fichiers générés et spécifiques à la machine.

## 10. Problèmes fréquents

| Symptôme | Cause probable | Solution |
|----------|----------------|----------|
| `python` introuvable | PATH | utiliser `py` (Windows) ou le chemin complet |
| paquets installés au mauvais endroit | environnement non activé | activer puis `python -m pip` |
| `Activate.ps1` refusé | politique PowerShell | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| mauvais interpréteur dans VSCode | sélection non faite | `Python: Select Interpreter` |
| environnement cassé | dossier déplacé | supprimer `.venv` et recréer |

## 11. Ne pas versionner `.venv`

`.venv` contient des binaires lourds et spécifiques à l'OS. On versionne
`requirements.txt`, pas l'environnement.

## 12. Mise en pratique

1. Créer `.venv` dans le dossier du projet.
2. L'activer.
3. Vérifier `sys.executable`.
4. Générer `requirements.txt`.
5. Désactiver puis réactiver.
6. Sélectionner l'interpréteur dans VSCode.

## 13. Passer au lab

Avant le cours sur les classes, faire le
[lab — distributeur procédural](29b-lab-distributeur-procedural.md). Il reprend
les fonctions, les dictionnaires et les exceptions dans un programme complet,
puis ajoute la persistance JSON.

## Points clés

- Un environnement virtuel isole les dependencies par projet.
- `python -m venv .venv` le crée.
- `source .venv/bin/activate` l'active sous Linux/macOS.
- `deactivate` le quitte.
- `requirements.txt` reproduit l'installation.
- VSCode doit pointer vers `.venv`.

## Exercices

1. Créer et activer un environnement virtuel.
2. Installer un paquet et vérifier son emplacement.
3. Générer puis réinstaller depuis `requirements.txt`.
4. Ajouter `.venv/` à `.gitignore`.
5. Sélectionner l'interpréteur dans VSCode et vérifier dans le terminal.
