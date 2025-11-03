import { ResponsiveContainer, LineChart, Line, Tooltip } from "recharts";

interface AtlasSparklineProps {
  data: Array<{ timestamp: string; value: number }>;
  color?: string;
}

export const AtlasSparkline = ({ data, color = "#007AFF" }: AtlasSparklineProps) => {
  return (
    <div className="atlasSparklineWrapper h-24 w-full border-2 border-atlasText bg-atlasCard p-2">
      <ResponsiveContainer>
        <LineChart data={data} className="atlasSparklineChart">
          <Line
            type="monotone"
            dataKey="value"
            stroke={color}
            strokeWidth={3}
            dot={false}
            className="atlasSparklineLine"
            isAnimationActive
          />
          <Tooltip
            wrapperClassName="atlasSparklineTooltip"
            cursor={{ strokeDasharray: "4 4", stroke: "#111111" }}
            contentStyle={{ borderRadius: 0, border: "2px solid #111111" }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default AtlasSparkline;

