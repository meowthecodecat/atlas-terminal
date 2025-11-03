from __future__ import annotations

import spacy

from backend.app.ml.ner import EntityExtractor


def test_entity_extractor_captures_tickers_and_aliases():
    blank_model = spacy.blank("en")
    extractor = EntityExtractor(nlp=blank_model)
    results = extractor.extract("Apple partners with Alphabet while MSFT rallies.")
    assert "MSFT" in results
    assert any("Apple" in item for item in results)

