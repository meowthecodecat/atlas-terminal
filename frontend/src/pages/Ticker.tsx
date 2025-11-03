import { FormEvent, useMemo, useState } from "react";
import { motion } from "framer-motion";

import AtlasSentimentBadge from "../components/AtlasSentimentBadge";
import AtlasHeatmap from "../components/AtlasHeatmap";
import type { TickerEffects } from "../types/api";

interface TickerPageProps {
  tickerEffects: TickerEffects | null;
  currentTicker: string;
  onChangeTicker: (ticker: string) => void;
  loading: boolean;
}

const TickerPage = ({ tickerEffects, currentTicker, onChangeTicker, loading }: TickerPageProps) => {
  const [inputTicker, setInputTicker] = useState(currentTicker);

  const breakdownHeatmap = useMemo(() => {
    if (!tickerEffects) {
      return [
        { label: "POS", value: 0 },
        { label: "NEU", value: 0 },
        { label: "NEG", value: 0 }
      ];
    }
    return (["positive", "neutral", "negative"] as const).map((key) => ({
      label: key.slice(0, 3).toUpperCase(),
      value: tickerEffects.sentiment_breakdown[key]
    }));
  }, [tickerEffects]);

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const sanitized = inputTicker.trim().toUpperCase();
    if (sanitized) {
      onChangeTicker(sanitized);
      setInputTicker(sanitized);
    }
  };

  return (
    <section className="atlasTickerSection flex flex-col gap-6">
      <form
        className="atlasTickerForm flex items-end gap-3 border-2 border-atlasText bg-atlasCard p-6"
        onSubmit={handleSubmit}
      >
        <div className="atlasTickerField flex flex-col gap-2">
          <label className="atlasTickerLabel text-sm font-semibold uppercase tracking-wide" htmlFor="ticker-search">
            Explore ticker
          </label>
          <input
            id="ticker-search"
            value={inputTicker}
            onChange={(event) => setInputTicker(event.target.value.toUpperCase())}
            className="atlasTickerInput border-2 border-atlasText bg-transparent px-3 py-2 font-semibold uppercase tracking-wide text-atlasText outline-none focus:ring-2 focus:ring-atlasAccent"
            maxLength={6}
            placeholder="AAPL"
          />
        </div>
        <motion.button
          type="submit"
          className="atlasTickerSubmit border-2 border-atlasText px-4 py-2 font-bold uppercase tracking-wide transition-transform hover:-translate-y-0.5 active:scale-95"
          whileTap={{ scale: 0.95 }}
        >
          Refresh
        </motion.button>
      </form>
      <div className="atlasTickerOverview grid grid-cols-1 gap-6 md:grid-cols-2">
        <motion.div
          className="atlasTickerCard border-2 border-atlasText bg-atlasCard p-6"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h2 className="atlasTickerHeading text-2xl font-bold uppercase tracking-tight">{currentTicker}</h2>
          {tickerEffects ? (
            <div className="atlasTickerStats mt-4 flex flex-col gap-3">
              <AtlasSentimentBadge
                label={
                  tickerEffects.average_sentiment > 0.15
                    ? "positive"
                    : tickerEffects.average_sentiment < -0.15
                    ? "negative"
                    : "neutral"
                }
                score={tickerEffects.average_sentiment}
              />
              <p className="atlasTickerMeta text-sm uppercase tracking-wide text-atlasText/70">
                Articles {tickerEffects.articles} · Change {tickerEffects.price_change_pct.toFixed(2)}% · Last Close $
                {tickerEffects.last_close.toFixed(2)}
              </p>
            </div>
          ) : (
            <div className="atlasTickerSkeleton h-24 animate-atlasShimmer atlasSkeletonStripe" />
          )}
        </motion.div>
        <motion.div
          className="atlasTickerHeatmap border-2 border-atlasText bg-atlasCard p-6"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h3 className="atlasTickerHeatmapTitle mb-4 text-lg font-semibold uppercase tracking-wide">
            Sentiment Distribution
          </h3>
          <AtlasHeatmap values={breakdownHeatmap} />
        </motion.div>
      </div>
      {loading && (
        <div className="atlasTickerLoading border-2 border-dashed border-atlasText bg-atlasCard p-4 text-center text-sm uppercase tracking-wide">
          Loading ticker analytics…
        </div>
      )}
    </section>
  );
};

export default TickerPage;
