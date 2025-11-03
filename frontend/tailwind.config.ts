import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        atlasBackground: "#F9F9F9",
        atlasText: "#111111",
        atlasPositive: "#00D26A",
        atlasNegative: "#FF4E4E",
        atlasAccent: "#007AFF",
        atlasCard: "#FFFFFF"
      },
      fontFamily: {
        atlas: ["Inter", "ui-sans-serif", "system-ui"]
      },
      borderWidth: {
        atlas: "2px"
      },
      transitionTimingFunction: {
        atlas: "cubic-bezier(0.25, 0.1, 0.25, 1)"
      },
      keyframes: {
        atlasPulse: {
          "0%, 100%": { transform: "scale(1)" },
          "50%": { transform: "scale(1.05)" }
        },
        atlasShimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" }
        }
      },
      animation: {
        atlasPulse: "atlasPulse 2.5s ease-in-out infinite",
        atlasShimmer: "atlasShimmer 1.5s linear infinite"
      }
    }
  },
  plugins: []
};

export default config;

