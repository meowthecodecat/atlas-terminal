import { motion } from "framer-motion";

interface AtlasHeatmapEntry {
  label: string;
  value: number;
  ticker?: string;
}

interface AtlasHeatmapProps {
  values: AtlasHeatmapEntry[];
  onSelectTile?: (ticker: string) => void;
}

const cellColor = (value: number) => {
  if (value > 0) {
    return "bg-atlasPositive";
  }
  if (value < 0) {
    return "bg-atlasNegative";
  }
  return "bg-atlasAccent/40";
};

export const AtlasHeatmap = ({ values, onSelectTile }: AtlasHeatmapProps) => (
  <div className="atlasHeatmapGrid grid grid-cols-5 gap-2 border-2 border-atlasText bg-atlasCard p-4">
    {values.map((item) => (
      <motion.div
        key={item.ticker ?? item.label}
        className={`atlasHeatmapCell flex h-12 w-12 cursor-pointer flex-col items-center justify-center border-2 border-atlasText text-xs font-semibold uppercase tracking-wide text-atlasCard ${cellColor(
          item.value ?? 0
        )}`}
        whileHover={{ y: -2 }}
        whileTap={{ scale: 0.94 }}
        onClick={() => onSelectTile?.(item.ticker ?? item.label)}
      >
        <span className="atlasHeatmapTicker">{item.label}</span>
        <span className="atlasHeatmapValue text-[10px]">{(item.value ?? 0).toFixed(1)}%</span>
      </motion.div>
    ))}
  </div>
);

export default AtlasHeatmap;
