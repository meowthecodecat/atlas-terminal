export interface NewsArticle {
  id: number;
  external_id: string;
  title: string;
  summary: string;
  url: string;
  source: string;
  language: string;
  published_at: string;
  tickers: string[];
  entities: string[];
  sentiment_score: number;
  sentiment_label: "positive" | "neutral" | "negative";
  importance_score: number;
}

export interface MarketSentiment {
  sentiment_label: "positive" | "neutral" | "negative";
  sentiment_score: number;
  advancers: number;
  decliners: number;
  neutral: number;
  captured_at: string;
  breadth_tiles: MarketBreadthTile[];
}

export interface MarketBreadthTile {
  ticker: string;
  open?: number;
  close?: number;
  change_pct: number;
}

export interface TickerEffects {
  ticker: string;
  window: "1h" | "1d";
  articles: number;
  average_sentiment: number;
  sentiment_breakdown: Record<"positive" | "neutral" | "negative", number>;
  price_change_pct: number;
  last_close: number;
}

export interface SentimentPreview {
  label: "positive" | "neutral" | "negative";
  score: number;
}
