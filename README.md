# Atlas - Financial Intelligence Terminal

Atlas est un terminal d'analyse inspire de Bloomberg. Il assemble un backend FastAPI (ingestion NLP et metriques de marche) avec un frontend React/Vite au design neobrutaliste propre a Atlas.

## Commandes terminal (guide rapide)

```bash
# 1. Creer l'environnement virtuel Python
python -m venv .venv

# 2. Activer la venv (PowerShell)
.venv\Scripts\Activate.ps1

# 3. Installer les dependances backend
pip install -r backend/requirements.txt
python -m spacy download en_core_web_trf

# 4. Preparer la configuration
copy backend\.env.example backend\.env
# editer backend\.env et definir MARKETAUX_API_KEY

# 5. Pre-remplir les alias tickers
python backend/scripts/seed_aliases.py

# 6. Demarrer l'API FastAPI
uvicorn backend.app.main:app --reload --port 8001

# 7. Installer les dependances frontend
cd frontend
pnpm install

# 8. Lancer le client React
pnpm run dev -- --port 5175
```

Astuce: garder deux terminaux ouverts, un pour le backend (etape 6) et un pour le frontend (etape 8).

## Stack et qualite

- Backend: FastAPI, SQLModel (SQLite), httpx + tenacity, spaCy (`en_core_web_trf`), FinBERT (Transformers), rapidfuzz, yfinance, pandas, loguru.
- Frontend: React 18, TypeScript, Vite, TailwindCSS, Framer Motion, Recharts, shadcn/ui.
- Qualite: Ruff, Black, mypy (strict), pytest, pre-commit.

### Commandes qualite

```bash
cd backend
ruff check .
black .
mypy app
pytest
```

## Architecture express

```
backend/         API FastAPI et pipeline NLP
frontend/        Interface React/Vite neobrutaliste
backend/tests    Tests unitaires et integration
backend/scripts  Scripts utilitaires (ex: seed alias)
```

## Fonctionnalites cles

- Pipeline ingestion: MarketAux -> dedoublonnage -> extraction spaCy ORG + regex tickers -> mapping alias/ticker via rapidfuzz -> scoring FinBERT -> capture OHLCV yfinance -> aggregation sentiment marche.
- API `/v1`: sante, ingestion, news filtrees, effets par ticker, sentiment global, previsualisation sentiment texte.
- UI Atlas: classes `atlas*` uniques, bordures epaisses, feedback immediat (hover lift, pulsation), heatmap dynamique (top movers) et sparkline pour lecture rapide du marche.

## Environnement

Variables dans `backend/.env` (voir `backend/.env.example`). Ports reserves: backend `8001`, frontend `5175`.

- `MAX_TICKERS_PER_ARTICLE` : limite de tickers conserves par news pour maitriser la charge (defaut 10).
- `MAX_HEATMAP_TILES` : nombre maximum de tickers projects dans la heatmap (defaut 25).

## Tests et CI

- Base SQLite en memoire pour les tests.
- Penser a mettre en cache les modeles spaCy/FinBERT dans CI.

## Licence

Usage interne uniquement.
