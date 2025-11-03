import axios from "axios";

import type { MarketSentiment, NewsArticle, SentimentPreview, TickerEffects } from "../types/api";

const API_BASE = import.meta.env.VITE_ATLAS_API ?? "http://localhost:8001/v1";

export const apiClient = axios.create({
  baseURL: API_BASE,
  timeout: 8000,
  headers: {
    "Content-Type": "application/json"
  }
});

export const fetchMarketSentiment = async (): Promise<MarketSentiment> => {
  const response = await apiClient.get<MarketSentiment>("/market/sentiment");
  if (!response.data) {
    throw new Error("Missing market sentiment payload");
  }
  return response.data;
};

export const fetchNews = async (params: {
  limit?: number;
  ticker?: string | null;
  sentiment?: "positive" | "neutral" | "negative" | null;
}) => {
  const response = await apiClient.get<NewsArticle[]>("/news", { params });
  return response.data;
};

export const fetchTickerEffects = async (ticker: string, window: "1h" | "1d" = "1d") => {
  const response = await apiClient.get<TickerEffects>(`/tickers/${ticker}/effects`, { params: { window } });
  return response.data;
};

export const previewSentiment = async (text: string): Promise<SentimentPreview> => {
  const response = await apiClient.get<SentimentPreview>("/sentiment/preview", { params: { text } });
  return response.data;
};

