import { motion } from "framer-motion";
import { ArrowUpRight } from "lucide-react";

import type { MarketSentiment } from "../types/api";

interface AtlasHeaderProps {
  sentiment: MarketSentiment | null;
  onNavigate: (destination: "dashboard" | "news" | "ticker") => void;
}

const sentimentBorder = (label: MarketSentiment["sentiment_label"] | null) => {
  if (label === "positive") {
    return "border-atlasPositive";
  }
  if (label === "negative") {
    return "border-atlasNegative";
  }
  return "border-atlasText";
};

export const AtlasHeader = ({ sentiment, onNavigate }: AtlasHeaderProps) => {
  return (
    <motion.header
      className={`atlasHeaderShell flex items-center justify-between border-atlas bg-atlasCard px-6 py-4 ${sentimentBorder(
        sentiment?.sentiment_label ?? null
      )} border-2`}
      initial={{ opacity: 0, y: -12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.12, ease: "easeOut" }}
    >
      <div className="atlasHeaderIdentity flex items-center gap-4">
        <motion.span
          className="atlasHeaderMark text-2xl font-bold uppercase tracking-tight"
          whileHover={{ y: -2 }}
        >
          Atlas
        </motion.span>
        <div className="atlasHeaderStatus flex items-center gap-2 text-sm">
          <span className="atlasHeaderStatusLabel uppercase tracking-widest text-xs">Sentiment</span>
          <span className="atlasHeaderStatusValue font-semibold">
            {sentiment?.sentiment_label ?? "neutral"} · {sentiment ? sentiment.sentiment_score.toFixed(2) : "0.00"}
          </span>
        </div>
      </div>
      <nav className="atlasHeaderNav flex items-center gap-3">
        {[
          { label: "Dashboard", key: "dashboard" as const },
          { label: "News", key: "news" as const },
          { label: "Ticker", key: "ticker" as const }
        ].map((item) => (
          <motion.button
            key={item.key}
            className="atlasHeaderNavButton border-2 border-atlasText bg-transparent px-4 py-2 font-semibold uppercase tracking-wide transition-all duration-150 ease-in-out hover:-translate-y-0.5 active:scale-95"
            onClick={() => onNavigate(item.key)}
            whileTap={{ scale: 0.96 }}
            whileHover={{ y: -2 }}
          >
            <span className="atlasHeaderNavLabel mr-2">{item.label}</span>
            <ArrowUpRight className="atlasHeaderNavIcon inline h-4 w-4" />
          </motion.button>
        ))}
      </nav>
    </motion.header>
  );
};

export default AtlasHeader;

