import { useEffect, useMemo, useState } from "react";

import { AtlasHeader } from "./components/AtlasHeader";
import { fetchMarketSentiment, fetchNews, fetchTickerEffects } from "./lib/api";
import type { MarketSentiment, NewsArticle, TickerEffects } from "./types/api";
import DashboardPage from "./pages/Dashboard";
import NewsPage from "./pages/News";
import TickerPage from "./pages/Ticker";

type AtlasView = "dashboard" | "news" | "ticker";

const DEFAULT_TICKER = "AAPL";

const App = () => {
  const [view, setView] = useState<AtlasView>("dashboard");
  const [sentiment, setSentiment] = useState<MarketSentiment | null>(null);
  const [news, setNews] = useState<NewsArticle[]>([]);
  const [ticker, setTicker] = useState<string>(DEFAULT_TICKER);
  const [tickerEffects, setTickerEffects] = useState<TickerEffects | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const bootstrap = async () => {
      try {
        const [sentimentPayload, newsPayload] = await Promise.all([
          fetchMarketSentiment(),
          fetchNews({ limit: 12 })
        ]);
        setSentiment(sentimentPayload);
        setNews(newsPayload);
        const primaryTicker = sentimentPayload.breadth_tiles?.[0]?.ticker ?? DEFAULT_TICKER;
        const effectsPayload = await fetchTickerEffects(primaryTicker);
        setTickerEffects(effectsPayload);
        setTicker(primaryTicker);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    };
    void bootstrap();
  }, []);

  useEffect(() => {
    if (!ticker) {
      return;
    }
    if (tickerEffects?.ticker === ticker) {
      return;
    }
    const loadTicker = async () => {
      try {
        const payload = await fetchTickerEffects(ticker);
        setTickerEffects(payload);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load ticker analytics");
      }
    };
    void loadTicker();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ticker]);

  const headline = useMemo(() => news.slice(0, 3), [news]);

  return (
    <div className="atlasAppShell min-h-screen bg-atlasBackground text-atlasText">
      <AtlasHeader sentiment={sentiment} onNavigate={setView} />
      <main className="atlasAppMain mx-auto flex w-full max-w-6xl flex-col gap-6 px-6 py-8">
        {error && (
          <div className="atlasAppError border-2 border-atlasNegative bg-atlasCard p-4 text-atlasNegative">
            {error}
          </div>
        )}
        {view === "dashboard" && (
          <DashboardPage
            sentiment={sentiment}
            headline={headline}
            tickerEffects={tickerEffects}
            loading={loading}
            onSelectTicker={setTicker}
          />
        )}
        {view === "news" && <NewsPage articles={news} loading={loading} />}
        {view === "ticker" && (
          <TickerPage
            tickerEffects={tickerEffects}
            onChangeTicker={setTicker}
            currentTicker={ticker}
            loading={loading}
          />
        )}
      </main>
    </div>
  );
};

export default App;
