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

Les capteurs à liste de valeurs (risque, stabilité, météo, temps observé, neige en surface) ont pour état le code de Météo-France, que Home Assistant affiche traduit. Dans une automatisation, comparez le code (`"61"`) ; dans un message, affichez le texte avec `state_translated()`.

#### 1. Risque Avalanche (`sensor.{massif}_risque_avalanche`)
- **État** : Niveau de risque sur l'échelle européenne, de `1` à `5`. L'interface l'affiche en texte (Faible, Limité, Marqué, Fort, Très fort).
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
- **État** : Niveau de risque prévu, de `1` à `5`, affiché en texte dans l'interface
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
- **État** : `on` quand Météo-France émet un avis de fort ou de très fort risque d'avalanche, `off` sinon. Sans valeur hors saison.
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
