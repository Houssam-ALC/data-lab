# 🚀 Pipeline ETL avec Python & PostgreSQL

## 📋 Description du projet

Pipeline ETL (Extract, Transform, Load) qui extrait des événements depuis un fichier CSV, les transforme en types Python natifs, et les charge dans une base de données PostgreSQL.

## 🛠️ Stack technique

- **Python 3.12** (environnement virtuel)
- **PostgreSQL 16** (conteneur Docker)
- **Adminer** (interface web base de données)
- **psycopg2** (driver PostgreSQL)
- **Docker Compose** (orchestration)

## 🏗️ Architecture

```
data/raw/events.csv → Python ETL → PostgreSQL (port 5432)
                                         ↓
                                   Adminer (port 8081)
```

## 📂 Structure du projet

```
data-lab/
├── docker-compose.yml      # Configuration infrastructure
├── data/
│   └── raw/
│       └── events.csv      # Source de données (7 événements)
├── etl/
│   └── load_events.py      # Script ETL principal
├── venv/                   # Environnement virtuel Python
└── postgres_data/          # Données persistantes PostgreSQL
```

## ⚙️ Fonctionnalités implémentées

### 1. **Extract** (Extraction)
- Lecture CSV ligne par ligne avec `csv.DictReader`
- Streaming (pas de chargement mémoire complet)

### 2. **Transform** (Transformation)
- Parsing `event_time` : string → `datetime`
- Parsing `value` : string → `float`
- Gestion erreurs avec `try/except`

### 3. **Load** (Chargement)
- Connexion PostgreSQL via `psycopg2`
- Insertion ligne par ligne avec requêtes paramétrées
- Transaction complète (commit final)

## 🚀 Installation & Lancement

### Prérequis
```bash
sudo apt install python3-venv python3-pip docker docker-compose
```

### Configuration
```bash
# 1. Cloner/créer le projet
cd ~/data-lab

# 2. Créer environnement virtuel
python3 -m venv venv
source venv/bin/activate

# 3. Installer dépendances
pip install psycopg2-binary

# 4. Lancer infrastructure
docker compose up -d
```

### Exécution ETL
```bash
source venv/bin/activate
python3 etl/load_events.py
```

### Vérification
- **Adminer** : http://localhost:8081
  - Utilisateur : `labuser`
  - Mot de passe : `labpass`
  - Base : `labdb`

## 📊 Schéma base de données

```sql
CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    event_time TIMESTAMP NOT NULL,
    source VARCHAR(50) NOT NULL,
    value NUMERIC(10,2) NOT NULL
);
```

## 📈 Résultats

✅ **7 événements traités** :
- sensor_a : 3 événements
- sensor_b : 1 événement  
- newsletter : 1 événement
- api_x : 1 événement
- website : 1 événement

✅ **Données insérées avec succès** en PostgreSQL

## 🎓 Compétences démontrées

- Manipulation fichiers CSV en Python
- Parsing et validation de données
- Gestion erreurs et exceptions
- Connexions bases de données
- SQL (INSERT, transactions)
- Docker & conteneurisation
- Environnements virtuels Python
- Architecture ETL production-ready

## 🔜 Évolutions possibles

- [ ] Logging avec module `logging`
- [ ] Validation métier (règles business)
- [ ] Gestion doublons (UPSERT)
- [ ] Tests unitaires (pytest)
- [ ] Chargement incrémental
- [ ] Monitoring & alertes
- [ ] Dashboard analytics (SQL)

## 👨‍💻 Auteur

**Houssam** - Data Engineering Learning Project

***

**Créé le** : 27 janvier 2026  
**Durée réalisation** : Session complète (setup → production)