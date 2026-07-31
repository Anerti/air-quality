#!/usr/bin/env python3
"""Génère le notebook analyse_air_quality.ipynb (Colab-ready)."""
import json
from pathlib import Path

OUT = Path("/home/anerti/Downloads/IA1-air-quality/analyse_air_quality.ipynb")


def md(src):
    return {"cell_type": "markdown", "metadata": {}, "source": src}


def code(src):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": src}


cells = []

# ---------------------------------------------------------------- intro
cells.append(md("""# Analyse de la qualité de l'air — Projet IA1

**De quoi parle ce notebook ?** D'un an de mesures de la qualité de l'air, prises
toutes les heures, dans 5 grandes villes : **Antananarivo, Paris, Londres, New York
et Tokyo**. Au total, plus de 44 000 mesures ont été relevées entre juillet 2025
et juillet 2026.

**Comment lire la qualité de l'air ?** On utilise l'indice **AQI**, une note de
1 à 5 :

- 1 = **Bon** : on respire sans souci ;
- 2 = **Moyen** : acceptable pour la plupart des gens ;
- 3 = **Sensible** : les personnes fragiles (asthme, enfants, personnes âgées) peuvent être gênées ;
- 4 = **Mauvais** : tout le monde peut ressentir des effets ;
- 5 = **Très mauvais** : il vaut mieux éviter de sortir."""))

# ---------------------------------------------------------------- imports + load
cells.append(code("""# Import des librairies et chargement du fichier CSV
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)
os.makedirs("figures", exist_ok=True)

CSV_PATH = "air_quality.csv"
if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(
        "Fichier introuvable : " + CSV_PATH + " — placez le CSV dans le même dossier que ce notebook."
    )

df = pd.read_csv(CSV_PATH)
print("Fichier chargé :", CSV_PATH)"""))

# ---------------------------------------------------------------- apercu
cells.append(code("""# Aperçu des données : dimensions, premières lignes, types et statistiques
print("Dimensions :", df.shape)
display(df.head())
print(df.info())
display(df.describe().round(2))"""))

# ---------------------------------------------------------------- nettoyage
cells.append(md("""## 1. Préparation des données

On convertit les dates en format lisible, on crée les colonnes utiles (heure locale,
mois, date, catégorie AQI) et on vérifie la qualité des données."""))

cells.append(code("""# Préparation : conversion des dates, heure locale, mois, catégorie AQI et contrôle qualité
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Les mesures sont enregistrées en heure universelle (UTC) : on les convertit en
# heure locale de chaque ville avant toute analyse horaire
tz = {"Paris": 1, "Londres": 0, "New York": -4, "Tokyo": 9, "Antananarivo": 3}
df["hour"] = (df["timestamp"].dt.hour + df["city"].map(tz)) % 24
df["month"] = df["timestamp"].dt.month
df["date"] = (df["timestamp"] + pd.to_timedelta(df["city"].map(tz), unit="h")).dt.date

aqi_labels = {1: "Bon", 2: "Moyen", 3: "Sensible", 4: "Mauvais", 5: "Très mauvais"}
df["aqi_label"] = df["aqi"].map(aqi_labels)

print("Doublons :", df.duplicated().sum())
print("Valeurs manquantes :", df.isna().sum().sum())
print("Période couverte :", df["timestamp"].min(), "→", df["timestamp"].max())
print()
print("Mesures par ville :")
print(df.groupby("city").size())"""))

# ---------------------------------------------------------------- section 2
cells.append(md("""## 2. Vue d'ensemble — classement des villes

La note moyenne de chaque ville donne une première photographie de la qualité de l'air."""))

cells.append(code("""# Classement des villes selon l'AQI moyen (graphique et tableau)
ranking = df.groupby("city")["aqi"].mean().sort_values()

fig, ax = plt.subplots(figsize=(9, 5))
ranking.plot(kind="barh", color="#4C72B0", ax=ax)
ax.set_title("AQI moyen par ville (1 = Bon, 5 = Très mauvais)")
ax.set_xlabel("AQI moyen")
ax.set_ylabel("")
for i, v in enumerate(ranking.values):
    ax.text(v + 0.02, i, f"{v:.2f}", va="center")
plt.tight_layout()
plt.savefig("figures/01_classement_aqi.png", dpi=150, bbox_inches="tight")
plt.show()

print(ranking.round(2).to_frame("AQI moyen"))"""))

cells.append(md("""### Ce qu'il faut retenir — classement des villes

Si on regarde la note moyenne sur l'année, le résultat est très net :

- **Antananarivo est la ville où l'air est le plus sain** (note moyenne 1,11 — quasiment toujours « Bon »).
- **Tokyo est la ville où l'air est le plus dégradé** (note moyenne 2,24 — deux fois plus élevée qu'Antananarivo).
- Entre les deux, on trouve Paris (1,73), New York (1,94) et Londres (1,97).

**Pourquoi un tel écart ?** Antananarivo a beaucoup moins de voitures, moins d'usines
et moins de grandes artères de circulation que les mégalopoles comme Tokyo. À l'inverse,
Tokyo cumule les embouteillages, l'activité industrielle et un fort ensoleillement,
ce qui favorise la formation de certains polluants (comme l'ozone)."""))

# ---------------------------------------------------------------- section 3
cells.append(md("""## 3. Évolution au fil des saisons

Une année complète de mesures permet d'observer les cycles saisonniers et les épisodes.
Pour y voir plus clair, on lisse les courbes jour par jour (moyenne sur 7 jours), puis
on regarde l'AQI moyen par mois."""))

cells.append(code("""# Évolution temporelle : AQI quotidien lissé (moyenne glissante 7 jours) + heatmap AQI moyen par mois et par ville
fig, ax = plt.subplots(figsize=(13, 6))
for city, g in df.groupby("city"):
    daily = g.set_index("timestamp")["aqi"].resample("D").mean().rolling(7, min_periods=1).mean()
    ax.plot(daily.index, daily.values, label=city, linewidth=1.2)
ax.set_title("AQI moyen — moyenne glissante hebdomadaire par ville (juil. 2025 – juil. 2026)")
ax.set_xlabel("")
ax.set_ylabel("AQI")
ax.legend()
plt.tight_layout()
plt.savefig("figures/02_evolution_aqi.png", dpi=150, bbox_inches="tight")
plt.show()

pivot = df.pivot_table(index="month", columns="city", values="aqi", aggfunc="mean")
fig, ax = plt.subplots(figsize=(10, 5))
sns.heatmap(pivot, annot=True, fmt=".2f", cmap="YlOrRd", ax=ax,
            cbar_kws={"label": "AQI moyen"})
ax.set_title("AQI moyen par mois et par ville")
plt.tight_layout()
plt.savefig("figures/03_aqi_mois_ville.png", dpi=150, bbox_inches="tight")
plt.show()"""))

cells.append(md("""### Ce qu'il faut retenir — saisonnalité

**Pour les 4 villes de l'hémisphère nord** (Paris, Londres, New York, Tokyo),
l'air est le plus dégradé **au printemps**, en mars et avril. C'est le moment où
les gens recommencent à rouler, à chauffer, où les pollens arrivent, et où la météo
piège parfois les polluants au sol.

Quelques exemples :

- Tokyo monte jusqu'à **3,02 en avril** (« Sensible ») ;
- Londres à **2,47** en avril ;
- New York à **2,31** ;
- Paris est au plus haut en **mars (2,12)**, puis redescend.

En été, l'air s'améliore. Les meilleurs mois sont **juillet pour Londres et Tokyo**,
**octobre pour New York** et **novembre pour Paris** (note 1,44 — la meilleure de l'année).

**Antananarivo suit le calendrier inverse**, parce qu'elle est dans l'hémisphère sud :
ses pires mois sont **juillet et août** (saison sèche et fraîche, avec note 1,30-1,31),
et ses meilleurs mois sont **janvier et février**, en pleine saison des pluies — la pluie
lave naturellement l'atmosphère."""))

# ---------------------------------------------------------------- section 4
cells.append(md("""## 4. Rythme journalier

Quand la pollution est-elle la plus forte dans la journée ? On regarde l'AQI moyen
par heure de la journée (heure locale de chaque ville), puis le comportement de trois
polluants clés (CO, NO2, O3)."""))

cells.append(code("""# Rythme journalier : AQI moyen par heure locale et par ville + profils horaires de CO, NO2 et O3
fig, ax = plt.subplots(figsize=(11, 5))
hourly = df.groupby(["hour", "city"])["aqi"].mean().unstack()
hourly.plot(ax=ax, marker="o", markersize=3, linewidth=1.4)
ax.set_title("AQI moyen par heure de la journée et par ville (heure locale)")
ax.set_xlabel("Heure (locale)")
ax.set_ylabel("AQI moyen")
ax.set_xticks(range(0, 24, 2))
plt.tight_layout()
plt.savefig("figures/04_aqi_heure.png", dpi=150, bbox_inches="tight")
plt.show()

fig, axes = plt.subplots(1, 3, figsize=(15, 4), sharex=True)
for ax, pol in zip(axes, ["co", "no2", "o3"]):
    g = df.groupby("hour")[pol].mean()
    ax.plot(g.index, g.values, marker="o", markersize=3, color="#C44E52")
    ax.set_title(f"{pol.upper()} moyen par heure (heure locale)")
    ax.set_xlabel("Heure (locale)")
    ax.set_xticks(range(0, 24, 4))
plt.tight_layout()
plt.savefig("figures/05_polluants_heure.png", dpi=150, bbox_inches="tight")
plt.show()"""))

cells.append(md("""### Ce qu'il faut retenir — rythme journalier

L'air n'est pas pareil selon l'heure de la journée. Les mesures sont enregistrées en
heure universelle (UTC) ; on les a donc converties en heure locale de chaque ville
avant de calculer les moyennes. Sur l'année et les 5 villes :

- L'air est le plus mauvais **en fin d'après-midi, vers 15h** (note moyenne 2,08) ;
- L'air est le meilleur **tôt le matin, vers 7h** (note moyenne 1,60).

**Pourquoi ce pic en fin d'après-midi ?** Deux choses s'additionnent : la journée de
travail et de circulation a libéré beaucoup de polluants, et le soleil de l'après-midi
déclenche des réactions chimiques qui fabriquent de l'ozone (un polluant qui apparaît
quand il fait chaud et ensoleillé). Le graphique le montre bien : l'ozone monte en
flèche l'après-midi, pendant que le dioxyde d'azote (lié aux moteurs) redescend.

À noter : ce profil global cache des différences entre villes. Dans les mégalopoles,
le pic du matin (avec les embouteillages) peut être très marqué lui aussi — le premier
graphique permet de voir ces nuances ville par ville."""))

# ---------------------------------------------------------------- section 5
cells.append(md("""## 5. Profil des polluants par ville

Chaque ville a sa « signature » de pollution. Le graphique ci-dessous montre les
concentrations moyennes (couleur normalisée par polluant, texte = valeur brute en µg/m³)."""))

cells.append(code("""# Profil des polluants par ville : heatmap des concentrations moyennes (couleur normalisée, texte = valeur brute)
pols = ["co", "no", "no2", "o3", "so2", "pm2_5", "pm10", "nh3"]
means = df.groupby("city")[pols].mean()
norm = (means - means.min()) / (means.max() - means.min())

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(norm, annot=means.round(1), fmt=".1f", cmap="viridis", ax=ax,
            cbar_kws={"label": "Intensité relative"})
ax.set_title("Concentrations moyennes par ville (couleur normalisée, texte = valeur brute)")
plt.tight_layout()
plt.savefig("figures/06_polluants_ville.png", dpi=150, bbox_inches="tight")
plt.show()"""))

cells.append(md("""### Ce qu'il faut retenir — signature de chaque ville

Chaque ville a ses propres « ingrédients » de pollution, ce qui raconte quelque chose
de son mode de vie :

- **Tokyo** se distingue par un fort taux d'**ozone** (le polluant lié au soleil et à la chaleur) et de **particules fines épaisses (PM10)**, ainsi que du dioxyde de soufre (souvent lié à la combustion de charbon ou de fioul). C'est une ville dense, industrielle, et très ensoleillée.
- **New York** a le **monoxyde de carbone** le plus élevé (signe de moteurs qui tournent et de chauffages) et beaucoup de **particules fines (PM2,5)**, typiques des grandes villes américaines.
- **Londres** a le **dioxyde d'azote (NO2)** le plus haut, un polluant qu'on respire près des pots d'échappement.
- **Paris** se remarque par l'**ammoniac**, qu'on retrouve souvent dans l'air près des zones agricoles et de la campagne environnante.
- **Antananarivo** a les taux les plus bas partout, mais son monoxyde de carbone reste proportionnellement élevé par rapport à son NO2 très faible. Cela évoque des feux (brûlage de déchets, foyers) ou des véhicules anciens, plutôt qu'un trafic intense."""))

# ---------------------------------------------------------------- section 6
cells.append(md("""## 6. Liens entre polluants

Les polluants émis par les mêmes sources évoluent ensemble. Le graphique ci-dessous
met en évidence ces liens."""))

cells.append(code("""# Liens entre polluants : matrice de corrélation + top des paires les plus corrélées
corr = df[pols].corr()

fig, ax = plt.subplots(figsize=(9, 7))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm",
            vmin=-1, vmax=1, ax=ax)
ax.set_title("Matrice de corrélation entre polluants")
plt.tight_layout()
plt.savefig("figures/07_correlations.png", dpi=150, bbox_inches="tight")
plt.show()

corr_pairs = corr.abs().unstack().sort_values(ascending=False)
seen = set()
top = []
for (a, b), v in corr_pairs.items():
    if a != b and (b, a) not in seen:
        seen.add((a, b))
        top.append((a, b, corr.loc[a, b]))
print("Top 6 des paires de polluants les plus corrélées :")
for a, b, v in top[:6]:
    print(f"  {a} ↔ {b} : {v:+.2f}")"""))

cells.append(md("""### Ce qu'il faut retenir — liens entre polluants

**Premier constat : particules fines et grosses particules vont presque toujours
ensemble (indice 0,95 sur 1).** C'est logique : elles proviennent des mêmes sources
(gaz d'échappement, fumée, poussière). Là où il y en a, il y a les autres.

**Deuxième constat : le dioxyde d'azote monte et descend en même temps que le
monoxyde de carbone et le dioxyde de soufre (indices autour de 0,58).**
Concrètement, ces trois polluants sortent ensemble des tuyaux d'échappement et des
cheminées. Quand l'un augmente, les autres suivent — c'est la signature de la
pollution des grandes villes : voitures, camions, chauffage.

À l'inverse, le monoxyde de carbone et le dioxyde de soufre ne sont pas très liés
(seulement 0,19) : le premier dépend surtout des moteurs et des feux, le second
plutôt du fioul et du charbon brûlés par les usines ou le chauffage."""))

# ---------------------------------------------------------------- section 7
cells.append(md("""## 7. Épisodes de pollution

Combien de temps l'air est-il mauvais ? Quels sont les pires épisodes de l'année ?"""))

cells.append(code("""# Épisodes de pollution : distribution de l'AQI, part par catégorie, pire jour par ville et catégories par ville
fig, ax = plt.subplots(figsize=(9, 5))
sns.countplot(data=df, x="aqi", hue="aqi", order=sorted(df["aqi"].unique()),
              palette="RdYlGn_r", legend=False, ax=ax)
ax.set_title("Distribution de l'indice AQI (1 = Bon → 5 = Très mauvais)")
ax.set_xlabel("AQI")
ax.set_ylabel("Nombre d'heures")
for p in ax.patches:
    ax.annotate(f"{p.get_height():,}", (p.get_x() + p.get_width() / 2, p.get_height()),
                ha="center", va="bottom", fontsize=9)
plt.tight_layout()
plt.savefig("figures/08_distribution_aqi.png", dpi=150, bbox_inches="tight")
plt.show()

pct = df["aqi"].value_counts(normalize=True).sort_index().mul(100)
print("Part des heures par catégorie :")
print(pct.round(1).to_frame("Part (%)"))

worst = df.loc[df.groupby("city")["aqi"].idxmax(), ["city", "date", "aqi"]]
print()
print("Pire jour de l'année par ville :")
print(worst.sort_values("aqi", ascending=False).to_string(index=False))

fig, ax = plt.subplots(figsize=(10, 5))
sns.countplot(data=df, x="city", hue="aqi_label",
              hue_order=["Bon", "Moyen", "Sensible", "Mauvais", "Très mauvais"],
              palette="RdYlGn_r", ax=ax)
ax.set_title("Répartition des catégories de qualité de l'air par ville")
ax.set_xlabel("")
ax.legend(title="Qualité de l'air", loc="upper right")
plt.tight_layout()
plt.savefig("figures/09_categories_ville.png", dpi=150, bbox_inches="tight")
plt.show()"""))

cells.append(md("""### Ce qu'il faut retenir — quand l'air devient mauvais ?

**La bonne nouvelle d'abord :** sur l'ensemble de l'année et des 5 villes, l'air est
**« Bon » ou « Moyen » 86 % du temps** (35,2 % « Bon » + 50,6 % « Moyen »). Les pics
de pollution restent rares.

**Les moments où il faut faire attention :**

- **13,2 % des heures** sont notées « Sensible » (les personnes fragiles doivent être prudentes) ;
- **Environ 1 % des heures** sont notées « Mauvais » ou « Très mauvais » — c'est rare, mais ça arrive.

**Les pires jours de l'année**, dans chaque ville :

- **Londres, Tokyo, New York** ont connu chacune une journée classée « Très mauvais » (note 5) entre mai et juillet 2026 ;
- **Paris** a plafonné à « Mauvais » (note 4) le 27 avril 2026 ;
- **Antananarivo** n'a **jamais dépassé le niveau « Sensible »** sur toute l'année. Son pire jour a été le 26 août 2025, en pleine saison sèche."""))

# ---------------------------------------------------------------- synthese
cells.append(md("""## Synthèse et recommandations

### Les 5 choses à retenir

1. **Antananarivo a l'air le plus sain** (note moyenne 1,11) ; Tokyo l'air le plus dégradé (2,24). Paris, New York et Londres sont entre les deux.
2. **Le printemps (mars-avril) est la saison la plus critique** dans les 4 villes de l'hémisphère nord, avec une note qui monte jusqu'à 3,02 à Tokyo. À Antananarivo, c'est l'inverse : la saison sèche (juillet-août) est la plus mauvaise, la saison des pluies la meilleure.
3. **L'air est le plus mauvais en fin d'après-midi (vers 15h en heure locale)**, à cause des activités de la journée combinées au soleil de l'après-midi.
4. **Les voitures et la combustion** sont responsables d'une grande partie de la pollution des grandes villes : les polluants des pots d'échappement montent et descendent ensemble.
5. **Les pics « Mauvais » ou « Très mauvais » sont rares (environ 1 % du temps)**, mais ils existent vraiment à Londres, Tokyo et New York. Antananarivo, elle, n'a jamais dépassé le niveau « Sensible ».

### Recommandations

- **Tokyo, Londres, New York** : agir en priorité sur la circulation et la qualité des carburants, et surveiller l'ozone en été.
- **Antananarivo** : surveiller la saison sèche, et se pencher sur la combustion incomplète (monoxyde de carbone élevé par rapport au reste) — par exemple les vieux véhicules ou le brûlage de déchets.
- **Pour aller plus loin** : croiser ces données avec la météo (température, vent, pluie), étudier en détail les pics de mai-juillet 2026, ou construire un petit modèle qui prédit la qualité de l'air à partir de l'heure et de la météo."""))

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "venv", "name": "venv"},
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

OUT.write_text(json.dumps(nb, ensure_ascii=False, indent=1))
print(f"OK — {len(cells)} cellules écrites dans {OUT}")
