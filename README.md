# Diagnostic AI – Symptoms → Disease (NLP Santé)

Petit projet d’IA appliquée à la santé : système d’aide au diagnostic à partir d’une **description textuelle de symptômes**.

L’objectif est de montrer un **pipeline NLP complet** (données → preprocessing → modèle ML → API) dans un contexte médical simple.

---

## Fonctionnalités

- Classification de texte : `description de symptômes` → `catégorie de maladie`
- Pipeline NLP :
  - nettoyage du texte (lowercase, ponctuation, etc.)
  - vectorisation TF-IDF (dans le pipeline ML)
  - entraînement d’un modèle de machine learning (scikit-learn)
- Sauvegarde du pipeline complet dans `models/`
- API REST avec **FastAPI** pour faire des prédictions :
  - endpoint `POST /diagnostic/predict`
  - input : texte libre en français (symptômes)
  - output : label de maladie prédite

---

## Stack technique

- **Langage** : Python 3.x  
- **ML / NLP** : scikit-learn, TF-IDF  
- **API** : FastAPI + Uvicorn  
- **Outillage** : `pandas`, `numpy`, `joblib`, `pytest` (tests), Docker (optionnel)

---


## Structure du projet

```text
diagnostic-ai/
├── data/
│   ├── external/                 # (réservé pour futures données externes)
│   ├── processed/                # (réservé pour données pré-traitées)
│   └── raw/
│       └── symptoms_dataset.csv  # dataset symptômes → maladie (données brutes)
├── models/                       # modèles / pipelines entraînés (.joblib)
├── notebooks/
│   └── 01_exploration.ipynb      # exploration & prototypage
├── scripts/
│   └── train_model.py            # script d'entraînement
├── src/
│   └── 
│       ├── api/
│       │   ├── app.py            # application FastAPI
│       │   ├── routes.py         # routes / endpoints
│       │   └── schemas.py        # schémas Pydantic (requêtes / réponses)
│       ├── core/
│       │   ├── config.py         # configuration globale
│       │   ├── entities.py       # objets métier (domain model)
│       │   └── exceptions.py     # exceptions spécifiques
│       ├── infra/
│       │   └── io.py             # accès aux fichiers / I/O
│       ├── ml/
│       │   ├── inference.py      # prédiction avec le modèle entraîné
│       │   ├── pipeline.py       # définition du pipeline ML (TF-IDF + modèle)
│       │   └── training.py       # logique d'entraînement
│       ├── nlp/
│       │   └── preprocess.py     # fonctions de prétraitement texte
│       └── services/
│           ├── diagnostic_service.py  # logique métier "symptômes → maladie"
│           └── __init__.py
├── tests/
│   └── test_dummy.py             # test de structure / placeholder
├── Dockerfile
├── requirements.txt
└── README.md

```
## Installation



# Diagnostic AI – Symptoms → Disease (NLP Santé)

Projet d’IA appliquée à la santé : système d’aide au diagnostic à partir d’une **description textuelle de symptômes**.  
Ce projet illustre un **pipeline NLP complet** (données → preprocessing → ML → API) dans un contexte médical simple et pédagogique.

##  Fonctionnalités
- Classification de texte : symptômes → catégorie de maladie
- Pipeline NLP : nettoyage, TF-IDF, modèle ML scikit-learn
- Sauvegarde pipeline (.joblib)
- API FastAPI : `/diagnostic/predict`

## Stack Technique
- Python 3.x, scikit-learn, numpy, pandas
- FastAPI + Uvicorn
- Architecture modulaire
- Docker (optionnel)

## Structure du Projet
(voir dépôt GitHub)

# Installation

git clone https://github.com/Ines-Amirat/diagnostic-ai.git
cd diagnostic-ai

python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate

pip install -r requirements.txt

# Entraîner le Modèle

data/raw/symptoms_dataset.csv

python scripts/train_model.py

# Lancer l’API FastAPI

uvicorn diagnostic_ai.api.app:app --reload
http://localhost:8000

POST /diagnostic/predict

#  Données
text, label (symptômes / catégories)

# Limitations & Améliorations
Dataset petit, pas de BERT, pas de NER, etc.


