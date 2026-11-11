"use client";

import { useEffect, useState } from "react";
import { PageHeader } from "@/components/shared/page-header";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input, Label, Textarea } from "@/components/ui/input";
import { LoadingSpinner } from "@/components/shared/loading";

interface AiSettings {
  model: string;
  dailyMessageLimit: number;
  courseworkCheckLimit: number;
  systemPromptOverride: string | null;
}
interface Branding { platformName: string; tagline: string }
interface Features { [k: string]: boolean }

/** Branding, feature flags, and AI management (model, limits, prompt override). */
export default function SettingsAdminPage() {
  const [ai, setAi] = useState<AiSettings | null>(null);
  const [branding, setBranding] = useState<Branding | null>(null);
  const [features, setFeatures] = useState<Features | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [saved, setSaved] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/admin/settings")
      .then((r) => r.json())
      .then((d: { settings: { ai?: AiSettings; branding?: Branding; features?: Features } }) => {
        setAi(d.settings.ai ?? { model: "claude-sonnet-4-6", dailyMessageLimit: 50, courseworkCheckLimit: 5, systemPromptOverride: null });
        setBranding(d.settings.branding ?? { platformName: "Atlas", tagline: "" });
        setFeatures(d.settings.features ?? {});
      })
      .catch(() => {});
  }, []);

  const save = async (key: string, value: object) => {
    setBusy(key);
    setSaved(null);
    await fetch("/api/admin/settings", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ key, value }),
    });
    setBusy(null);
    setSaved(key);
  };

  if (!ai || !branding || !features) return <LoadingSpinner />;

  return (
    <div>
      <PageHeader title="Platform Settings" description="Branding, feature flags, and AI configuration." />

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>AI management</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-1.5">
              <Label htmlFor="ai-model">Model</Label>
              <Input id="ai-model" value={ai.model} onChange={(e) => setAi({ ...ai, model: e.target.value })} className="font-mono" />
              <p className="text-xs text-text-muted">e.g. claude-sonnet-4-6, claude-haiku-4-5</p>
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div className="space-y-1.5">
                <Label htmlFor="ai-msgs">Daily chat limit / student</Label>
                <Input
                  id="ai-msgs"
                  type="number"
                  min={1}
                  value={ai.dailyMessageLimit}
                  onChange={(e) => setAi({ ...ai, dailyMessageLimit: Number(e.target.value) })}
                />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="ai-cw">Coursework checks / day</Label>
                <Input
                  id="ai-cw"
                  type="number"
                  min={1}
                  value={ai.courseworkCheckLimit}
                  onChange={(e) => setAi({ ...ai, courseworkCheckLimit: Number(e.target.value) })}
                />
              </div>
            </div>
            <div className="space-y-1.5">
              <Label htmlFor="ai-prompt">System prompt override (optional)</Label>
              <Textarea
                id="ai-prompt"
                value={ai.systemPromptOverride ?? ""}
                onChange={(e) => setAi({ ...ai, systemPromptOverride: e.target.value || null })}
                placeholder="Leave blank to use the default MYP tutor prompt."
              />
            </div>
            <Button onClick={() => save("ai", ai)} loading={busy === "ai"}>
              Save AI settings
            </Button>
            {saved === "ai" && <span className="ml-3 text-sm text-success">Saved</span>}
          </CardContent>
        </Card>

        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Branding</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-1.5">
                <Label htmlFor="b-name">Platform name</Label>
                <Input id="b-name" value={branding.platformName} onChange={(e) => setBranding({ ...branding, platformName: e.target.value })} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="b-tag">Tagline</Label>
                <Input id="b-tag" value={branding.tagline} onChange={(e) => setBranding({ ...branding, tagline: e.target.value })} />
              </div>
              <Button onClick={() => save("branding", branding)} loading={busy === "branding"}>
                Save branding
              </Button>
              {saved === "branding" && <span className="ml-3 text-sm text-success">Saved</span>}
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Feature flags</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                {Object.entries(features).map(([k, v]) => (
                  <label key={k} className="flex items-center justify-between rounded-btn border border-border p-3 text-sm">
                    <span className="capitalize text-text-primary">{k.replace(/([A-Z])/g, " $1").toLowerCase()}</span>
                    <input
                      type="checkbox"
                      checked={v}
                      onChange={(e) => setFeatures({ ...features, [k]: e.target.checked })}
                      className="h-4 w-4 accent-[#4C6F60]"
                    />
                  </label>
                ))}
              </div>
              <Button className="mt-4" onClick={() => save("features", features)} loading={busy === "features"}>
                Save flags
              </Button>
              {saved === "features" && <span className="ml-3 text-sm text-success">Saved</span>}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
