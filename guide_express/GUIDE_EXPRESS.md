# 🚗 `ft_linear_regression` — Le Guide Express (15 min, Point A → Point B)

> **Ouvre aussi [visuel.html](./visuel.html) dans ton navigateur** : tu peux bouger la droite à la souris et regarder l'algorithme apprendre en direct pendant que tu lis.

---

## Le projet en 30 secondes

Tu as un fichier [data.csv](../data.csv) avec **24 voitures** : leur kilométrage (`km`) et leur prix (`price`).

Tu dois écrire **2 petits programmes** :
1. `train.py` — lit les 24 voitures, trouve la meilleure droite qui passe au milieu des points, et sauvegarde **2 nombres** (`theta0` et `theta1`) dans `theta.txt`.
2. `predict.py` — te demande un kilométrage, lit ces 2 nombres, et calcule le prix estimé.

C'est tout. **Tout le projet = trouver 2 nombres.**

---

## Étape 1 — Une droite = 2 réglages

Pour deviner un prix à partir d'un kilométrage, on utilise une règle droite :

```
prix estimé = theta0 + theta1 × km
```

- **`theta0`** = le prix de départ à **0 km** (la hauteur de la droite à gauche).
- **`theta1`** = combien le prix change **par km** (l'inclinaison). Comme une voiture perd de la valeur en roulant, `theta1` est **négatif**.

Sur nos 24 voitures, les 2 bons nombres sont :
- `theta0 ≈ 8 500` (prix à 0 km)
- `theta1 ≈ -0,02145` (elle perd environ **2,15 € tous les 100 km**)

Exemple pour `100 000 km` : `8 500 + (-0,02145 × 100 000) ≈ 6 355`.

> 👉 **Teste dans `visuel.html` (Étape 1)** : bouge les 2 curseurs pour faire passer la droite au milieu des points.

---

## Étape 2 — Comment savoir si ta droite est bonne ?

Pour chaque voiture, on regarde l'écart vertical entre **ce que la droite prédit** et **le vrai prix** :

```
erreur d'une voiture = prix prédit - vrai prix
```

- Si l'erreur est **positive** (`+500`) : ta droite est **trop haute** → il faut la **baisser**.
- Si l'erreur est **négative** (`-500`) : ta droite est **trop basse** → il faut la **monter**.

---

## Étape 3 — Comment la droite se corrige toute seule (exemple sur 2 voitures)

Imagine qu'on n'ait que **2 voitures** et qu'on démarre à zéro (`theta0 = 0`, `theta1 = 0`, donc la droite prédit `0 €` partout) :

| Voiture | km (ramené entre 0 et 1) | Vrai prix | Prix prédit | Erreur (`prédit - vrai`) |
|---|---|---|---|---|
| Voiture 1 | `0,2` | `7 000` | `0` | **`-7 000`** |
| Voiture 2 | `0,8` | `5 000` | `0` | **`-5 000`** |

1. **Moyenne des erreurs** = `(-7 000 + -5 000) / 2 = -6 000`.
   La droite est trop basse de 6 000 en moyenne. On ne la monte pas d'un coup : on fait un petit pas (ex. `learningRate = 0,5`, donc la moitié : `-3 000`).
   On **soustrait** ce pas : `theta0 = 0 - (-3 000) = +3 000`. La droite monte !
2. **Pour la pente (`theta1`)**, c'est pareil, mais on multiplie chaque erreur par le `km` de la voiture : une voiture loin à droite a plus de levier pour faire pivoter la droite.
   `(-7 000 × 0,2 + -5 000 × 0,8) / 2 = -2 700` → multiplié par `0,5` = `-1 350` → `theta1 = 0 - (-1 350) = +1 350`.
3. **On met à jour `theta0` et `theta1` en même temps** (sinon le calcul de `theta1` utiliserait déjà le nouveau `theta0` — le sujet appelle ça *simultaneous update*).
4. **On recommence 10 000 fois.** À chaque tour, l'erreur rétrécit jusqu'à ce que la droite ne bouge presque plus.

> 👉 **Teste dans `visuel.html` (Étape 2)** : clique sur **« +1 étape »** puis **« ▶ Lancer »** pour voir la droite pivoter toute seule jusqu'aux points.

---

## Étape 4 — Le seul piège du projet : pourquoi on divise les km par `240 000`

Dans `data.csv`, les `km` vont jusqu'à **`240 000`**.

Dans le calcul de `theta1`, on multiplie l'erreur par `km`. Avec des nombres aussi énormes, le premier pas est gigantesque (`+58 000 000`), le deuxième encore pire (`-75 000 000 000 000 000`), et Python finit par afficher `inf` / `nan`. La droite explose.

**La solution en 2 lignes :**
1. **Avant la boucle** : on divise tous les `km` par le plus grand (`240 000`). Tous les `km` sont maintenant entre `0` et `1`. La descente de gradient devient toute douce.
2. **Après la boucle** : comme on a entraîné sur `km / 240 000`, il suffit de diviser `theta1` par `240 000` pour retrouver la vraie pente en km normaux (`theta0` ne change pas).

> 👉 **Teste dans `visuel.html` (Étape 2)** : clique sur **« 💥 Voir sans normalisation »** pour voir l'explosion en 3 étapes.

---

## Étape 5 — Les 25 lignes de code, traduites en français

### 1. `train.py` (l'entraînement)

```python
import csv

# 1. Lire data.csv (on saute la 1re ligne "km,price")
with open("data.csv") as f:
    rows = list(csv.reader(f))[1:]
km = [float(r[0]) for r in rows]       # liste des 24 kilométrages
price = [float(r[1]) for r in rows]    # liste des 24 prix
m = len(km)                            # m = 24 (le nombre de voitures)

# 2. Normaliser : ramener tous les km entre 0 et 1
scale = max(km)                        # 240000.0
x = [k / scale for k in km]

# 3. Descente de gradient (formules exactes du sujet)
t0, t1, lr = 0.0, 0.0, 0.5
for _ in range(10000):
    err = [t0 + t1 * x[i] - price[i] for i in range(m)]   # prédit - réel
    tmp0 = lr * sum(err) / m                              # pas pour la hauteur
    tmp1 = lr * sum(err[i] * x[i] for i in range(m)) / m  # pas pour la pente
    t0, t1 = t0 - tmp0, t1 - tmp1                         # mise à jour simultanée

# 4. Dé-normaliser pour revenir aux vrais km
t1 /= scale

# 5. Sauvegarder les 2 nombres pour predict.py
with open("theta.txt", "w") as f:
    f.write(f"{t0} {t1}")
```

### 2. `predict.py` (la prédiction)

```python
# Lire theta0 et theta1 (ou 0 et 0 si pas encore entraîné)
try:
    t0, t1 = map(float, open("theta.txt").read().split())
except (FileNotFoundError, ValueError):
    t0, t1 = 0.0, 0.0

# Demander un kilométrage et appliquer theta0 + theta1 * km
try:
    km = float(input("Mileage: "))
    print(f"Estimated price: {t0 + t1 * km:.2f}")
except (ValueError, EOFError):
    print("Invalid mileage")
```

### 3. `bonus.py` (graphique + précision `R²`)

- `plt.scatter(km, price)` → affiche les 24 points.
- `plt.plot([0, max(km)], [t0, t0 + t1 * max(km)], "r")` → trace la droite rouge par-dessus.
- **`R² = 0,7330`** → veut dire que le kilométrage explique **73 %** des variations de prix (1 = parfait, 0 = aussi mauvais que de toujours répondre la moyenne).

---

## 🎤 Antisèche soutenance — Les 5 questions quasi certaines

1. **« Que vaut `m` dans les formules ? »**
   > Le nombre de voitures dans le fichier (`24`). Diviser par `m` fait simplement la **moyenne** des erreurs.

2. **« Pourquoi tu fais `t0, t1 = t0 - tmp0, t1 - tmp1` sur la même ligne ? »**
   > Pour la **mise à jour simultanée** : `tmp0` et `tmp1` doivent tous les deux être calculés avec les *anciennes* valeurs de `t0` et `t1` avant qu'on les modifie.

3. **« Pourquoi tu normalises les km ? »**
   > Parce que les km vont jusqu'à `240 000`. Multipliés par l'erreur dans `tmp1`, les pas deviennent énormes et la descente explose (`inf`). En divisant par `max(km)`, tout reste entre `0` et `1`, puis je divise `t1` par `max(km)` à la fin pour revenir à l'échelle réelle.

4. **« Que se passe-t-il si le `learningRate` est trop petit ou trop grand ? »**
   > Trop petit : ça converge très lentement (il faut beaucoup plus d'itérations). Trop grand (ici `≥ 2.0`) : on saute trop loin de l'autre côté de la solution à chaque étape et ça diverge.

5. **« Que donne `predict.py` avant l'entraînement ? Et pour `400 000 km` ? »**
   > Avant `train.py` : `theta0 = 0` et `theta1 = 0`, donc il renvoie `0.00` (demandé par le sujet). Pour `400 000 km`, la droite continue de descendre et prédit `-80` : c'est normal pour un modèle linéaire simple quand on sort de la zone des données (`22 899` à `240 000 km`).

---

## ✅ Tester en 10 secondes dans ton terminal

```bash
rm -f theta.txt
python3 predict.py   # tape 100000 → doit afficher 0.00
python3 train.py     # affiche theta0 ≈ 8499.60 et theta1 ≈ -0.02145
python3 predict.py   # tape 100000 → doit afficher 6354.70
```
