import { motion } from "framer-motion";

interface AtlasSentimentBadgeProps {
  label: "positive" | "neutral" | "negative";
  score: number;
}

const badgeColor = (label: AtlasSentimentBadgeProps["label"]) => {
  if (label === "positive") {
    return "bg-atlasPositive";
  }
  if (label === "negative") {
    return "bg-atlasNegative";
  }
  return "bg-atlasAccent";
};

export const AtlasSentimentBadge = ({ label, score }: AtlasSentimentBadgeProps) => {
  return (
    <motion.span
      className={`atlasSentimentBadge inline-flex items-center gap-2 rounded-none border-2 border-atlasText px-3 py-1 font-semibold uppercase tracking-wide text-atlasCard ${badgeColor(
        label
      )}`}
      whileHover={{ scale: 1.02 }}
      animate={{ scale: [1, 1.03, 1], transition: { repeat: Infinity, duration: 4 } }}
    >
      <span className="atlasSentimentBadgeLabel">{label}</span>
      <span className="atlasSentimentBadgeScore text-xs">{score.toFixed(2)}</span>
    </motion.span>
  );
};

export default AtlasSentimentBadge;

