import type { Metadata, Viewport } from "next";
import { SITE_URL } from "@/lib/site";
import { Providers } from "@/components/shared/providers";
import { PipHelper } from "@/components/shared/pip-helper";
import { PipTour } from "@/components/shared/pip-tour";
import { GlassFx } from "@/components/shared/glass-fx";
import { OrientationFix } from "@/components/shared/orientation-fix";
import { ThemePicker } from "@/components/shared/theme-picker";
import { ThemeFx } from "@/components/shared/theme-fx";
import { TiltFx } from "@/components/shared/tilt-fx";
import { FirstRun } from "@/components/shared/first-run";
import { DeviceId } from "@/components/shared/device-id";
import { GlideFx } from "@/components/shared/glide-fx";
import { ModePrompt } from "@/components/shared/mode-prompt";
import { SchoolPrompt } from "@/components/shared/school-prompt";
import { EphemeralSession } from "@/components/shared/ephemeral-session";
import { SessionGuard } from "@/components/shared/session-guard";
import { CookieConsent } from "@/components/shared/cookie-consent";
import { OverlayGuard } from "@/components/shared/overlay-guard";
import { GUARD_SCRIPT } from "@/lib/consent";
import { PALETTE_MODES } from "@/lib/themes";
import "./globals.css";
import "./glass.css";
import "./themes.css";
import "./theme-picker.css";
import "./atlas-fx.css";
import "./compass-ui.css";
import "./premium.css";

// Jost (sans) and Cormorant Garamond (display) are self-hosted in public/fonts (fonts.css) and loaded via <link>
// in <head>; --font-sans / --font-display / --font-mono are defined in globals.css. Self-hosting keeps the build
// independent of font downloads and avoids sending visitors' IP addresses to Google.

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  openGraph: { siteName: "Atlas", type: "website", title: "Atlas — The MYP, charted.", description: "Exam-style questions, an AI tutor that teaches, and a plan that adapts to you." },
  twitter: { card: "summary_large_image" },
  title: { default: "Atlas — MYP Revision Platform", template: "%s · Atlas" },
  description:
    "Revision for IB Middle Years students: video solutions, topical questions, flashcards, an AI tutor and coursework feedback.",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  colorScheme: "light dark",
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#0E1713" },
    { media: "(prefers-color-scheme: dark)", color: "#0E1713" },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        {/* Must run before any other script: blocks preference storage until the visitor allows it (see lib/consent.ts). */}
        <script dangerouslySetInnerHTML={{ __html: GUARD_SCRIPT }} />
        {/* Fonts are served from our own domain (public/fonts), so visitors' IP addresses are not sent to Google. */}
        <link rel="preload" href="/fonts/jost-400-latin.woff2" as="font" type="font/woff2" crossOrigin="anonymous" />
        <link rel="stylesheet" href="/fonts/fonts.css" />
        {/* Apply the saved colour palette before first paint (no flash). Pairs with components/shared/theme-picker.tsx. */}
        <script
          dangerouslySetInnerHTML={{
            __html: `try{var M=${JSON.stringify(PALETTE_MODES)},p=localStorage.getItem('atlas-palette');if(!p&&localStorage.getItem('atlas-classic')!=='1')p='forest-night';if(p&&M[p]&&M[p]!=='auto'){var d=document.documentElement;d.setAttribute('data-palette',p);d.classList.toggle('dark',M[p]==='dark');d.style.colorScheme=M[p];localStorage.setItem('theme',M[p]);window.__atlasPalette=p}}catch(e){}`,
          }}
        />
        {/* Lets reveal animations hide content only when script is available (no flash, no dead page). */}
        <script dangerouslySetInnerHTML={{ __html: "document.documentElement.classList.add('js');try{document.documentElement.setAttribute('data-perf',localStorage.getItem('atlas-perf')==='on'?'on':'off')}catch(e){}try{var n=navigator,c=n.connection||{},low=c.saveData||(n.deviceMemory&&n.deviceMemory<=4)||(n.hardwareConcurrency&&n.hardwareConcurrency<=4)||(innerWidth<700&&n.deviceMemory&&n.deviceMemory<=6);if(low)document.documentElement.setAttribute('data-lite','on')}catch(e){}" }} />
        {/* First ever visit to "/": cover the page from the very first paint so Pip's intro starts on a blank screen. */}
        <script
          dangerouslySetInnerHTML={{
            __html:
              "try{var s=false;try{s=localStorage.getItem('atlas-intro-v2')==='1'||sessionStorage.getItem('atlas-intro-v2')==='1'}catch(e){}if(!s&&document.cookie.indexOf('atlas_intro=1')>-1)s=true;if(location.pathname==='/old'&&!s)document.documentElement.classList.add('pip-cine')}catch(e){}",
          }}
        />
      </head>
      <body className="font-sans min-h-[100dvh]">
        <a href="#main" className="skip-link">Skip to content</a>
        <Providers>
          {children}
          <PipHelper />
          <PipTour />
          <GlassFx />
          <ThemePicker />
          <ThemeFx />
          <DeviceId />
          <ModePrompt />
          <SchoolPrompt />
          <EphemeralSession />
          <SessionGuard />
          <GlideFx />
          <FirstRun />
          <TiltFx />
          <OrientationFix />
          <CookieConsent />
          <OverlayGuard />
        </Providers>
      </body>
    </html>
  );
}
