import type { Config } from "tailwindcss";

/**
 * Atlas design token system — "Pastel-Luxe".
 * Tokens are defined as CSS variables in app/globals.css so dark mode can
 * remap them; Tailwind only references the variables.
 */
const config: Config = {
  darkMode: ["class"],
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
  ],
  theme: {
    container: { center: true, padding: "1.5rem", screens: { "2xl": "1280px" } },
    extend: {
      colors: {
        bg: "rgb(var(--color-bg) / <alpha-value>)",
        surface: "rgb(var(--color-surface) / <alpha-value>)",
        "surface-alt": "rgb(var(--color-surface-alt) / <alpha-value>)",
        border: "rgb(var(--color-border) / <alpha-value>)",
        "text-primary": "rgb(var(--color-text-primary) / <alpha-value>)",
        "text-body": "rgb(var(--color-text-body) / <alpha-value>)",
        "text-muted": "rgb(var(--color-text-muted) / <alpha-value>)",
        accent: "rgb(var(--color-accent) / <alpha-value>)",
        "accent-light": "rgb(var(--color-accent-light) / <alpha-value>)",
        success: "rgb(var(--color-success) / <alpha-value>)",
        warning: "rgb(var(--color-warning) / <alpha-value>)",
        error: "rgb(var(--color-error) / <alpha-value>)",
        premium: "rgb(var(--color-premium) / <alpha-value>)",
        // MYP subject group accents (signature design element)
        subject: {
          math: "#9DB1A0",
          sciences: "#4C6F60",
          langlit: "#2B5145",
          individuals: "#8A9A7E",
          arts: "#C4A672",
          design: "#1C3A31",
          phe: "#7E9887",
          langacq: "#DCD6C6",
        },
      },
      fontFamily: {
        display: ["var(--font-display)", "Georgia", "serif"],
        sans: ["var(--font-sans)", "system-ui", "sans-serif"],
        mono: ["var(--font-mono)", "monospace"],
      },
      borderRadius: {
        card: "20px",
        btn: "12px",
      },
      boxShadow: {
        card: "none",
        "card-hover": "0 0 0 1px rgb(var(--color-border))",
      },
      maxWidth: { content: "1280px" },
      keyframes: {
        "fade-up": {
          from: { opacity: "0", transform: "translateY(8px)" },
          to: { opacity: "1", transform: "translateY(0)" },
        },
        marquee: {
          from: { transform: "translateX(0)" },
          to: { transform: "translateX(-50%)" },
        },
        "glow-drift": {
          "0%, 100%": { transform: "translate(0, 0) scale(1)" },
          "33%": { transform: "translate(3%, -4%) scale(1.08)" },
          "66%": { transform: "translate(-2%, 3%) scale(0.96)" },
        },
        "gradient-shift": {
          "0%, 100%": { backgroundPosition: "0% 50%" },
          "50%": { backgroundPosition: "100% 50%" },
        },
      },
      animation: {
        "fade-up": "fade-up 0.4s ease-out",
        marquee: "marquee 32s linear infinite",
        "glow-drift": "glow-drift 14s ease-in-out infinite",
        "glow-drift-slow": "glow-drift 22s ease-in-out infinite",
        "gradient-shift": "gradient-shift 6s ease infinite",
      },
      backgroundSize: {
        "gradient-200": "200% 200%",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
