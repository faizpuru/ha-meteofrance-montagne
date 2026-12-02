# Météo-France Montagne pour Home Assistant

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=for-the-badge)](https://github.com/hacs/integration)
[![GitHub Release](https://img.shields.io/github/release/faizpuru/ha-meteofrance-montagne.svg?style=for-the-badge)](https://github.com/faizpuru/ha-meteofrance-montagne/releases)
[![License](https://img.shields.io/github/license/faizpuru/ha-meteofrance-montagne.svg?style=for-the-badge)](LICENSE)

Intégration Home Assistant pour consulter les **Bulletins d'estimation du Risque d'Avalanche (BRA)** de Météo-France. Surveillez les conditions de neige et le risque d'avalanche dans tous les massifs montagneux français (Alpes, Pyrénées, Corse).

## 🚀 Installation rapide

[![Rajouter le dépôt dans HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=faizpuru&repository=ha-meteofrance-montagne&category=integration)
[![Ajouter l'intégration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=meteofrance_montagne)


## ✨ Fonctionnalités

- 🚨 **Risque d'avalanche actuel** : Échelle européenne 1-5 avec pictogrammes officiels
- 📅 **Prévision du risque** : Estimation pour le lendemain (J+1 ou J+2)
- ❄️ **Enneigement** : Limites d'enneigement nord et sud avec hauteurs de neige par altitude
- 🌨️ **Neige fraîche** : Mesures quotidiennes de cumuls de neige
- 🏔️ **Stabilité du manteau neigeux** : Situations avalancheuses typiques (SAT)
- 🌤️ **Météo montagne** : Prévisions avec températures, vent et temps sensible
- 🧊 **Qualité de la neige** : Description de l'état du manteau neigeux
- 🖼️ **6 images PNG** : Rose des pentes, risques, enneigement, graphiques, météo
- 📍 **Observations terrain** : Relevés quotidiens des stations du réseau nivo-météorologique (hauteur de neige, neige fraîche, températures, type de neige, risque estimé par l'observateur)

## 📦 Installation

### Prérequis : Obtenir un token API Météo-France (gratuit)

1. Créez un compte sur [https://portail-api.meteofrance.fr](https://portail-api.meteofrance.fr/web/fr/api/DonneesPubliquesBRA)
2. Souscrivez à l'API **"Données Publiques BRA"** (gratuite)
3. Générez une **clé API** (« API Key ») depuis votre espace personnel et copiez-la. N'utilisez pas un jeton OAuth2 : il expire au bout d'une heure.

### Via HACS (recommandé)

1. Ouvrez HACS dans Home Assistant
2. Allez dans **"Intégrations"**
3. Cliquez sur les **trois points** en haut à droite
4. Sélectionnez **"Dépôts personnalisés"**
5. Ajoutez l'URL : `https://github.com/faizpuru/ha-meteofrance-montagne`
6. Sélectionnez la catégorie **"Intégration"**
7. Cliquez sur **"Ajouter"**
8. Recherchez **"Météo-France Montagne"** dans HACS
9. Cliquez sur **"Télécharger"**
10. **Redémarrez Home Assistant**

### Installation manuelle

1. Téléchargez la dernière release depuis [GitHub](https://github.com/faizpuru/ha-meteofrance-montagne/releases)
2. Copiez le dossier `custom_components/meteofrance_montagne` dans votre dossier `custom_components`
3. Redémarrez Home Assistant

## ⚙️ Configuration

### Première utilisation

1. Allez dans **Paramètres > Appareils et Services**
2. Cliquez sur **"Ajouter une intégration"**
3. Recherchez **"Météo-France Montagne"**
4. Entrez votre **token API Météo-France**
5. Sélectionnez la **chaîne de montagnes** puis le **massif** à surveiller
6. Cochez si vous le souhaitez des **stations d'observation** du massif

Chaque massif apparaît comme un appareil qui regroupe ses 20 entités.

### Ajouter d'autres massifs

1. Allez dans **Paramètres > Appareils et Services > Météo-France Montagne**
2. Cliquez sur **"Ajouter un massif"**
3. Sélectionnez une chaîne de montagnes puis un massif
4. Cochez si vous le souhaitez des stations d'observation du massif

Pour retirer un massif, supprimez-le depuis la même page : ses entités sont supprimées avec lui.

### Stations d'observation

Les stations sont celles du réseau nivo-météorologique de Météo-France, tenues le plus souvent par les pisteurs des stations de ski. À l'ajout d'un massif, l'intégration propose de cocher celles qui s'y trouvent, avec leur altitude. Le massif de Chartreuse n'en a pas.

Pour changer les stations d'un massif déjà configuré :
1. Allez dans **Paramètres > Appareils et Services > Météo-France Montagne**
2. Cliquez sur la **roue crantée ⚙** de la ligne du massif (infobulle « Modifier les stations »)
3. Cochez ou décochez les stations : celles décochées sont supprimées avec leurs entités

Chaque station apparaît comme un appareil, rattaché à celui du massif, qui regroupe ses 10 sensors. Les observations viennent d'un [fichier public](https://www.data.gouv.fr/datasets/archive-reseau-nivo-meteorologique) qui ne demande pas de token.

### Modifier le token API

1. Allez dans **Paramètres > Appareils et Services > Météo-France Montagne**
2. Cliquez sur **"Reconfigurer"**
3. Entrez le nouveau token

Si Météo-France refuse le token, Home Assistant vous demande automatiquement d'en saisir un nouveau.

> ⚠️ **Note** : Le changement de token affectera tous vos massifs configurés.

## 🎯 Entités créées

Pour chaque massif configuré, l'intégration crée **12 sensors**, **1 binary sensor** et **6 images** :

### 📊 Sensors

Les attributs de texte (commentaires, analyse de la stabilité, qualité de la neige…) gardent les retours à la ligne du bulletin, qui séparent ses paragraphes et ses listes. Les états tiennent sur une ligne.

Météo-France ne publie pas de bulletin tous les jours, surtout en début de saison : l'API renvoie alors le dernier bulletin publié. Les entités du massif ont un attribut `bulletin_expire`, à `true` une fois sa validité passée ; le risque et l'avis de risque fort n'ont alors plus de valeur, les autres données (enneigement, neige fraîche, textes) restent celles du dernier bulletin.

Les capteurs à liste de valeurs (risque, stabilité, météo, temps observé, neige en surface) ont pour état le code de Météo-France, que Home Assistant affiche traduit. Dans une automatisation, comparez le code (`"61"`) ; dans un message, affichez le texte avec `state_translated()`. Les codes et leurs libellés sont listés dans [États des capteurs à liste de valeurs](#-états-des-capteurs-à-liste-de-valeurs).

#### 1. Risque Avalanche (`sensor.{massif}_risque_avalanche`)
- **État** : Niveau de risque sur l'échelle européenne, de `1` à `5`. L'interface l'affiche en texte (Faible, Limité, Marqué, Fort, Très fort). Sans valeur une fois la validité du bulletin passée (`date_validite`), tant qu'aucun nouveau bulletin n'est publié.
- **Image** : Pictogramme officiel du niveau de risque
- **Attributs** :
  - `risque_max_valeur` : Niveau numérique (1-5)
  - `risque_max_texte` : Texte descriptif (Faible, Limité, Marqué, Fort, Très Fort)
  - `risque_max_couleur` : Couleur hexadécimale (#CCFF66, #FFFF00, #FF9900, #FF0000, #990000)
  - `resume` : Résumé de la situation
  - `commentaire` : Commentaire général
  - `departs_spontanes` : Risque de départs naturels
  - `declenchements_skieurs` : Risque de déclenchements accidentels
  - `avis` : Avis officiel, vide ou « fort risque d'avalanche » / « très fort risque d'avalanche »
  - `date_validite` : Fin de validité du bulletin. Le bulletin est rédigé vers 16h et le risque vaut pour le lendemain, jusqu'à 18h.
  - `amendement` : `true` si le bulletin a été corrigé
  - `date_diffusion` : Date de diffusion du bulletin, qui change quand il est corrigé
  - `altitude_limite_m` : Altitude de séparation des zones (si 2 zones d'altitude)
  - `zones` : Liste des zones de risque, séparées par l'altitude ou par l'orientation
    ```json
    // Cas 1 : 2 zones distinctes
    [
      {
        "valeur": "3",
        "texte": "Marqué",
        "couleur": "#FF9900",
        "altitude": "<2500m",
        "evolution": "stable"
      },
      {
        "valeur": "4",
        "texte": "Fort",
        "couleur": "#FF0000",
        "altitude": ">2500m"
      }
    ]

    // Cas 2 : 2 zones géographiques (E/O ou S/N, sans altitude)
    [
      {"valeur": "3", "texte": "Marqué", "couleur": "#FF9900", "localisation": "E"},
      {"valeur": "2", "texte": "Limité", "couleur": "#FFFF00", "localisation": "O"}
    ]

    // Cas 3 : Risque uniforme (pas d'attribut altitude)
    [
      {
        "valeur": "3",
        "texte": "Marqué",
        "couleur": "#FF9900"
      }
    ]
    ```
  - `pentes_dangereuses_N`, `pentes_dangereuses_NE`, etc. : Orientations à risque (true/false)
  - `pentes_commentaire` : Commentaire sur les pentes
  - `last_update` : Date du bulletin

#### 2. Risque Avalanche Prévision (`sensor.{massif}_risque_avalanche_prevision`)
- **État** : Niveau de risque prévu, de `1` à `5`, affiché en texte dans l'interface. Sans valeur une fois le jour prévu (`date_prevision`) passé.
- **Image** : Pictogramme du niveau prévu
- **Attributs** :
  - `risque_max_valeur` : Niveau numérique (1-5)
  - `risque_max_texte` : Texte descriptif
  - `risque_max_couleur` : Couleur hexadécimale
  - `commentaire` : Commentaire pour la prévision
  - `description` : Description détaillée
  - `date_prevision` : Date de validité de la prévision
  - `last_update`

#### 3. Limite Enneigement Nord (`sensor.{massif}_limite_enneigement_nord`)
- **État** : Altitude limite d'enneigement (en mètres)
- **Classe** : Distance (METERS)
- **Attributs** :
  - `date` : Date des observations
  - `limite_nord_m` : Limite nord en mètres
  - `niveaux` : Liste des hauteurs de neige par altitude
    ```json
    [
      {"altitude_m": 1000, "enneigement_cm": 0},
      {"altitude_m": 1500, "enneigement_cm": 25},
      {"altitude_m": 2000, "enneigement_cm": 120}
    ]
    ```
  - `last_update`

#### 4. Limite Enneigement Sud (`sensor.{massif}_limite_enneigement_sud`)
- Structure identique au sensor Nord, avec données spécifiques au versant sud

#### 5. Neige Fraîche (`sensor.{massif}_neige_fraiche`)
- **État** : Neige tombée en 24h lors de la dernière analyse, valeur haute de la fourchette (en cm). Chaque mesure couvre les 24h qui précèdent 06h UTC le jour indiqué : celle du jour du bulletin est déjà observée.
- **Classe** : Distance (CENTIMETERS)
- **Attributs** :
  - `min_cm` : Valeur basse de la fourchette de la dernière analyse
  - `pluie_mm` : Pluie tombée lors de la dernière analyse (en mm), sans valeur quand le bulletin ne la donne pas
  - `date_mesure` : Date de la dernière analyse
  - `previsions` : Neige fraîche prévue pour le lendemain et le surlendemain du bulletin (même format que `mesures`)
  - `altitude_mesure_m` : Altitude de mesure
  - `mesures` : Liste des cumuls de neige fraîche (4 analyses puis 2 prévisions)
    ```json
    [
      {"date": "2025-11-18", "min_cm": 5, "max_cm": 10, "pluie_mm": 0},
      {"date": "2025-11-19", "min_cm": 2, "max_cm": 8, "pluie_mm": 2}
    ]
    ```
  - `last_update`

#### 6. Météo (`sensor.{massif}_meteo`)
- **État** : Code du temps sensible de la prochaine échéance, affiché traduit (ex. `61`, « Neige faible »), sans valeur une fois les 4 échéances passées
- **Attributs** :
  - `date_echeance` : Échéance utilisée pour l'état
  - `altitude_vent_1_m`, `altitude_vent_2_m` : Altitudes de référence pour le vent
  - `commentaire` : Commentaire météo
  - `echeances` : Les 4 prévisions du lendemain, toutes les 6 h (vent, isotherme 0°C, limite pluie-neige, temps sensible)
  - `last_update`

#### Prévisions de la prochaine échéance

Ces 5 capteurs donnent la valeur de la prochaine échéance à venir parmi les 4 prévisions du bulletin (06h, 12h, 18h et minuit du lendemain). Leur attribut `date_echeance` indique l'échéance utilisée.

| Capteur | Identifiant (installation en français) | Unité | Attributs |
|---|---|---|---|
| Isotherme 0 | `sensor.{massif}_isotherme_0` | m | `date_echeance` |
| Limite pluie-neige | `sensor.{massif}_limite_pluie_neige` | m, sans valeur par temps sec | `date_echeance` |
| Mer de nuages | `sensor.{massif}_mer_de_nuages` | m, sans valeur sans mer de nuages | `date_echeance` |
| Vent bas | `sensor.{massif}_vent_bas` | km/h | `direction`, `altitude_m`, `date_echeance` |
| Vent haut | `sensor.{massif}_vent_haut` | km/h | `direction`, `altitude_m`, `date_echeance` |

#### 7. Stabilité du Manteau Neigeux (`sensor.{massif}_stabilite_du_manteau_neigeux`)
- **État** : Code de la situation avalancheuse typique principale (SAT), de `1` à `6`, affiché traduit (ex. `1`, « Neige fraîche »)
- **Image** : Pictogramme de la situation
- **Attributs** :
  - `titre` : Titre de la section stabilité
  - `texte` : Analyse de la stabilité
  - `situations` : Liste des situations avalancheuses typiques
    ```json
    [
      {"code": 1, "type": "Neige fraîche"},
      {"code": 4, "type": "Neige humide"}
    ]
    ```
  - `last_update`

#### 8. Qualité de la Neige (`sensor.{massif}_qualite_de_la_neige`)
- **État** : Première phrase du texte, raccourcie à 255 caractères si besoin
- **Attributs** :
  - `texte_complet` : Description complète de la qualité de la neige
  - `last_update`

### 🚨 Binary sensor

#### Avis de risque fort (`binary_sensor.{massif}_avis_de_risque_fort`)
- **État** : `on` quand Météo-France émet un avis de fort ou de très fort risque d'avalanche, `off` sinon. Sans valeur hors saison, ou une fois la validité du bulletin passée.
- **Attributs** :
  - `avis` : Texte de l'avis

### 🖼️ Images

Six images PNG actualisées quotidiennement :
- `image.{massif}_rose_des_pentes` : Rose des pentes dangereuses
- `image.{massif}_carte_des_risques` : Cartographie des risques
- `image.{massif}_carte_d_enneigement` : État de l'enneigement
- `image.{massif}_graphique_neige_fraiche` : Historique neige fraîche
- `image.{massif}_apercu_meteo` : Aperçu météo montagne
- `image.{massif}_sept_derniers_jours` : Synthèse 7 derniers jours

### 📍 Stations d'observation

Pour chaque station cochée, l'intégration crée **10 sensors** à partir de sa dernière observation.

Les observateurs relèvent la station chaque matin, parfois une seconde fois vers midi, et Météo-France publie les relevés le lendemain matin. Une station qui n'a rien relevé depuis 3 jours, hors saison notamment, garde ses sensors sans valeur.

Tous les sensors ont les attributs :
- `date_observation` : Date de la dernière observation (UTC)
- `altitude_m` : Altitude de la station

| Sensor | État | Attributs |
|---|---|---|
| `sensor.{station}_hauteur_de_neige` | Hauteur de neige au sol (cm) | `hauteur_neige_altitude_cm` : estimation de l'observateur plus haut |
| `sensor.{station}_neige_fraiche_24_h` | Neige fraîche tombée en 24 h, mesurée le matin (cm) | `neige_fraiche_altitude_cm` : estimation de l'observateur plus haut |
| `sensor.{station}_temps_observe` | Code OMM du phénomène en cours (`73`, « Neige modérée »), sinon nébulosité en octas (`nebulosite_8`, « Couvert »), affichés traduits | `code_temps_present` (code OMM), `nebulosite_octas`, `nebulosite_pct` |
| `sensor.{station}_precipitations_24_h` | Précipitations tombées en 24 h, pluie et neige fondue (mm) | |
| `sensor.{station}_temperature` | Température de l'air (°C) | `temperature_min_24h`, `temperature_max_24h` |
| `sensor.{station}_humidite` | Humidité relative (%) | `point_rosee` (°C) |
| `sensor.{station}_temperature_de_surface_de_la_neige` | Température de surface de la neige (°C) | |
| `sensor.{station}_vent` | Vent observé à la station | `direction` (degrés), `vent_altitude_force_ms`, `vent_altitude_direction`, `chasse_neige` |
| `sensor.{station}_neige_en_surface` | Code du type de grains en surface, de `1` à `9`, affiché traduit (`1`, « Neige fraîche ») | `grains_sous_surface` (jusqu'à −10 cm), `masse_volumique_kg_m3` |
| `sensor.{station}_risque_avalanche_observe` | Risque estimé par l'observateur, de `1` à `5` | |

Une valeur que l'observateur n'a pas relevée reste vide. Le risque observé est l'avis de l'observateur sur place, pas celui du bulletin.

> Les identifiants ci-dessus sont ceux d'une installation en français. Les installations existantes gardent leurs identifiants.

### 🔢 États des capteurs à liste de valeurs

L'état de ces capteurs est un code de Météo-France. Home Assistant l'affiche traduit ; une automatisation compare le code, un message affiche le texte avec `state_translated()`.

<details>
<summary><b>Risque avalanche, risque prévu et risque observé</b> (5 états)</summary>

`sensor.{massif}_risque_avalanche`, `sensor.{massif}_risque_avalanche_prevision`, `sensor.{station}_risque_avalanche_observe`

| Code | Français | English |
|---|---|---|
| `1` | Faible | Low |
| `2` | Limité | Moderate |
| `3` | Marqué | Considerable |
| `4` | Fort | High |
| `5` | Très fort | Very high |

</details>

<details>
<summary><b>Stabilité du manteau neigeux</b> (6 états)</summary>

`sensor.{massif}_stabilite_du_manteau_neigeux` : situations avalancheuses typiques (SAT)

| Code | Français | English |
|---|---|---|
| `1` | Neige fraîche | New snow |
| `2` | Neige ventée | Wind slab |
| `3` | Couche fragile persistante | Persistent weak layers |
| `4` | Neige humide | Wet snow |
| `5` | Neige glissante | Gliding snow |
| `6` | Pas de situation avalancheuse typique prédominante | No distinct avalanche problem |

</details>

<details>
<summary><b>Météo</b> (45 états)</summary>

`sensor.{massif}_meteo` : temps sensible des prévisions

| Code | Français | English |
|---|---|---|
| `0` | Clair | Clear |
| `1` | Peu nuageux | Partly cloudy |
| `2` | Nuageux | Cloudy |
| `3` | Très nuageux | Very cloudy |
| `4` | Couvert | Overcast |
| `5` | Variable | Variable |
| `6` | Voilé | Veiled sky |
| `7` | Mer de nuages | Sea of clouds |
| `30` | Brume/brouillard | Mist or fog |
| `31` | Brume | Mist |
| `32` | Brouillard | Fog |
| `33` | Brouillard dense | Dense fog |
| `38` | Brouillard givrant | Freezing fog |
| `39` | Brouillard givrant dense | Dense freezing fog |
| `40` | Bruine | Drizzle |
| `49` | Bruine verglaçante | Freezing drizzle |
| `50` | Pluie | Rain |
| `51` | Pluie faible | Light rain |
| `52` | Pluie modérée | Moderate rain |
| `53` | Pluie forte | Heavy rain |
| `58` | Pluie et neige mêlées | Rain and snow mixed |
| `59` | Pluie verglaçante | Freezing rain |
| `60` | Neige | Snow |
| `61` | Neige faible | Light snow |
| `62` | Neige modérée | Moderate snow |
| `63` | Neige forte | Heavy snow |
| `70` | Averses | Showers |
| `71` | Rares averses | Isolated showers |
| `72` | Rares averses avec ciel couvert | Isolated showers with overcast sky |
| `73` | Averses avec ciel couvert | Showers with overcast sky |
| `77` | Averses de pluie et neige mêlées | Rain and snow showers |
| `78` | Averses de pluie et neige mêlées avec ciel couvert | Rain and snow showers with overcast sky |
| `80` | Averses de neige | Snow showers |
| `81` | Rares averses de neige | Isolated snow showers |
| `82` | Rares averses de neige avec ciel couvert | Isolated snow showers with overcast sky |
| `83` | Averses de neige avec ciel couvert | Snow showers with overcast sky |
| `84` | Averses de grésil | Snow pellet showers |
| `85` | Averses de grêle | Hail showers |
| `90` | Orages | Thunderstorms |
| `91` | Orages possibles | Possible thunderstorms |
| `92` | Averses orageuses | Thundery showers |
| `93` | Orages avec pluie | Thunderstorms with rain |
| `97` | Orages avec neige | Thunderstorms with snow |
| `98` | Orages avec grêle | Thunderstorms with hail |
| `99` | Orages violents | Severe thunderstorms |

</details>

<details>
<summary><b>Temps observé</b> (106 états)</summary>

`sensor.{station}_temps_observe` : codes OMM du temps présent, sinon nébulosité en octas (`nebulosite_0` à `nebulosite_9`)

| Code | Français | English |
|---|---|---|
| `4` | Fumée | Smoke |
| `5` | Brume sèche | Haze |
| `6` | Poussière en suspension | Dust in suspension |
| `7` | Poussière ou sable soulevés | Raised dust or sand |
| `8` | Tourbillons de poussière | Dust whirls |
| `9` | Tempête de poussière en vue | Duststorm in sight |
| `10` | Brume | Mist |
| `11` | Bancs de brouillard bas | Patches of shallow fog |
| `12` | Brouillard bas | Shallow fog |
| `13` | Éclairs | Lightning |
| `14` | Précipitations en vue | Precipitation within sight |
| `15` | Précipitations au loin | Distant precipitation |
| `16` | Précipitations à proximité | Nearby precipitation |
| `17` | Orage sans précipitations | Thunderstorm without precipitation |
| `18` | Grains | Squalls |
| `19` | Trombe | Funnel cloud |
| `20` | Bruine récente | Recent drizzle |
| `21` | Pluie récente | Recent rain |
| `22` | Neige récente | Recent snow |
| `23` | Pluie et neige récentes | Recent rain and snow |
| `24` | Précipitations verglaçantes récentes | Recent freezing precipitation |
| `25` | Averses de pluie récentes | Recent rain showers |
| `26` | Averses de neige récentes | Recent snow showers |
| `27` | Averses de grêle récentes | Recent hail showers |
| `28` | Brouillard récent | Recent fog |
| `29` | Orage récent | Recent thunderstorm |
| `30` | Tempête de poussière | Duststorm |
| `31` | Tempête de poussière | Duststorm |
| `32` | Tempête de poussière | Duststorm |
| `33` | Forte tempête de poussière | Severe duststorm |
| `34` | Forte tempête de poussière | Severe duststorm |
| `35` | Forte tempête de poussière | Severe duststorm |
| `36` | Chasse-neige basse | Drifting snow |
| `37` | Forte chasse-neige basse | Heavy drifting snow |
| `38` | Chasse-neige élevée | Blowing snow |
| `39` | Forte chasse-neige élevée | Heavy blowing snow |
| `40` | Brouillard au loin | Distant fog |
| `41` | Bancs de brouillard | Fog patches |
| `42` | Brouillard en diminution | Fog thinning |
| `43` | Brouillard en diminution | Fog thinning |
| `44` | Brouillard | Fog |
| `45` | Brouillard | Fog |
| `46` | Brouillard en augmentation | Fog thickening |
| `47` | Brouillard en augmentation | Fog thickening |
| `48` | Brouillard givrant | Fog depositing rime |
| `49` | Brouillard givrant | Fog depositing rime |
| `50` | Bruine faible | Slight drizzle |
| `51` | Bruine faible | Slight drizzle |
| `52` | Bruine modérée | Moderate drizzle |
| `53` | Bruine modérée | Moderate drizzle |
| `54` | Bruine forte | Heavy drizzle |
| `55` | Bruine forte | Heavy drizzle |
| `56` | Bruine verglaçante faible | Slight freezing drizzle |
| `57` | Bruine verglaçante | Freezing drizzle |
| `58` | Bruine et pluie faibles | Slight drizzle and rain |
| `59` | Bruine et pluie | Drizzle and rain |
| `60` | Pluie faible | Slight rain |
| `61` | Pluie faible | Slight rain |
| `62` | Pluie modérée | Moderate rain |
| `63` | Pluie modérée | Moderate rain |
| `64` | Pluie forte | Heavy rain |
| `65` | Pluie forte | Heavy rain |
| `66` | Pluie verglaçante faible | Slight freezing rain |
| `67` | Pluie verglaçante | Freezing rain |
| `68` | Pluie et neige mêlées faibles | Slight rain and snow |
| `69` | Pluie et neige mêlées | Rain and snow |
| `70` | Neige faible | Slight snow |
| `71` | Neige faible | Slight snow |
| `72` | Neige modérée | Moderate snow |
| `73` | Neige modérée | Moderate snow |
| `74` | Neige forte | Heavy snow |
| `75` | Neige forte | Heavy snow |
| `76` | Poudrin de glace | Diamond dust |
| `77` | Neige en grains | Snow grains |
| `78` | Cristaux de neige | Star-like snow crystals |
| `79` | Granules de glace | Ice pellets |
| `80` | Averses de pluie faibles | Slight rain showers |
| `81` | Averses de pluie | Rain showers |
| `82` | Averses de pluie violentes | Violent rain showers |
| `83` | Averses de pluie et neige faibles | Slight rain and snow showers |
| `84` | Averses de pluie et neige | Rain and snow showers |
| `85` | Averses de neige faibles | Slight snow showers |
| `86` | Averses de neige | Snow showers |
| `87` | Averses de grésil faibles | Slight snow pellet showers |
| `88` | Averses de grésil | Snow pellet showers |
| `89` | Averses de grêle faibles | Slight hail showers |
| `90` | Averses de grêle | Hail showers |
| `91` | Pluie faible après orage | Slight rain after thunderstorm |
| `92` | Pluie après orage | Rain after thunderstorm |
| `93` | Neige faible après orage | Slight snow after thunderstorm |
| `94` | Neige après orage | Snow after thunderstorm |
| `95` | Orage | Thunderstorm |
| `96` | Orage avec grêle | Thunderstorm with hail |
| `97` | Orage fort | Heavy thunderstorm |
| `98` | Orage avec tempête de poussière | Thunderstorm with duststorm |
| `99` | Orage fort avec grêle | Heavy thunderstorm with hail |
| `nebulosite_0` | Ciel clair | Clear sky |
| `nebulosite_1` | Peu nuageux | Few clouds |
| `nebulosite_2` | Peu nuageux | Few clouds |
| `nebulosite_3` | Nuageux | Cloudy |
| `nebulosite_4` | Nuageux | Cloudy |
| `nebulosite_5` | Nuageux | Cloudy |
| `nebulosite_6` | Très nuageux | Very cloudy |
| `nebulosite_7` | Très nuageux | Very cloudy |
| `nebulosite_8` | Couvert | Overcast |
| `nebulosite_9` | Ciel invisible | Sky obscured |

</details>

<details>
<summary><b>Neige en surface</b> (9 états)</summary>

`sensor.{station}_neige_en_surface` : type de grains

| Code | Français | English |
|---|---|---|
| `1` | Neige fraîche | New snow |
| `2` | Particules reconnaissables | Decomposing and fragmented particles |
| `3` | Grains fins | Rounded grains |
| `4` | Faces planes | Faceted crystals |
| `5` | Gobelets | Depth hoar |
| `6` | Grains ronds | Melt forms |
| `7` | Croûtes | Crusts |
| `8` | Givre de surface | Surface hoar |
| `9` | Neige roulée | Graupel |

</details>

## 🤖 Exemples d'automatisations

### Alerte risque élevé

```yaml
    alias: "Alerte Risque Avalanche Élevé"
    triggers:
      - trigger: numeric_state
        entity_id:
          - sensor.aravis_risque_avalanche
        above: 2
    actions:
      - action: notify.persistent_notification
        data:
          message: >-
            Risque {{ state_translated('sensor.aravis_risque_avalanche') }} dans les Aravis
            aujourd'hui  
```

### Notification neige fraîche

```yaml
    alias: "Neige Fraîche Détectée"
    trigger:
      - platform: state
        entity_id: sensor.aravis_neige_fraiche
    condition:
      - condition: numeric_state
        entity_id: sensor.aravis_neige_fraiche
        above: 10
    action:
      - service: notify.persistent_notification
        data:
          message: >
            🌨️ {{ states('sensor.aravis_neige_fraiche') }}cm
            de neige fraîche dans les Aravis !
```

### Dashboard Lovelace

```yaml
type: vertical-stack
cards:
  - type: entity
    entity: sensor.aravis_risque_avalanche
    name: Risque Avalanche Aravis

  - type: entity
    entity: sensor.aravis_limite_enneigement_nord
    name: Enneigement Versant Nord

  - type: picture-entity
    entity: image.aravis_carte_des_risques
    show_state: false
    show_name: false

  - type: markdown
    content: >
      **Stabilité :** {{ state_translated('sensor.aravis_stabilite_du_manteau_neigeux') }}

      **Qualité :** {{ state_attr('sensor.aravis_qualite_de_la_neige', 'texte_complet') }}
```

## 🔧 Dépannage

### Hors saison (juin à novembre)

Météo-France ne publie les bulletins que de début novembre à fin mai. Hors saison, les entités restent disponibles mais sans valeur, avec les attributs `hors_saison: true` et `message` (le message de Météo-France). L'intégration interroge alors l'API toutes les 6 heures et reprend toute seule avec le premier bulletin de la saison.

### Les données ne se mettent pas à jour

- Vérifiez votre connexion internet
- Les bulletins Météo-France sont publiés quotidiennement vers **16h**
- L'intégration se met à jour automatiquement toutes les heures
- Quand l'API ne répond pas, les entités gardent le dernier bulletin jusqu'à la fin de sa validité, puis deviennent indisponibles
- Rechargez l'intégration : Paramètres > Appareils et Services > Météo-France Montagne > Recharger

### Erreur "cannot_connect"

- Vérifiez la validité de votre token API sur [portail-api.meteofrance.fr](https://portail-api.meteofrance.fr/web/fr/api/DonneesPubliquesBRA)
- Assurez-vous d'être bien inscrit à l'API "Données Publiques BRA"
- Vérifiez que le token n'a pas expiré

### Le sensor affiche "unavailable"

- Consultez les logs : Paramètres > Système > Logs
- Certains massifs peuvent ne pas publier de bulletin tous les jours
- Redémarrez Home Assistant

## 📚 Ressources

- [Documentation API Météo-France](https://portail-api.meteofrance.fr/web/fr/api/DonneesPubliquesBRA)
- [Archive réseau nivo-météorologique](https://www.data.gouv.fr/datasets/archive-reseau-nivo-meteorologique) : observations des stations et description des paramètres

## 🤝 Contribution

Les contributions sont les bienvenues !

- 🐛 Signalez des bugs via les [Issues](https://github.com/faizpuru/ha-meteofrance-montagne/issues)
- 💡 Proposez des améliorations
- 🔀 Soumettez des Pull Requests

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 🙏 Crédits

- Données fournies par **[Météo-France](https://meteofrance.com)**
- API publique : **Données Publiques BRA**
- Développé par **[@faizpuru](https://github.com/faizpuru)**

---

⭐ Si cette intégration vous est utile, n'hésitez pas à mettre une étoile sur GitHub !
