import { motion } from "framer-motion";

import { AtlasNewsCard } from "../components/AtlasNewsCard";
import type { NewsArticle } from "../types/api";

interface NewsPageProps {
  articles: NewsArticle[];
  loading: boolean;
}

const NewsPage = ({ articles, loading }: NewsPageProps) => (
  <section className="atlasNewsSection flex flex-col gap-4">
    <div className="atlasNewsHero border-2 border-atlasText bg-atlasCard p-6">
      <h1 className="atlasNewsHeading text-2xl font-bold uppercase tracking-tight">News Feed</h1>
      <p className="atlasNewsSubheading text-sm uppercase tracking-wide text-atlasText/70">
        Brutal, immediate, sentiment-rich headlines.
      </p>
    </div>
    <div className="atlasNewsList grid grid-cols-1 gap-4 md:grid-cols-2">
      {loading
        ? Array.from({ length: 4 }).map((_, idx) => (
            <div key={idx} className="atlasNewsSkeleton h-40 animate-atlasShimmer atlasSkeletonStripe" />
          ))
        : articles.map((article, idx) => (
            <motion.div
              key={article.id}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: idx * 0.05 }}
            >
              <AtlasNewsCard article={article} />
            </motion.div>
          ))}
    </div>
  </section>
);

export default NewsPage;

