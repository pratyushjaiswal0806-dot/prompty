"use client";

import { useEffect, useState } from "react";

import styles from "./page.module.css";

type OrgSettings = {
  organization_id: string;
  default_compression_mode: string;
  default_target_token_budget: number;
  pinned_token_cap_ratio: number;
  zero_retention_enabled: boolean;
  layer2_eval_enabled: boolean;
  layer2_sample_rate: number;
  cache_enabled: boolean;
  policy_version: number;
  updated_at: string | null;
};

type UpdatePayload = Pick<
  OrgSettings,
  | "default_compression_mode"
  | "default_target_token_budget"
  | "pinned_token_cap_ratio"
  | "cache_enabled"
>;

const apiBaseUrl = (
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000"
).replace(/\/$/, "");
const devKey = process.env.NEXT_PUBLIC_DEV_API_KEY ?? "";
const authHeader = devKey ? { Authorization: `Bearer ${devKey}` } : undefined;

export default function SettingsPage() {
  const [settings, setSettings] = useState<OrgSettings | null>(null);
  const [form, setForm] = useState<UpdatePayload>({
    default_compression_mode: "",
    default_target_token_budget: 4096,
    pinned_token_cap_ratio: 0.9,
    cache_enabled: true,
  });
  const [status, setStatus] = useState("idle");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let isMounted = true;

    async function loadSettings() {
      setStatus("loading");
      setError(null);
      try {
        const response = await fetch(`${apiBaseUrl}/v1/org/settings`, {
          cache: "no-store",
          headers: authHeader,
        });
        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`);
        }
        const payload = (await response.json()) as OrgSettings;
        if (isMounted) {
          setSettings(payload);
          setForm({
            default_compression_mode: payload.default_compression_mode,
            default_target_token_budget: payload.default_target_token_budget,
            pinned_token_cap_ratio: payload.pinned_token_cap_ratio,
            cache_enabled: payload.cache_enabled,
          });
          setStatus("ready");
        }
      } catch (err) {
        if (isMounted) {
          setError(err instanceof Error ? err.message : "Failed to load settings");
          setStatus("error");
        }
      }
    }

    loadSettings();
    return () => {
      isMounted = false;
    };
  }, []);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus("saving");
    setError(null);
    try {
      const response = await fetch(`${apiBaseUrl}/v1/org/settings`, {
        method: "PATCH",
        headers: {
          "Content-Type": "application/json",
          ...(authHeader ?? {}),
        },
        body: JSON.stringify(form),
      });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const payload = (await response.json()) as OrgSettings;
      setSettings(payload);
      setStatus("saved");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to save settings");
      setStatus("error");
    }
  }

  return (
    <div className={styles.page}>
      <div className={styles.container}>
        <header className={styles.header}>
          <p className={styles.muted}>PromptCompiler</p>
          <h1>Organization Settings</h1>
          <p className={styles.muted}>
            Phase 2 development settings. Production auth is not enabled yet.
          </p>
        </header>

        <div className={styles.warning}>
          This screen uses a development API key from{" "}
          <strong>NEXT_PUBLIC_DEV_API_KEY</strong>. Replace it with production
          auth in a later phase.
        </div>

        <section className={styles.card}>
          <form onSubmit={handleSubmit}>
            <div className={styles.grid}>
              <div className={styles.field}>
                <label className={styles.label}>Default compression mode</label>
                <select
                  className={styles.select}
                  value={form.default_compression_mode}
                  onChange={(event) =>
                    setForm((prev) => ({
                      ...prev,
                      default_compression_mode: event.target.value,
                    }))
                  }
                >
                  <option value="balanced">balanced</option>
                  <option value="strict">strict</option>
                  <option value="aggressive">aggressive</option>
                </select>
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Target token budget</label>
                <input
                  className={styles.input}
                  type="number"
                  min={256}
                  value={form.default_target_token_budget}
                  onChange={(event) =>
                    setForm((prev) => ({
                      ...prev,
                      default_target_token_budget: Number(event.target.value),
                    }))
                  }
                />
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Pinned token cap ratio</label>
                <input
                  className={styles.input}
                  type="number"
                  step="0.01"
                  min={0.1}
                  max={1}
                  value={form.pinned_token_cap_ratio}
                  onChange={(event) =>
                    setForm((prev) => ({
                      ...prev,
                      pinned_token_cap_ratio: Number(event.target.value),
                    }))
                  }
                />
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Cache enabled</label>
                <label className={styles.checkboxRow}>
                  <input
                    type="checkbox"
                    checked={form.cache_enabled}
                    onChange={(event) =>
                      setForm((prev) => ({
                        ...prev,
                        cache_enabled: event.target.checked,
                      }))
                    }
                  />
                  Enable cache for optimized requests
                </label>
              </div>
            </div>

            <div className={styles.actions}>
              <button className={styles.button} type="submit">
                Save settings
              </button>
              <span className={styles.status}>
                {status === "loading" && "Loading..."}
                {status === "saving" && "Saving..."}
                {status === "saved" && "Saved."}
                {status === "ready" && "Ready."}
              </span>
              {error && <span className={styles.error}>{error}</span>}
            </div>
          </form>
        </section>

        {settings && (
          <section className={styles.card}>
            <div className={styles.grid}>
              <div className={styles.field}>
                <span className={styles.label}>Organization ID</span>
                <span>{settings.organization_id}</span>
              </div>
              <div className={styles.field}>
                <span className={styles.label}>Policy version</span>
                <span>{settings.policy_version}</span>
              </div>
              <div className={styles.field}>
                <span className={styles.label}>Zero retention</span>
                <span>{settings.zero_retention_enabled ? "Yes" : "No"}</span>
              </div>
              <div className={styles.field}>
                <span className={styles.label}>Layer2 evaluation</span>
                <span>{settings.layer2_eval_enabled ? "Yes" : "No"}</span>
              </div>
            </div>
          </section>
        )}
      </div>
    </div>
  );
}
