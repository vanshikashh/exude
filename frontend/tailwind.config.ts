import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/app/**/*.{ts,tsx}",
    "./src/components/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        ink: "#14141B",       // near-black warm charcoal, primary ground
        paper: "#F6F4EF",     // paper/tear-sheet white
        clay: "#C1573F",      // muted rust-rose accent (editorial, not neon)
        gold: "#B99A5B",      // metallic gold, "premium" marker
        sage: "#6E7A5E",      // muted sage, silhouette/material tag
        denim: "#3E5062",     // dusty blue-grey, secondary tag
        line: "#2A2A33",      // hairline on dark
        linePaper: "#DAD5C8", // hairline on paper
      },
      fontFamily: {
        display: ["var(--font-fraunces)", "serif"],
        body: ["var(--font-inter)", "sans-serif"],
        mono: ["var(--font-mono)", "monospace"],
      },
      letterSpacing: {
        widest2: "0.28em",
      },
    },
  },
  plugins: [],
};
export default config;
