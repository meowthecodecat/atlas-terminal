import { useMemo } from "react";
import { motion } from "framer-motion";

import AtlasHeatmap from "../components/AtlasHeatmap";
import { AtlasNewsCard } from "../components/AtlasNewsCard";
import AtlasSentimentBadge from "../components/AtlasSentimentBadge";
import AtlasSparkline from "../components/AtlasSparkline";
import type { MarketBreadthTile, MarketSentiment, NewsArticle, TickerEffects } from "../types/api";

interface DashboardPageProps {
  sentiment: MarketSentiment | null;
  headline: NewsArticle[];
  tickerEffects: TickerEffects | null;
  loading: boolean;
  onSelectTicker: (ticker: string) => void;
}

const syntheticSparkline = (baseline: number) =>
  Array.from({ length: 12 }).map((_, idx) => ({
    timestamp: `T${idx}`,
    value: baseline + Math.sin(idx / 2) * 2
  }));

const DashboardPage = ({ sentiment, headline, tickerEffects, loading, onSelectTicker }: DashboardPageProps) => {
  const sparklineData = useMemo(
    () => syntheticSparkline(tickerEffects?.price_change_pct ?? 0),
    [tickerEffects?.price_change_pct]
  );

  const heatmapData = useMemo(() => {
    if (!sentiment?.breadth_tiles?.length) {
      const fallback = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"];
      return fallback.map((symbol) => ({
        label: symbol,
        value: 0,
        ticker: symbol
      }));
    }
    return sentiment.breadth_tiles.map((tile: MarketBreadthTile) => ({
      label: tile.ticker,
      value: tile.change_pct,
      ticker: tile.ticker
    }));
  }, [sentiment?.breadth_tiles]);

  const nextTickerCandidate = heatmapData[1]?.ticker ?? heatmapData[0]?.ticker ?? "MSFT";

  return (
    <section className="atlasDashboardSection flex flex-col gap-6">
      <div className="atlasDashboardHero grid grid-cols-1 gap-6 md:grid-cols-3">
        <motion.div
          className="atlasDashboardSentiment col-span-1 flex flex-col gap-4 border-2 border-atlasText bg-atlasCard p-6"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h2 className="atlasDashboardSentimentTitle text-xl font-bold uppercase tracking-tight text-atlasText">
            Market Pulse
          </h2>
          {sentiment ? (
            <>
              <AtlasSentimentBadge label={sentiment.sentiment_label} score={sentiment.sentiment_score} />
              <p className="atlasDashboardSentimentCopy text-sm leading-snug text-atlasText/80">
                Advancers {sentiment.advancers} · Decliners {sentiment.decliners} · Neutral {sentiment.neutral}
              </p>
            </>
          ) : (
            <div className="atlasDashboardSentimentSkeleton h-12 w-full animate-atlasShimmer atlasSkeletonStripe" />
          )}
        </motion.div>
        <motion.div
          className="atlasDashboardSparkline col-span-2 border-2 border-atlasText bg-atlasCard p-6"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <div className="atlasDashboardSparklineHeader mb-4 flex items-center justify-between">
            <h2 className="atlasDashboardSparklineTitle text-xl font-bold uppercase tracking-tight">
              {tickerEffects?.ticker ?? "Loading"}
            </h2>
            <button
              className="atlasDashboardSparklineSwitch border-2 border-atlasText px-3 py-1 text-xs font-semibold uppercase tracking-wide transition-transform hover:-translate-y-0.5 active:scale-95"
              onClick={() => onSelectTicker(nextTickerCandidate)}
            >
              Rotate Ticker
            </button>
          </div>
          <AtlasSparkline data={sparklineData} />
        </motion.div>
      </div>
      <motion.div
        className="atlasDashboardHeatmap flex flex-col gap-3 border-2 border-atlasText bg-atlasCard p-6"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
      >
        <div className="atlasDashboardHeatmapHeader flex items-center justify-between">
          <h3 className="atlasDashboardHeatmapTitle text-lg font-semibold uppercase tracking-wide text-atlasText">
            Breadth Heatmap
          </h3>
        </div>
        <AtlasHeatmap values={heatmapData} onSelectTile={onSelectTicker} />
      </motion.div>
      <div className="atlasDashboardHeadline grid grid-cols-1 gap-4 md:grid-cols-3">
        {loading
          ? Array.from({ length: 3 }).map((_, idx) => (
              <div key={idx} className="atlasDashboardHeadlineSkeleton h-48 animate-atlasShimmer atlasSkeletonStripe" />
            ))
          : headline.map((article) => <AtlasNewsCard key={article.id} article={article} />)}
      </div>
    </section>
  );
};

export default DashboardPage;
