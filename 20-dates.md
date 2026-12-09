# Chapitre 20 — Dates et heures

## Objectifs

- Manipuler `date`, `time`, `datetime` et `timedelta`.
- Formater et analyser des dates avec `strftime` / `strptime`.
- Distinguer dates naïves et dates conscientes du fuseau.
- Gérer les durées et les horodatages.

---

## 1. Le module `datetime`

```python
# Exemple : Le module datetime.
from datetime import date, datetime, time, timedelta

d = date(2026, 1, 15)
t = time(10, 30)
dt = datetime(2026, 1, 15, 10, 30)

print(d)
print(t)
print(dt)
```

**Sortie attendue**

```text
2026-01-15
10:30:00
2026-01-15 10:30:00
```

Le module s'appelle `datetime` et contient une classe `datetime`. Pour éviter la
confusion, importez explicitement les noms.

## 2. Date du jour

```python
# Exemple : Date du jour.
from datetime import date, datetime

print(date.today())
print(datetime.now())
```

La sortie dépend du moment de l'exécution.

## 3. Composants

```python
# Exemple : Composants.
from datetime import datetime

dt = datetime(2026, 1, 15, 10, 30, 45)

print(dt.year)
print(dt.month)
print(dt.day)
print(dt.hour)
print(dt.minute)
print(dt.second)
print(dt.weekday())
print(dt.isoweekday())
```

**Sortie attendue**

```text
2026
1
15
10
30
45
3
4
```

`weekday()` renvoie 0 pour lundi et 6 pour dimanche. `isoweekday()` renvoie 1
pour lundi et 7 pour dimanche.

## 4. Durées avec `timedelta`

```python
# Exemple : Durées avec timedelta.
from datetime import date, timedelta

d = date(2026, 1, 1)
plus_tard = d + timedelta(days=10)
avant = d - timedelta(weeks=1)

print(plus_tard)
print(avant)
print(plus_tard - d)
```

**Sortie attendue**

```text
2026-01-11
2025-12-25
10 days, 0:00:00
```

`timedelta` accepte `days`, `seconds`, `microseconds`, `milliseconds`,
`minutes`, `hours` et `weeks`.

```python
# Exemple : Durées avec timedelta.
from datetime import timedelta

delta = timedelta(days=2, hours=3, minutes=30)
print(delta)
print(delta.total_seconds())
```

**Sortie attendue**

```text
2 days, 3:30:00
185400.0
```

## 5. Formater avec `strftime`

```python
# Exemple : Formater avec strftime.
from datetime import datetime

dt = datetime(2026, 1, 15, 10, 30)
print(dt.strftime("%d/%m/%Y"))
print(dt.strftime("%Y-%m-%d %H:%M:%S"))
print(dt.strftime("%A %d %B %Y"))
```

**Sortie attendue**

```text
15/01/2026
2026-01-15 10:30:00
Thursday 15 January 2026
```

Les noms de jours et de mois dépendent de la locale du système. Pour un
affichage français garanti, utilisez une bibliothèque de localisation ou des
tables dédiées.

Directives courantes :

| Directive | Sens |
|-----------|------|
| `%Y` | année sur 4 chiffres |
| `%m` | mois sur 2 chiffres |
| `%d` | jour sur 2 chiffres |
| `%H` | heure 00-23 |
| `%M` | minutes |
| `%S` | secondes |
| `%f` | microsecondes |
| `%A` | nom du jour |
| `%B` | nom du mois |
| `%z` | décalage UTC |

## 6. Analyser avec `strptime`

```python
# Exemple : Analyser avec strptime.
from datetime import datetime

dt = datetime.strptime("15/01/2026", "%d/%m/%Y")
print(dt)
print(dt.date())
```

**Sortie attendue**

```text
2026-01-15 00:00:00
2026-01-15
```

Une chaîne qui ne correspond pas au format lève `ValueError`.

```python
# Exemple : Analyser avec strptime.
from datetime import datetime

datetime.strptime("2026-15-01", "%d/%m/%Y")
```

```text
ValueError: time data '2026-15-01' does not match format '%d/%m/%Y'
```

## 7. ISO 8601

```python
# Exemple : ISO 8601.
from datetime import datetime

dt = datetime(2026, 1, 15, 10, 30)
print(dt.isoformat())
print(datetime.fromisoformat("2026-01-15T10:30:00"))
```

**Sortie attendue**

```text
2026-01-15T10:30:00
2026-01-15 10:30:00
```

Le format ISO est le format d'échange recommandé entre applications.

## 8. Horodatage (timestamp)

```python
# Exemple : Horodatage (timestamp).
from datetime import datetime, timezone

epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
print(epoch.timestamp())
```

**Sortie attendue**

```text
0.0
```

L'horodatage est le nombre de secondes écoulées depuis le 1er janvier 1970 UTC.

Pour convertir un timestamp en date :

```python
# Exemple : Horodatage (timestamp).
from datetime import datetime, timezone

print(datetime.fromtimestamp(0, tz=timezone.utc))
```

**Sortie attendue**

```text
1970-01-01 00:00:00+00:00
```

## 9. Dates naïves et conscientes du fuseau

- Une date **naïve** ne connaît pas son fuseau.
- Une date **consciente** possède un `tzinfo`.

```python
# Exemple : Dates naïves et conscientes du fuseau.
from datetime import datetime, timezone, timedelta

naive = datetime(2026, 1, 15, 10, 30)
aware = datetime(2026, 1, 15, 10, 30, tzinfo=timezone.utc)

print(naive.tzinfo)
print(aware.tzinfo)
```

**Sortie attendue**

```text
None
UTC
```

Comparer avec `==` une date naïve et une date consciente renvoie `False` ;
les soustraire lève `TypeError` :

```python
# Exemple : Dates naïves et conscientes du fuseau.
aware - naive
```

```text
TypeError: can't subtract offset-naive and offset-aware datetimes
```

Règle : stockez et échangez en UTC, convertissez à l'affichage.

## 10. Fuseaux horaires

`datetime.timezone` gère des décalages fixes. Pour des fuseaux réels avec heure
d'été, utilisez `zoneinfo` (Python 3.9+) :

```python
# Exemple : Fuseaux horaires.
from datetime import datetime
from zoneinfo import ZoneInfo

dt = datetime(2026, 7, 1, 12, 0, tzinfo=ZoneInfo("Europe/Paris"))
print(dt)
print(dt.utcoffset())
```

**Sortie attendue** (selon la base de fuseaux du système)

```text
2026-07-01 12:00:00+02:00
2:00:00
```

Le décalage dépend de la date (heure d'été ou d'hiver).

## 11. Conversions UTC / local

```python
# Exemple : Conversions UTC / local.
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

utc = datetime(2026, 1, 15, 10, 30, tzinfo=timezone.utc)
paris = utc.astimezone(ZoneInfo("Europe/Paris"))
print(paris)
```

**Sortie attendue**

```text
2026-01-15 11:30:00+01:00
```

## 12. Pièges

1. `today()` et `now()` varient : ne les utilisez pas dans des tests sans
   injection.
2. Les noms de jours/mois dépendent de la locale.
3. Une date naïve ne gère pas l'heure d'été.
4. `datetime.utcnow()` est déprécié depuis Python 3.12 : préférez
   `datetime.now(timezone.utc)`.
5. Un mauvais format dans `strptime` lève `ValueError`.
6. Les mois et jours ne commencent pas à 0.

## 13. Mise en pratique

Afficher la date d'expiration d'un produit à partir d'une date d'achat et d'une
durée de conservation en jours.

```python
from datetime import date, timedelta

# Date d'achat.
achat = date(2026, 1, 15)
# Date d'expiration : 30 jours plus tard.
expiration = achat + timedelta(days=30)
print(expiration.isoformat())
```

**Sortie attendue**

```text
2026-02-14
```

## Points clés

- `date`, `time`, `datetime` et `timedelta` couvrent la majorité des besoins.
- `strftime` formate, `strptime` analyse.
- Le format ISO 8601 est le format d'échange.
- Une date consciente possède un fuseau ; une naïve non.
- Stockez en UTC et convertissez à l'affichage.
- `zoneinfo` gère les fuseaux réels.

## Exercices

1. Calculer l'âge à partir d'une date de naissance.
2. Afficher une date au format `JJ/MM/AAAA`.
3. Ajouter 90 jours à la date du jour.
4. Convertir un timestamp en date UTC.
5. Comparer deux dates et afficher la plus récente.
