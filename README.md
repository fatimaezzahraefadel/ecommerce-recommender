# Système de Recommandation Personnalisé pour E-commerce

## Aperçu du Projet

Ce projet consiste à construire un système de recommandation personnalisé pour une plateforme e-commerce, combinant l'analyse comportementale utilisateur (clics, achats, temps passé sur les pages) avec la puissance d'un LLM pour générer des descriptions de produits enrichies et des explications de recommandations en langage naturel.

## Architecture

- Pipeline temps-réel de collecte et traitement des événements utilisateur
- Moteur de scoring hybride (collaboratif + contenu)
- Couche LLM (via l'API Anthropic) pour la génération de texte contextuel et personnalisé

## Cas d'Usage# 🛒 Moteur de Recommandation E-commerce avec Analyse Comportementale & LLM



## 📝 Description du Projet

Ce projet consiste à construire un **système de recommandation personnalisé** pour une plateforme e-commerce, combinant l'analyse comportementale utilisateur (clics, achats, temps passé sur les pages) avec la puissance d'un LLM pour générer des descriptions de produits enrichies et des explications de recommandations en langage naturel.

L'architecture repose sur un pipeline temps-réel de collecte et traitement des événements utilisateur, un moteur de scoring hybride (collaboratif + contenu), et une couche LLM (via l'API Anthropic) pour la génération de texte contextuel et personnalisé.

Les cas d'usage couverts incluent : recommandations "Vous aimerez aussi", descriptions de produits auto-générées, explications de recommandations ("Nous vous suggérons ceci car..."), et résumés de profil utilisateur.



## 🛠️ Outils et Technologies

- **Langage/Environnement** : Python 3.12+ avec `uv` pour une gestion ultra-rapide des dépendances.
- **Collecte Comportementale** :
  - `FastAPI` : API REST asynchrone pour la réception des événements utilisateur (clics, vues, achats).
  - `Pydantic` : Validation stricte des schémas d'événements et contrats de données.
  - `Redis` : File d'attente légère et stockage de sessions utilisateur en temps réel.
- **Moteur de Recommandation** :
  - `Implicit` : Filtrage collaboratif basé sur les interactions implicites (ALS - Alternating Least Squares).
  - `Sentence-Transformers` : Embeddings sémantiques pour la similarité produit (filtrage basé contenu).
  - `FAISS` : Recherche de voisins les plus proches ultra-rapide pour les recommandations par similarité.
- **Stockage & Analyse** :
  - `DuckDB` : Stockage analytique OLAP pour les événements agrégés et les métriques de recommandation.
  - `PostgreSQL` (via `asyncpg`) : Persistance des profils utilisateurs, catalogue produits et historiques.
  - `Parquet` : Format d'export pour les snapshots analytiques.
- **Couche LLM** :
  - `Anthropic SDK` (Claude) : Génération de descriptions produits enrichies, explications de recommandations en langage naturel, et résumés de profils utilisateurs.
  - `Jinja2` : Templating pour la construction de prompts dynamiques et contextuels.
- **Observabilité** :
  - `Loguru` : Logging moderne et structuré.
  - `Prometheus` + `Grafana` : Métriques temps réel (latence, taux de clics, couverture catalogue).
- **Standards** : `uv`, typage statique complet (`mypy`), architecture asynchrone, tests avec `pytest-asyncio`.



## 📋 Tâches à accomplir

- [ ] **Initialisation**
  - [ ] Analyse de la description du projet et définition de l'architecture cible.
  - [ ] Configuration de l'environnement avec `uv` et création du `pyproject.toml`.
  - [ ] Mise en place du `.gitignore`, structure de dossiers, et README de base.
  - [ ] Provisionnement local de PostgreSQL et Redis via `docker-compose.yml`.

- [ ] **Phase 1 : Modélisation des Données & Infrastructure**
  - [ ] Définir les schémas `Pydantic` pour les entités clés :
    - [ ] `UserEvent` (clic, vue, achat, temps passé, ajout panier)
    - [ ] `Product` (id, catégorie, tags, description brute, embedding)
    - [ ] `UserProfile` (historique agrégé, vecteur de préférences, segments)
    - [ ] `Recommendation` (produit suggéré, score, type, explication LLM)
  - [ ] Créer les migrations PostgreSQL pour les tables `users`, `products`, `events`, `recommendations`.
  - [ ] Configurer `DuckDB` pour les requêtes analytiques sur les logs d'événements.
  - [ ] Implémenter les repositories asynchrones (`asyncpg`) avec pattern Repository.

- [ ] **Phase 2 : Pipeline de Collecte Comportementale**
  - [ ] Développer l'API FastAPI avec les endpoints :
    - [ ] `POST /events` : Ingestion d'un événement utilisateur (validation Pydantic stricte).
    - [ ] `GET /users/{user_id}/profile` : Consultation du profil comportemental agrégé.
  - [ ] Implémenter le consumer Redis pour le traitement asynchrone des événements entrants.
  - [ ] Construire l'agrégateur de comportement : calcul des scores d'intérêt par catégorie/produit.
  - [ ] Tester l'ingestion avec des données simulées (script de génération de trafic synthétique).

- [ ] **Phase 3 : Moteur de Recommandation Hybride**
  - [ ] **Filtrage Collaboratif (CF)** :
    - [ ] Construire la matrice d'interactions utilisateur-produit à partir des événements.
    - [ ] Entraîner le modèle ALS avec `Implicit` sur les données historiques.
    - [ ] Exposer un service de scoring CF avec mise en cache Redis des résultats.
  - [ ] **Filtrage Basé Contenu (CBF)** :
    - [ ] Générer les embeddings produits avec `Sentence-Transformers` (sur descriptions + tags).
    - [ ] Indexer les vecteurs dans `FAISS` pour la recherche ANN (Approximate Nearest Neighbors).
    - [ ] Implémenter la récupération des K produits les plus similaires à un produit donné.
  - [ ] **Fusion Hybride** :
    - [ ] Concevoir la stratégie de fusion CF + CBF (pondération adaptative selon la maturité du profil).
    - [ ] Appliquer le filtre "déjà vu/acheté" pour exclure les produits non pertinents.
    - [ ] Implémenter la diversification des résultats (pénalité de similarité intra-liste).

- [ ] **Phase 4 : Couche LLM & Génération de Langage Naturel**
  - [ ] **Descriptions Produits** :
    - [ ] Concevoir les prompts Jinja2 pour la génération de descriptions enrichies à partir des métadonnées brutes.
    - [ ] Implémenter le pipeline batch de génération (avec rate limiting et gestion des erreurs).
    - [ ] Stocker les descriptions générées en base et implémenter le cache (éviter la re-génération).
  - [ ] **Explications de Recommandations** :
    - [ ] Construire le prompt contextuel combinant profil utilisateur + caractéristiques produit recommandé.
    - [ ] Générer des explications personnalisées ("Vous avez consulté X, voici Y car...").
    - [ ] Valider la cohérence des explications avec un ensemble de cas de test.
  - [ ] **Résumés de Profil Utilisateur** :
    - [ ] Implémenter la génération de résumés lisibles du comportement utilisateur.
    - [ ] Intégrer ces résumés comme contexte dans les prompts de recommandation.

- [ ] **Phase 5 : API de Recommandation & Intégration**
  - [ ] Développer les endpoints FastAPI de recommandation :
    - [ ] `GET /recommendations/{user_id}` : Top-N recommandations personnalisées avec explications.
    - [ ] `GET /recommendations/similar/{product_id}` : Produits similaires (CBF).
    - [ ] `GET /recommendations/trending` : Tendances globales (sans profil utilisateur).
  - [ ] Implémenter la pagination, le filtrage par catégorie, et le tri par score.
  - [ ] Ajouter la gestion du cold-start (nouveaux utilisateurs → recommandations populaires/tendances).
  - [ ] Documenter l'API avec Swagger/OpenAPI (auto-généré par FastAPI).

- [ ] **Phase 6 : Analytique & Observabilité**
  - [ ] Implémenter l'export périodique des événements vers Parquet via DuckDB.
  - [ ] Créer les requêtes analytiques DuckDB pour :
    - [ ] Taux de clics par position de recommandation (CTR@K).
    - [ ] Couverture du catalogue (% de produits recommandés au moins une fois).
    - [ ] Distribution des scores et diversité des listes.
  - [ ] Exposer les métriques Prometheus depuis FastAPI.
  - [ ] Configurer un dashboard Grafana basique (latence API, volume d'événements, CTR).

- [ ] **Phase 7 : Tests & Validation**
  - [ ] Écrire les tests unitaires `pytest` pour les fonctions de scoring et de fusion.
  - [ ] Tests d'intégration async (`pytest-asyncio`) pour les endpoints FastAPI.
  - [ ] Validation des schémas Pydantic sur des jeux de données edge-case.
  - [ ] Test de charge basique avec `locust` sur l'endpoint de recommandation.
  - [ ] Évaluation hors-ligne : Precision@K, Recall@K, NDCG sur un split de test.



## 🏗️ Architecture Cible

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT / FRONTEND                        │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP
┌────────────────────────▼────────────────────────────────────┐
│               FastAPI - API Gateway                         │
│  /events  │  /recommendations  │  /products  │  /profiles   │
└──────┬────────────────┬─────────────────────────────────────┘
       │                │
┌──────▼──────┐  ┌──────▼────────────────────────────────────┐
│    Redis    │  │         Recommendation Engine              │
│  (Queue +   │  │  ┌──────────────┐  ┌────────────────────┐ │
│   Cache)    │  │  │  CF (ALS /   │  │  CBF (Embeddings   │ │
└──────┬──────┘  │  │  Implicit)   │  │  + FAISS Index)    │ │
       │         │  └──────┬───────┘  └─────────┬──────────┘ │
┌──────▼──────┐  │         └──────────┬──────────┘           │
│  Behavior   │  │              ┌─────▼──────┐               │
│  Aggregator │  │              │   Hybrid   │               │
│  (Events →  │  │              │   Fusion   │               │
│   Profiles) │  │              └─────┬──────┘               │
└──────┬──────┘  └────────────────────┼────────────────────-─┘
       │                              │
┌──────▼──────────────────────────────▼────────────────────┐
│                  LLM Layer (Anthropic Claude)              │
│    Product Descriptions │ Rec Explanations │ Summaries    │
└──────────────────────────────────────────────────────────┘
       │
┌──────▼────────────────────────────────────────────────────┐
│                    Data Storage                            │
│   PostgreSQL (Produits, Users, Recs)  │  DuckDB (OLAP)    │
│   Redis (Sessions, Cache)             │  Parquet (Export) │
└───────────────────────────────────────────────────────────┘
```



## 🗂️ Structure du Projet

```
ecommerce-recommender/
├── pyproject.toml              # Dépendances uv
├── docker-compose.yml          # PostgreSQL, Redis, Grafana
├── .env.example                # Variables d'environnement (ANTHROPIC_API_KEY, DB_URL...)
├── .gitignore
├── README.md
│
├── src/
│   ├── api/
│   │   ├── main.py             # Entrypoint FastAPI
│   │   ├── routers/
│   │   │   ├── events.py       # POST /events
│   │   │   ├── recommendations.py
│   │   │   └── products.py
│   │   └── middleware.py       # Logging, CORS, métriques
│   │
│   ├── models/
│   │   ├── events.py           # Pydantic: UserEvent
│   │   ├── products.py         # Pydantic: Product
│   │   ├── users.py            # Pydantic: UserProfile
│   │   └── recommendations.py  # Pydantic: Recommendation
│   │
│   ├── repositories/
│   │   ├── product_repo.py     # CRUD produits (asyncpg)
│   │   ├── user_repo.py        # CRUD profils utilisateurs
│   │   └── event_repo.py       # Persistance événements
│   │
│   ├── engine/
│   │   ├── collaborative.py    # ALS via Implicit
│   │   ├── content_based.py    # Embeddings + FAISS
│   │   ├── hybrid.py           # Fusion et diversification
│   │   └── cold_start.py       # Stratégie nouveaux utilisateurs
│   │
│   ├── llm/
│   │   ├── client.py           # Anthropic SDK wrapper
│   │   ├── prompts/
│   │   │   ├── descriptions.j2  # Template description produit
│   │   │   ├── explanations.j2  # Template explication reco
│   │   │   └── profiles.j2      # Template résumé profil
│   │   └── generator.py        # Pipeline génération LLM
│   │
│   ├── pipeline/
│   │   ├── event_consumer.py   # Consumer Redis async
│   │   ├── aggregator.py       # Agrégation comportementale
│   │   └── trainer.py          # Réentraînement modèles CF
│   │
│   └── analytics/
│       ├── duckdb_client.py    # Requêtes OLAP
│       ├── exporter.py         # Export Parquet
│       └── metrics.py          # Calcul CTR@K, NDCG, etc.
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── load/                   # Locust scripts
│
├── notebooks/
│   └── exploration.ipynb       # EDA et prototypage
│
└── scripts/
    ├── generate_synthetic_data.py
    └── seed_catalog.py
```



## 🛠️ Meilleures Pratiques Globales

- **Architecture Modulaire** : Séparation stricte API / Engine / LLM / Data. Chaque couche est indépendante et testable isolément.
- **Async First** : Toutes les I/O (DB, Redis, API Anthropic) sont asynchrones (`asyncio`, `asyncpg`, `httpx`).
- **Typage Statique Complet** : `mypy --strict` sur tout le code source. Pas de `Any` implicite.
- **Tests Systématiques** : Couverture minimale de 80% sur le moteur de recommandation et la couche LLM.
- **Documentation (Docs as Code)** : Docstrings Google style, types annotés, et Markdown intégré au projet.
- **Gestion des Secrets** : Variables d'environnement via `.env` + `python-dotenv`. Jamais de clés en dur.
- **Autonomie de l'Agent (Capacités d'exécution)** :
  - **Lecture du Plan** : L'agent DOIT lire ce fichier `PROJECT_PLAN.md` au démarrage.
  - **Exécution Séquentielle** : L'agent travaille étape par étape sur les tâches non cochées `[ ]`.
  - **Mise à jour du Plan** : L'agent coche `[x]` les tâches terminées et peut ajouter des sous-tâches si nécessaire.
  - **Proactivité** : Si la description est modifiée mais les tâches obsolètes, l'agent propose une mise à jour du plan.
  - **Standards Python** : Pour tout projet Python, utiliser `uv` (`uv init`, `uv add`, `uv sync`, `uv run`).
  - **Cold Start LLM** : Toujours vérifier le cache avant d'appeler l'API Anthropic (coût et latence).



---
*Modèle de plan de projet optimisé pour l'autonomie des agents AI.*

- Recommandations "Vous aimerez aussi"
- Descriptions de produits auto-générées
- Explications de recommandations ("Nous vous suggérons ceci car...")
- Résumés de profil utilisateur
