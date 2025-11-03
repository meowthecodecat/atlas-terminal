## Atlas Terminal Snapshot

- **Mission**: Deliver a compact, Bloomberg-inspired terminal that merges NLP-powered news intelligence with expressive visual analytics.
- **Backend Highlights**:
  - Ingestion pipeline: MarketAux → dedupe → spaCy ORG/ticker extraction → rapidfuzz alias mapping → FinBERT sentiment → yfinance OHLCV snapshot → market sentiment aggregation.
  - FastAPI `/v1` surface with strict Pydantic validation, structured loguru logging (JSON + request id), retry-aware httpx clients, and SQLModel persistence.
  - Utility modules for time parsing, deduplication, sentiment aggregation, and queue scaffolding; tests cover API health, news filtering, ML utilities, and sentiment math.
- **Frontend Highlights**:
  - Vite + React + TypeScript with TailwindCSS, Framer Motion, Recharts, and strict `atlas*` class naming convention.
  - Pages: Dashboard (market pulse, heatmap, sparkline, headlines), News (interactive feed), Ticker (sentiment breakdown + alias explorer).
  - Micro-interactions: hover lifts, button compression, sentiment badge pulse, skeleton shimmer.
- **Tooling & Quality**:
  - Ruff, Black, mypy (strict), pytest; pre-commit configuration; comprehensive `.env.example` and Makefile targets.
  - Requirements pinned for reproducibility; README details setup for backend + frontend with port alignment (8001 / 5175).

