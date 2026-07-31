# Qualité de l'air — une année de mesures dans 5 villes

## Le projet en bref

Ce projet analyse **44 493 relevés** de qualité de l'air, enregistrés **toutes les heures pendant un an** (juillet 2025 → juillet 2026) dans 5 grandes villes : **Antananarivo, Paris, Londres, New York et Tokyo**. Huit polluants sont suivis : monoxyde de carbone (CO), monoxyde d'azote (NO), dioxyde d'azote (NO₂), ozone (O₃), dioxyde de soufre (SO₂), particules fines PM2,5 et PM10, et ammoniac (NH₃).

La qualité de l'air est résumée par l'indice **AQI**, une note de 1 à 5 :

| Indice | Qualité | Ce que ça veut dire |
|--------|---------|---------------------|
| 1 | **Bon** | On respire sans souci. |
| 2 | **Moyen** | Acceptable pour la plupart des gens. |
| 3 | **Sensible** | Les personnes fragiles (asthme, enfants, personnes âgées) peuvent être gênées. |
| 4 | **Mauvais** | Tout le monde peut ressentir des effets. |
| 5 | **Très mauvais** | Il vaut mieux éviter de sortir. |

**Sources du projet** : données brutes dans `air_quality.csv`, analyse pas à pas dans `analyse_air_quality.ipynb`, visualisations ci-dessous issues du dashboard (`dashboard/`).

## Vue d'ensemble

<table>
  <tr>
    <td align="center"><b>Relevés analysés</b><br><img src="dashboard/releve_analyse.png" width="100%"></td>
    <td align="center"><b>AQI moyen</b><br><img src="dashboard/aqi_moyen.png" width="100%"></td>
    <td align="center"><b>Ville la plus polluée</b><br><img src="dashboard/ville_pollue.png" width="100%"></td>
  </tr>
</table>

- **44 493 relevés** analysés, sans doublon ni valeur manquante (≈ 8 900 par ville).
- **AQI moyen global : 1,80** — l'air est globalement correct sur l'année.
- **Ville la plus polluée : Tokyo (2,24)** — deux fois plus élevé qu'Antananarivo.

---

## 1. Classement des villes

![AQI moyen par ville](dashboard/aqi_moyen_ville.png)

| Rang | Ville | AQI moyen | Appréciation |
|------|-------|-----------|--------------|
| 1 | **Antananarivo** | **1,11** | Quasiment toujours « Bon » |
| 2 | Paris | 1,73 | Moyen |
| 3 | New York | 1,94 | Moyen |
| 4 | Londres | 1,97 | Moyen |
| 5 | **Tokyo** | **2,24** | Le plus dégradé |

**Ce qu'il faut retenir**

- **Antananarivo a l'air le plus sain** (1,11) : moins de voitures, moins d'usines, moins de grandes artères de circulation que les mégalopoles.
- **Tokyo a l'air le plus dégradé (2,24)** : embouteillages, activité industrielle et fort ensoleillement, qui favorise la formation de l'ozone.

---

## 2. Évolution dans le temps

### Au jour le jour

![Évolution quotidienne de l'AQI moyen](dashboard/evolution_quotidien_aqi_moyen.png)

### Mois par mois

![Évolution mensuelle de l'AQI moyen par ville](dashboard/evolution_mensuelle_aqi_moyen.png)

**Ce qu'il faut retenir**

- **Le printemps est la saison la plus critique** pour les 4 villes de l'hémisphère nord (mars-avril) : reprise du trafic, pollens, météo qui piège les polluants au sol.
  - Tokyo monte jusqu'à **3,02 en avril** (« Sensible ») ;
  - Londres à **2,47** en avril, New York à **2,31** ;
  - Paris est au plus haut en **mars (2,12)**.
- **L'été est la saison la plus saine** : juillet pour Londres (1,74) et Tokyo (1,73), octobre pour New York (1,67), **novembre pour Paris (1,44)**, la meilleure note de l'année.
- **Antananarivo suit le calendrier inverse** (hémisphère sud) : ses pires mois sont **août (1,31)**, en saison sèche, et son meilleur mois est **janvier (1,00)**, en pleine saison des pluies — la pluie lave naturellement l'atmosphère.

---

## 3. Rythme journalier

### L'indice AQI heure par heure

![AQI moyen par heure de la journée](dashboard/aqi_moyen_heure.png)

### Le comportement des polluants clés (NO₂, CO, O₃)

![Profil horaire — NO2, CO et O3](dashboard/profil_horaire_co_o3_no2.png)

**Ce qu'il faut retenir**

- L'air est **le plus mauvais en fin d'après-midi, vers 15h** (note moyenne 2,08), et **le meilleur tôt le matin, vers 7h** (1,60).
- **Pourquoi ce pic ?** Deux causes s'additionnent : la circulation de la journée a libéré beaucoup de polluants, et le soleil de l'après-midi déclenche des réactions chimiques qui fabriquent de l'**ozone**. Le graphique le montre nettement : l'ozone monte en flèche à 15h (80 µg/m³) pendant que le dioxyde d'azote, lui, redescend — il a déjà été « consommé » par ces réactions.
- Le NO₂ suit les heures de pointe du trafic : pic le matin vers **8h** (6,1 µg/m³), minimum à 15h.

---

## 4. La signature de chaque ville

![Concentrations moyennes par ville](dashboard/concentration_moyen_ville.png)

Concentration totale moyenne (somme des 8 polluants) : **New York 273,5 µg/m³ > Tokyo 263,1 > Londres 228,0 > Paris 219,6 > Antananarivo 153,7 µg/m³**.

Chaque ville a ses propres « ingrédients » de pollution, qui racontent son mode de vie :

| Ville | Signature | Indice |
|-------|-----------|--------|
| **Tokyo** | Ozone, PM10, dioxyde de soufre | Ville dense, industrielle et très ensoleillée |
| **New York** | Monoxyde de carbone (176 µg/m³) et PM2,5 les plus élevés | Moteurs qui tournent, chauffages, grande ville américaine |
| **Londres** | Dioxyde d'azote le plus élevé (8,0 µg/m³) | Polluant qu'on respire près des pots d'échappement |
| **Paris** | Ammoniac le plus élevé (2,2 µg/m³) | Influence des zones agricoles environnantes |
| **Antananarivo** | Taux les plus bas partout, mais CO proportionnellement élevé par rapport au NO₂ | Feux (brûlage de déchets, foyers) ou véhicules anciens plutôt que trafic intense |

---

## 5. Liens entre polluants

### Corrélations

![Corrélations entre polluants](dashboard/correlation_polluant.png)

### Particules fines et grosses particules

![PM2,5 et PM10](dashboard/pm2.5_pm10.png)

**Ce qu'il faut retenir**

- **Les PM2,5 et les PM10 évoluent presque toujours ensemble (0,95 sur 1)** : mêmes sources (gaz d'échappement, fumée, poussière). Là où il y a les unes, il y a les autres.
- **Le dioxyde d'azote monte et descend avec le monoxyde de carbone et le dioxyde de soufre (0,58)** : ces trois polluants sortent ensemble des pots d'échappement et des cheminées — la signature de la circulation et du chauffage.
- **Le CO et le SO₂ ne sont pas très liés (0,19)** : le premier dépend surtout des moteurs et des feux, le second du fioul et du charbon brûlés par les usines et le chauffage.

---

## 6. Épisodes de pollution

![Répartition des relevés par catégorie de qualité d'air](dashboard/categorie_qualite_air.png)

| Catégorie | Relevés | Part du temps |
|-----------|---------|---------------|
| Bon | 15 681 | 35,2 % |
| Moyen | 22 493 | 50,6 % |
| Sensible | 5 872 | 13,2 % |
| Mauvais | 408 | 0,9 % |
| Très mauvais | 39 | 0,1 % |

**Ce qu'il faut retenir**

- **La bonne nouvelle : l'air est « Bon » ou « Moyen » 86 % du temps.** Les pics de pollution restent rares.
- **13,2 % des heures** sont « Sensibles » : les personnes fragiles doivent être prudentes.
- **Environ 1 % des heures** sont « Mauvais » ou « Très mauvais » : rare, mais réel.

**Les pires jours de l'année** :

| Ville | Date | AQI |
|-------|------|-----|
| Londres | 27 mai 2026 | 5 — Très mauvais |
| Tokyo | 14 mai 2026 | 5 — Très mauvais |
| New York | 17 juillet 2026 | 5 — Très mauvais |
| Paris | 27 avril 2026 | 4 — Mauvais |
| Antananarivo | 26 août 2025 | 3 — Sensible |

- **Londres, Tokyo et New York** ont chacune connu une journée « Très mauvais » entre mai et juillet 2026.
- **Paris** a plafonné à « Mauvais » le 27 avril 2026.
- **Antananarivo n'a jamais dépassé « Sensible »** de toute l'année ; son pire jour tombe en pleine saison sèche.

---

## Synthèse et recommandations

### Les 5 choses à retenir

1. **Antananarivo a l'air le plus sain** (1,11) ; **Tokyo l'air le plus dégradé** (2,24). Paris, New York et Londres sont entre les deux.
2. **Le printemps (mars-avril) est la saison la plus critique** dans l'hémisphère nord, avec une note qui monte jusqu'à 3,02 à Tokyo. À Antananarivo, c'est l'inverse : la saison sèche (juillet-août) est la plus mauvaise, la saison des pluies la meilleure.
3. **L'air est le plus mauvais en fin d'après-midi (vers 15h, heure locale)**, à cause des activités de la journée combinées au soleil de l'après-midi.
4. **La circulation et la combustion** sont à l'origine d'une grande partie de la pollution des grandes villes : les polluants des pots d'échappement montent et descendent ensemble.
5. **Les pics « Mauvais » ou « Très mauvais » sont rares (environ 1 % du temps)**, mais ils existent vraiment à Londres, Tokyo et New York — jamais à Antananarivo.

### Recommandations

- **Tokyo, Londres, New York** : agir en priorité sur la circulation et la qualité des carburants, et surveiller l'ozone en été.
- **Antananarivo** : surveiller la saison sèche et se pencher sur la combustion incomplète (monoxyde de carbone élevé par rapport au reste) — vieux véhicules, brûlage de déchets.
- **Pour aller plus loin** : croiser ces données avec la météo (température, vent, pluie), étudier en détail les pics de mai-juillet 2026, ou construire un modèle qui prédit la qualité de l'air à partir de l'heure et de la météo.
