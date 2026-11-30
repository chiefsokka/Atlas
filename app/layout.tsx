import type { Metadata, Viewport } from "next";
import { SITE_URL } from "@/lib/site";
import { Providers } from "@/components/shared/providers";
import { PipTour } from "@/components/shared/pip-tour";
import { OrientationFix } from "@/components/shared/orientation-fix";
import { ThemePicker } from "@/components/shared/theme-picker";
import { FirstRun } from "@/components/shared/first-run";
import { DeviceId } from "@/components/shared/device-id";
import { DeferredGlobals } from "@/components/shared/deferred-globals";
import { Analytics } from "@/components/shared/analytics";
import { JsonLd } from "@/components/seo/json-ld";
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
  // "./" = each page's own address, so every page gets a self-referencing canonical tag.
  alternates: { canonical: "./" },
  applicationName: "Atlas",
  keywords: ["IB MYP revision", "MYP question bank", "MYP past papers", "MYP flashcards", "MYP AI tutor", "MYP coursework feedback", "IB Middle Years Programme"],
  openGraph: { siteName: "Atlas", type: "website", locale: "en", title: "Atlas — The MYP, charted.", description: "Exam-style questions, an AI tutor that teaches, and a plan that adapts to you." },
  twitter: { card: "summary_large_image" },
  title: { default: "Atlas — IB MYP Revision: Question Bank, AI Tutor & Flashcards", template: "%s · Atlas" },
  description:
    "Atlas is an IB MYP revision platform: exam-style question bank with mark schemes, an AI tutor, flashcards, coursework feedback and a study plan for every subject.",
  // Search Console "HTML tag" verification (optional; the DNS method needs nothing here).
  verification: process.env.NEXT_PUBLIC_GSC_VERIFICATION ? { google: process.env.NEXT_PUBLIC_GSC_VERIFICATION } : undefined,
};

const ORG_LD = [
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: "Atlas",
    url: SITE_URL,
    logo: `${SITE_URL}/icon.png`,
    email: "atlasmyp@gmail.com",
    description: "An independent revision platform for IB Middle Years Programme students.",
    knowsAbout: ["IB Middle Years Programme", "MYP assessment criteria", "MYP revision", "MYP Personal Project", "MYP eAssessment"],
  },
  {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    name: "Atlas",
    url: SITE_URL,
    applicationCategory: "EducationalApplication",
    operatingSystem: "Web",
    audience: { "@type": "EducationalAudience", educationalRole: "student", audienceType: "IB MYP students" },
    description: "MYP revision: exam-style questions with mark schemes, an AI tutor, flashcards, coursework feedback and an adaptive study plan.",
    offers: [
      { "@type": "Offer", name: "Free", price: "0", priceCurrency: "USD" },
      { "@type": "Offer", name: "Plus (6 subjects, monthly)", price: "30", priceCurrency: "USD" },
      { "@type": "Offer", name: "Pro (6 subjects, monthly)", price: "60", priceCurrency: "USD" },
    ],
  },
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: "Atlas",
    url: SITE_URL,
    inLanguage: "en",
  },
];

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
          <PipTour />
          <ThemePicker />
          <DeviceId />
          <EphemeralSession />
          <SessionGuard />
          <FirstRun />
          <OrientationFix />
          <DeferredGlobals />
          <CookieConsent />
          <OverlayGuard />
          <Analytics />
        </Providers>
        <JsonLd data={ORG_LD} />
      </body>
    </html>
  );
}
