from __future__ import annotations

from sqlmodel import select

from backend.app.db.session import SessionFactory
from backend.app.models.entities import EntityAlias

ALIASES = {
    "Apple": "AAPL",
    "Alphabet": "GOOGL",
    "Google": "GOOGL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "Tesla": "TSLA",
    "Meta": "META",
    "Facebook": "META",
    "Nvidia": "NVDA",
    "Netflix": "NFLX",
    "JPMorgan": "JPM",
    "Bank of America": "BAC",
    "Goldman Sachs": "GS",
    "Morgan Stanley": "MS",
}


def seed_aliases() -> None:
    factory = SessionFactory()
    factory.create_all()
    with factory.session() as session:
        for alias, ticker in ALIASES.items():
            assert alias
            assert ticker
            existing = session.exec(select(EntityAlias).where(EntityAlias.alias == alias)).first()
            if existing:
                existing.ticker = ticker
                session.add(existing)
            else:
                session.add(EntityAlias(alias=alias, ticker=ticker, score=1.0))
        session.commit()


if __name__ == "__main__":
    seed_aliases()
    print("Alias seeding completed.")

