import { motion } from "framer-motion";

import { AtlasSentimentBadge } from "./AtlasSentimentBadge";
import type { NewsArticle } from "../types/api";

interface AtlasNewsCardProps {
  article: NewsArticle;
}

export const AtlasNewsCard = ({ article }: AtlasNewsCardProps) => {
  return (
    <motion.article
      className="atlasNewsCard flex flex-col gap-3 border-2 border-atlasText bg-atlasCard p-4 transition-transform duration-150 ease-out hover:-translate-y-0.5"
      whileTap={{ scale: 0.97 }}
    >
      <div className="atlasNewsCardHeader flex items-start justify-between gap-3">
        <h3 className="atlasNewsCardTitle text-xl font-bold uppercase tracking-tight text-atlasText">
          {article.title}
        </h3>
        <AtlasSentimentBadge label={article.sentiment_label} score={article.sentiment_score} />
      </div>
      <p className="atlasNewsCardSummary text-sm leading-snug text-atlasText/80">{article.summary}</p>
      <div className="atlasNewsCardFooter flex flex-wrap items-center justify-between gap-3 text-xs uppercase tracking-wide">
        <span className="atlasNewsCardSource border-2 border-dashed border-atlasText px-2 py-1 font-semibold">
          {article.source}
        </span>
        <span className="atlasNewsCardTickers flex gap-2">
          {article.tickers.map((ticker) => (
            <span key={ticker} className="atlasNewsCardTicker border-2 border-atlasText px-2 py-1 font-semibold">
              {ticker}
            </span>
          ))}
        </span>
      </div>
      <a
        className="atlasNewsCardLink border-2 border-atlasText px-2 py-1 text-center text-sm font-semibold uppercase text-atlasText transition-transform duration-150 hover:-translate-y-0.5"
        href={article.url}
        target="_blank"
        rel="noreferrer"
      >
        Visit Source
      </a>
    </motion.article>
  );
};

export default AtlasNewsCard;

