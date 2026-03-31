import type { Config } from "tailwindcss";
const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: { extend: {
    colors: { primary: { 50: "#eff6ff", 500: "#3b82f6", 600: "#2563eb", 700: "#1d4ed8" },
              surface: { DEFAULT: "#ffffff", secondary: "#f8fafc" }, dark: { DEFAULT: "#0f172a", surface: "#1e293b" } },
    fontFamily: { sans: ["Inter", "system-ui", "sans-serif"] },
  }},
  darkMode: "class",
  plugins: [],
};
export default config;
