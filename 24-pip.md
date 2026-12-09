# Chapitre 24 — `pip`

## Objectifs

- Installer, mettre à jour et supprimer des paquets.
- Geler et reproduire un environnement avec `requirements.txt`.
- Comprendre les versions, les roues et les conflits.
- Adopter de bonnes pratiques de sécurité.

---

## 1. Qu'est-ce que `pip` ?

`pip` installe des paquets Python depuis le PyPI (Python Package Index). Il est
inclus avec Python 3.4+.

```bash
python -m pip --version
```

**Sortie attendue** (exemple)

```text
pip 23.2 from ... (python 3.12)
```

Utilisez `python -m pip` plutôt que `pip` seul : cela garantit que le paquet est
installé pour l'interpréteur courant.

## 2. Installer un paquet

```bash
python -m pip install requests
```

Version précise :

```bash
python -m pip install "requests==2.31.0"
```

Contrainte de version :

```bash
python -m pip install "requests>=2.30,<3"
```

## 3. Lister et inspecter

```bash
python -m pip list
python -m pip show requests
```

`show` affiche la version, la dependency, l'emplacement et les paquets requis.

## 4. Mettre à jour et désinstaller

```bash
python -m pip install --upgrade requests
python -m pip uninstall requests
```

`--upgrade` met aussi à jour les dependencies si nécessaire.

## 5. Geler un environnement

```bash
python -m pip freeze
```

Pour figer les versions exactes :

```bash
python -m pip freeze > requirements.txt
```

Installer depuis ce fichier :

```bash
python -m pip install -r requirements.txt
```

Un `requirements.txt` minimal pour le projet distributeur (aucune dependency
externe) peut rester vide, mais le fichier sert de convention.

## 6. Versions et roues

Les paquets sont souvent distribués sous forme de **roues** (`.whl`), des
archives binaires prêtes à installer. À défaut, `pip` compile depuis les sources.

Si l'installation d'un paquet échoue, vérifiez :

- la version de Python ;
- la présence de compilateurs système ;
- la disponibilité d'une roue pour votre plateforme.

## 7. Dependencies et conflits

`pip` installe les dependencies déclarées par un paquet. Deux paquets peuvent
exiger des versions incompatibles d'une même dependency.

En cas de conflit :

```bash
python -m pip check
```

Cette commande signale les incohérences. La résolution manuelle consiste à :

1. identifier les versions demandées ;
2. installer une version compatible ;
3. ou isoler les projets dans des environnements virtuels séparés.

## 8. Cache

```bash
python -m pip cache dir
python -m pip cache list
python -m pip cache purge
```

Le cache accélère les réinstallations. Le vider libère de l'espace.

## 9. `pipx` et les outils en ligne de commande

Pour un outil global (formateur, linter), `pipx` l'installe dans son propre
environnement :

```bash
pipx install black
```

Cela évite de polluer l'environnement du projet.

## 10. Sécurité

- Installez depuis des sources de confiance.
- Évitez les paquets abandonnés ou peu maintenus.
- Vérifiez les noms : les fautes de frappe peuvent viser des paquets malveillants
  (typosquatting).
- N'exécutez pas `pip install` avec des droits administrateur si ce n'est pas
  nécessaire.
- Dans un projet, utilisez un environnement virtuel.

## 11. `pip` dans un environnement virtuel

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Sous Windows :

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Tant que l'environnement est actif, `python` et `pip` pointent vers `.venv`.

## 12. Commandes utiles

| Commande | Effet |
|----------|-------|
| `pip install paquet` | installer |
| `pip uninstall paquet` | désinstaller |
| `pip list` | lister |
| `pip show paquet` | détails |
| `pip freeze` | versions exactes |
| `pip install -r fichier` | installer un lot |
| `pip check` | vérifier les conflits |
| `pip cache purge` | vider le cache |

## 13. Mise en pratique

1. Créer un environnement virtuel.
2. Installer `requests`.
3. Afficher sa version avec `pip show`.
4. Générer `requirements.txt`.
5. Désinstaller, puis réinstaller depuis le fichier.

## Points clés

- `python -m pip` cible l'interpréteur courant.
- `requirements.txt` fige les versions.
- Les environnements virtuels isolent les dependencies.
- `pip check` détecte les conflits.
- Installez depuis des sources fiables.

## Exercices

1. Installer une version précise d'un paquet.
2. Générer un `requirements.txt` et le relire.
3. Provoquer un conflit de versions, puis le détecter avec `pip check`.
4. Vider le cache et mesurer l'espace libéré.
