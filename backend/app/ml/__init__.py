"""
Machine learning utilities for Atlas backend.
"""

from .mapping import AliasMapper
from .ner import EntityExtractor
from .sentiment import SentimentScorer

__all__ = ["AliasMapper", "EntityExtractor", "SentimentScorer"]

